#!/usr/bin/env python3
"""Apply unified diff patches."""
import argparse,re
def apply_patch(original,patch):
    lines=original.split("\n");patch_lines=patch.split("\n");result=lines[:]
    offset=0
    for line in patch_lines:
        m=re.match(r'^@@ -(\d+),?\d* \+(\d+),?\d* @@',line)
        if m:
            start=int(m.group(1))-1+offset;continue
        if line.startswith("-"): result.pop(start);offset-=1
        elif line.startswith("+"): result.insert(start,line[1:]);start+=1;offset+=1
        elif line.startswith(" "): start+=1
    return "\n".join(result)
def main():
    p=argparse.ArgumentParser();p.add_argument("file");p.add_argument("patch")
    p.add_argument("-o","--output");p.add_argument("--dry-run",action="store_true")
    a=p.parse_args();result=apply_patch(open(a.file).read(),open(a.patch).read())
    if a.dry_run: print(result)
    elif a.output: open(a.output,"w").write(result)
    else: open(a.file,"w").write(result)
if __name__=="__main__": main()
