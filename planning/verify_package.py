import hashlib,json,pathlib,subprocess,sys,tempfile
root=pathlib.Path.cwd()
commit="4a4cba37da342204f6a094f49fe529e3dd95d7a5"
# Fetch exact installation commit, not populated catalog.
subprocess.run(["git","fetch","--depth=1","origin",commit],check=True)
with tempfile.TemporaryDirectory() as tmp:
    dst=pathlib.Path(tmp)
    manifest=subprocess.check_output(["git","show",commit+":provenistem/DISTRIBUTION-MANIFEST.json"])
    assert hashlib.sha256(manifest).hexdigest()=="c1a5ce5626d35bac75690944dcd61399c28aa490747bf36bd52334f75d556c84"
    (dst/"DISTRIBUTION-MANIFEST.json").write_bytes(manifest)
    for row in json.loads(manifest)["files"]:
        p=row["path"]
        data=subprocess.check_output(["git","show",commit+":provenistem/"+p])
        assert len(data)==row["size_bytes"] and hashlib.sha256(data).hexdigest()==row["sha256"],p
        target=dst/p
        target.parent.mkdir(parents=True,exist_ok=True)
        target.write_bytes(data)
    subprocess.run([sys.executable,"-B","tools/library.py","check","--expect-empty"],cwd=dst,check=True)
    subprocess.run([sys.executable,"-B","-m","unittest","discover","-s","tests"],cwd=dst,check=True)
