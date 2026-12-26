import sys, re, pathlib
STAGES=["1 scope","2 threat model","3 static findings","4 exploit verification","5 impact","6 report"]
def scan(root):
    root=pathlib.Path(root if root else ".")
    files=[p for p in root.rglob("*") if p.is_file() and p.suffix in (".py",".js",".ts",".go",".php",".java")]
    hits=[]
    for f in files[:200]:
        t=f.read_text(errors="ignore")
        for pat,name in [(r"eval\(|exec\(","eval/exec"),(r"subprocess|os\.system","shell"),(r"verify=False","tls-off"),(r"SELECT.*\+","sql-concat")]:
            if re.search(pat,t): hits.append({"file":str(f),"issue":name})
    return len(files), hits
def main():
    a=sys.argv[1:]; root=a[a.index("--path")+1] if "--path" in a else "."
    n,hits=scan(root)
    print("stages:", " -> ".join(STAGES))
    print(f"scanned {n} files, {len(hits)} findings")
    for h in hits[:20]: print("  ", h["file"], h["issue"])
if __name__=="__main__": main()
