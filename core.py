# Created and owned by Shoukhin.
"""Explicit route policy and input bounds."""
import json,re
from pathlib import Path
IDENT=re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,127}")
def ident(x):
    if not isinstance(x,str) or not IDENT.fullmatch(x):raise ValueError("invalid identifier")
    return x
def load(path):
    config=Path(path).resolve(strict=True)
    with config.open("rb") as f:raw=f.read(262145)
    if len(raw)>262144:raise ValueError("config limit")
    return validate(json.loads(raw.decode("utf-8")),config.parent)
def validate(d,base):
    if not isinstance(d,dict) or set(d)!={"routes"} or not isinstance(d["routes"],list) or not 1<=len(d["routes"])<=100:raise ValueError("invalid routes")
    out={}
    for x in d["routes"]:
        if not isinstance(x,dict) or set(x)!={"alias","script","tool"}:raise ValueError("invalid route")
        alias=ident(x["alias"]);tool=ident(x["tool"]);s=x["script"]
        if alias in out or not isinstance(s,str) or not s or len(s)>1024:raise ValueError("invalid route")
        p=(Path(base)/s).resolve(strict=True)
        if p.suffix!=".py" or not p.is_file():raise ValueError("trusted Python script required")
        out[alias]={"script":p,"tool":tool}
    return out
def routes(table):
    return {"routes":[{"alias":k,"tool":v["tool"]} for k,v in sorted(table.items())]}
def call_policy(table,alias,arguments):
    alias=ident(alias)
    if alias not in table:raise ValueError("route not allowlisted")
    if not isinstance(arguments,dict) or len(arguments)>1000:raise ValueError("invalid arguments")
    raw=json.dumps(arguments,ensure_ascii=True,allow_nan=False,separators=(",",":")).encode("ascii")
    if len(raw)>65536:raise ValueError("argument budget exceeded")
    return table[alias]
def bounded_result(value):
    if not isinstance(value,dict):raise ValueError("structured result required")
    b=json.dumps(value,ensure_ascii=True,allow_nan=False,separators=(",",":")).encode("ascii")
    if len(b)>262144:raise ValueError("result budget exceeded")
    return value
