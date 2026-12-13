import ast, hashlib, json, pathlib, re, tomllib, urllib.parse, urllib.request
from collections import deque
REV="f7bdf878a46f0a691d55146d7b4cf1ddac605db7"
URL=f"https://raw.githubusercontent.com/automl/rasr/{REV}/uv.lock"
SHA="001ea4d61b2821bf6f61c818bd8851efa531c517"
raw=urllib.request.urlopen(URL,timeout=12).read()
assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==SHA
lock=tomllib.loads(raw.decode())
def marker(s,env):
    if not s:return True
    def run(n):
        if isinstance(n,ast.Expression):return run(n.body)
        if isinstance(n,ast.BoolOp):
            assert isinstance(n.op,(ast.And,ast.Or))
            return (all if isinstance(n.op,ast.And) else any)(run(x) for x in n.values)
        if isinstance(n,ast.Compare):
            assert len(n.ops)==len(n.comparators)==1
            a,b=run(n.left),run(n.comparators[0])
            op=n.ops[0]
            if isinstance(n.left,ast.Name) and n.left.id=="python_full_version":
                a,b=tuple(map(int,a.split("."))),tuple(map(int,b.split(".")))
            if isinstance(op,ast.Eq):return a==b
            if isinstance(op,ast.NotEq):return a!=b
            if isinstance(op,ast.Lt):return a<b
            if isinstance(op,ast.LtE):return a<=b
            if isinstance(op,ast.Gt):return a>b
            if isinstance(op,ast.GtE):return a>=b
            raise ValueError("unsupported operator")
        if isinstance(n,ast.Name):return env[n.id]
        if isinstance(n,ast.Constant) and isinstance(n.value,str):return n.value
        raise ValueError("unsupported marker node")
    return bool(run(ast.parse(s,mode="eval")))
def env_for(win):
    return dict(sys_platform="win32" if win else "linux",os_name="nt" if win else "posix",platform_machine="AMD64" if win else "x86_64",implementation_name="cpython",python_full_version="3.12.3",extra="group-4-rasr-cpu")
def choose(dep,env):
    ps=[p for p in lock["package"] if p["name"]==dep["name"] and ("version" not in dep or p.get("version")==dep["version"]) and ("source" not in dep or p["source"]==dep["source"]) and (not p.get("resolution-markers") or any(marker(m,env) for m in p["resolution-markers"]))]
    assert len(ps)==1,(dep,len(ps))
    return ps[0]
def wheel_rank(name,win):
    if not name.endswith(".whl"):return None
    py,abi,plats=name[:-4].rsplit("-",3)[-3:]
    if abi=="cp312" and "cp312" in py.split("."): ar=100
    elif abi=="abi3" and any(re.fullmatch(r"cp3\d+",t) and int(t[3:])<=12 for t in py.split(".")):ar=80+max(int(t[3:]) for t in py.split(".") if re.fullmatch(r"cp3\d+",t) and int(t[3:])<=12)
    elif abi=="none" and any(t in ("py3","py312","cp312") for t in py.split(".")):ar=50
    else:return None
    pr=[]
    for t in plats.split("."):
        if t=="any":pr.append(0)
        elif win and t=="win_amd64":pr.append(100)
        elif not win:
            m=re.fullmatch(r"manylinux_2_(\d+)_x86_64",t)
            if m and int(m[1])<=39:pr.append(int(m[1])+10)
            elif t in ("manylinux2014_x86_64","manylinux2010_x86_64","manylinux1_x86_64"):pr.append({"manylinux2014_x86_64":27,"manylinux2010_x86_64":22,"manylinux1_x86_64":15}[t])
            elif t=="linux_x86_64":pr.append(1)
    return (ar,max(pr)) if pr else None
def build(win=False):
    env=env_for(win)
    assert sum(marker(m,env) for m in lock["resolution-markers"])==1
    todo=deque([({"name":"rasr"},None)])
    packages={}; processed=set(); edges=set(); extras=set()
    while todo:
        d,parent=todo.popleft()
        if not marker(d.get("marker"),env):continue
        p=choose(d,env); n=p["name"]
        if n in packages:assert packages[n] is p
        packages[n]=p
        if parent:edges.add((parent,n,",".join(sorted(d.get("extra",[])))))
        if n not in processed:
            processed.add(n)
            todo.extend((x,n) for x in p.get("dependencies",[]))
            if n=="rasr":todo.extend((x,n) for x in p["dev-dependencies"]["cpu"])
        for e in d.get("extra",[]):
            if (n,e) not in extras:
                extras.add((n,e))
                assert e in p.get("optional-dependencies",{}),(n,e)
                todo.extend((x,n) for x in p["optional-dependencies"][e])
    wheels=[]; local=[]; missing=[]
    for n,p in sorted(packages.items()):
        if "editable" in p["source"]:
            local.append({"name":n,"path":p["source"]["editable"],"version":p.get("version")})
            continue
        candidates=[]
        for w in p.get("wheels",[]):
            fname=urllib.parse.unquote(w["url"].split("/")[-1]); rank=wheel_rank(fname,win)
            if rank is not None:candidates.append((rank,fname,w))
        if not candidates:
            missing.append({"name":n,"version":p.get("version")});continue
        _,fname,w=max(candidates,key=lambda x:(x[0],x[1]))
        assert re.fullmatch(r"sha256:[0-9a-f]{64}",w["hash"])
        size=w.get("size")
        size_source="publisher uv.lock"
        if size is None:
            assert urllib.parse.urlparse(w["url"]).hostname in ("download.pytorch.org","download-r2.pytorch.org","files.pythonhosted.org")
            req=urllib.request.Request(w["url"],method="HEAD",headers={"Accept-Encoding":"identity"})
            try:
                with urllib.request.urlopen(req,timeout=12) as h: size=int(h.headers["Content-Length"]);size_source="publisher HTTP HEAD Content-Length"
            except Exception as e:
                print("SIZE UNRESOLVED",n,fname,str(e));size=None;size_source="unknown"
        assert size is None or (isinstance(size,int) and size>0)
        wheels.append({"name":n,"version":p["version"],"filename":fname,"url":w["url"],"sha256":w["hash"][7:],"bytes":size,"size_source":size_source,"registry":p["source"]["registry"]})
    return {"target":"Windows x64 CPython 3.12.3 CPU" if win else "Linux x86_64 glibc 2.39 CPython 3.12.3 CPU","lock_group":"cpu","package_count":len(packages),"edges":[{"from":a,"to":b,"extras":e.split(",") if e else []} for a,b,e in sorted(edges)],"requested_extras":[list(x) for x in sorted(extras)],"editable_sources":local,"wheels":wheels,"missing_wheel_packages":missing,"wheel_reference_bytes":sum(w["bytes"] for w in wheels) if all(w["bytes"] is not None for w in wheels) else None}
linux,win=build(),build(True)
assert not linux["missing_wheel_packages"],linux["missing_wheel_packages"]
assert {x["name"] for x in win["missing_wheel_packages"]}=={"triton"},win["missing_wheel_packages"]
assert [x["version"] for x in linux["wheels"] if x["name"]=="torch"]==["2.11.0+cpu"]
assert [x["sha256"] for x in linux["wheels"] if x["name"]=="simplipy"]==["2339cb8b7b9bb2d3539ae90cc9d41ae01e95e6374d7b7848242be78f83fc616c"]
assert ["fsspec","http"] in linux["requested_extras"]
assert any(e["from"]=="fsspec" and e["to"]=="aiohttp" for e in linux["edges"])
assert len({x["sha256"] for x in linux["wheels"]})==len(linux["wheels"])
assert not any(x["name"].startswith(("nvidia-","cuda-")) for x in linux["wheels"])
assert wheel_rank("x-1-cp312-cp312-win_amd64.whl",False) is None
assert wheel_rank("x-1-cp312-cp312-manylinux_2_40_x86_64.whl",False) is None
assert wheel_rank("x-1-cp39-abi3-manylinux2014_x86_64.whl",False) is not None
try:marker("__import__('os')",env_for(False))
except ValueError:pass
else:raise AssertionError("unsafe marker accepted")
# Reconcile PyPI metadata for SimpliPy; no wheel payload downloaded.
pypi=json.load(urllib.request.urlopen("https://pypi.org/pypi/simplipy/0.2.14/json",timeout=10))
s=next(x for x in linux["wheels"] if x["name"]=="simplipy")
assert any(x["filename"]==s["filename"] and x["size"]==s["bytes"] and x["digests"]["sha256"]==s["sha256"] for x in pypi["urls"])
out={"lock":{"url":URL,"git_blob_sha1":SHA,"bytes":len(raw),"package_records":len(lock["package"]),"requires_python":lock["requires-python"]},"linux":linux,"windows":{"target":win["target"],"package_count":win["package_count"],"wheel_count":len(win["wheels"]),"missing_wheel_packages":win["missing_wheel_packages"],"partial_wheel_reference_bytes":win["wheel_reference_bytes"]},"simplipy_pypi":{"requires_dist":pypi["info"]["requires_dist"],"requires_python":pypi["info"]["requires_python"],"url":"https://pypi.org/pypi/simplipy/0.2.14/json","hash_and_size_match":True},"limits":["Publisher lock runtime projection only; build-system wheel and editable build dependencies not closed.","Native ABI, exact wheel content/metadata, owner OS/storage, model parameter census and offline inference unverified.","No wheel payloads fetched; no model code executed."],"tests":{"result":"PASS","scope":"fixed-target marker and wheel-tag checks, exact lock blob, two target graph projections and PyPI SimpliPy release metadata","assertions_include":["Linux no missing wheel","Windows missing Triton only","CPU torch version","SimpliPy SHA and release metadata","fsspec http extra","unique wheel hashes","no CUDA wheels","platform and glibc tag rejection","older abi3 support","reject unsupported marker AST"]}}
pathlib.Path("/tmp/r236-rasr-lock-reference.json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps({"linux":{k:v for k,v in linux.items() if k not in ("wheels","edges")},"wheel_count":len(linux["wheels"]),"edges":len(linux["edges"]),"windows":out["windows"],"simplipy_pypi":out["simplipy_pypi"],"tests":out["tests"]},indent=2))
