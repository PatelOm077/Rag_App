#Lets write the loading functions
from config import CHROMA_DIR,json,csv
from pathlib import Path


#Lets write the loading functions for the markdown file
def _read_md(path:Path)->str:
    return path.read_text(encoding="utf-8-sig")

def _read_json(path:Path)->str:
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    return json.dumps(data,indent=2,ensure_ascii=False)

def read_csv(path:Path)->str:
    rows=[]
    with open(path,newline="",encoding="utf-8-sig")as f:
        for row in csv.DictReader(f):
            rows.append("  |  ".join(f"{k}: {v}" for k, v in row.items() if v))
    return "\n".join(rows)
            
    
#Now lets have all the loaders and the files like .md , .csv , .json
_LOADERS = {".md":_read_md,".json":_read_json,".csv":read_csv}

# Now lets load all the documents
def load_all_documents(data_dir:str)-> list[str]:
    root = Path(data_dir)
    texts=[]
    for path in sorted(root.rglob("*")):
        if path.is_file() and path.suffix in _LOADERS:
            texts.append(_LOADERS[path.suffix](path))
    return texts