#!/usr/bin/env python3
"""Render local text templates from CSV rows; writing output requires --write."""
import argparse, csv, re, sys
from pathlib import Path
TOKEN=re.compile(r"{{\s*([A-Za-z_][A-Za-z0-9_]*)\s*}}")
def render(template,row):
    missing=sorted(set(TOKEN.findall(template))-set(row))
    if missing: raise ValueError("missing CSV column(s): "+", ".join(missing))
    return TOKEN.sub(lambda m:str(row.get(m.group(1),"")),template)
def safe_name(value):
    value=re.sub(r"[^A-Za-z0-9._-]+","_",value.strip()).strip("._")
    return value[:80] or "record"
def merge(template,rows,name_field=None):
    out=[]
    for i,row in enumerate(rows,1):
        label=row.get(name_field,"") if name_field else str(i)
        out.append((safe_name(label),render(template,row)))
    return out
def self_test():
    assert render("Hello {{ name }}",{"name":"Ada"})=="Hello Ada"
    try: render("{{missing}}",{})
    except ValueError: pass
    else: raise AssertionError("missing fields must fail")
    assert safe_name("../Alice Smith")=="Alice_Smith"
    print("Self-test passed.")
def main():
    p=argparse.ArgumentParser(description="Fill a text template using CSV rows")
    p.add_argument("csv_file",nargs="?",type=Path); p.add_argument("template",nargs="?",type=Path)
    p.add_argument("-o","--output",type=Path,default=Path("merged")); p.add_argument("--name-field")
    p.add_argument("--write",action="store_true",help="write files; otherwise preview filenames only")
    p.add_argument("--self-test",action="store_true"); a=p.parse_args()
    if a.self_test: self_test(); return 0
    if not a.csv_file or not a.template: p.error("provide a CSV file and a text template")
    try:
        text=a.template.read_text(encoding="utf-8")
        with a.csv_file.open(newline="",encoding="utf-8-sig") as f: rows=list(csv.DictReader(f))
        if not rows: raise ValueError("CSV has no data rows")
        results=merge(text,rows,a.name_field)
        print(f"{len(results)} document(s) ready:")
        for i,(name,body) in enumerate(results,1):
            filename=f"{i:03d}-{name}.txt"; print("  "+filename)
            if a.write:
                a.output.mkdir(parents=True,exist_ok=True)
                (a.output/filename).write_text(body,encoding="utf-8")
        if not a.write: print("Preview only. Add --write to create files.")
    except (OSError,ValueError,csv.Error) as e: print(f"mailmerge-lite: {e}",file=sys.stderr); return 2
    return 0
if __name__=="__main__": raise SystemExit(main())
