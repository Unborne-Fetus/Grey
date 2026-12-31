#!/usr/bin/env python3
"""Read-only ordinary source-domain regression audit for Grey.
Does not use the executable, build a ROM, or assert runtime reachability.
"""
from pathlib import Path
import argparse, json, re
STOCK_FORMS = {"201":28,"351":4,"386":4,"412":3,"413":3,"421":2,"422":2,"423":2,"479":6,"487":2,"492":2,"493":17,"550":2,"555":2,"585":4,"586":4,"641":2,"642":2,"645":2,"646":3,"647":2,"648":2,"649":5}
STOCK_FORM_FAMILIES = [351,386,413,479,487,492,550,555,641,642,645,646,647,648]

def stock_count(species):
    return STOCK_FORMS.get(str(species),1)

def read_enum(path, prefix):
    return {n:int(i) for n,i in re.findall(r"^\s*-\s*("+prefix+r"\w+):\s*(\d+)\b",path.read_text(encoding="utf-8"),re.M)}

def audit(root):
    sp=read_enum(root/"tools/mkdata/enum/species.yml","SPECIES_")
    moves=read_enum(root/"tools/mkdata/enum/moves.yml","MOVE_")
    errors=[]
    stats={"wild_files":0,"wild_slots":0,"wild_containers":0,"old_personal_files":0,
           "learnset_files":0,"evolution_files":0,"evolution_slots":0,
           "trainer_files":0,"trainer_species_slots":0,"trainer_move_refs":0,
           "ordinary_extra_form_families":0,"ordinary_extra_form_definitions":0,
           "native_runtime_verified":False,"tm_mapping_verified":False}
    def read(path):
        try:return (root/path).read_text(encoding="utf-8")
        except (OSError,UnicodeError):errors.append(f"missing/unreadable {path}");return ""
    def check_species(name, place, form=None):
        i=sp.get(name)
        if i is None or i>649:
            errors.append(f"{place}: out-of-domain species {name}");return
        if form is not None and i and (form<0 or form>=stock_count(i)):
            errors.append(f"{place}: non-stock form {name} {form}")
    def check_move(name,place):
        if name not in moves or moves[name]>559:
            errors.append(f"{place}: out-of-domain move {name}")
    own_offsets={}
    for i in range(1,650):
        path=f"data/pml/personal/{i:03}.yml";s=read(path)
        if not s:continue
        count=re.search(r"^- Form Count:\s*(\d+)",s,re.M)
        offset=re.search(r"^- Form Data Offset:\s*(\d+)",s,re.M)
        if not count or not offset:errors.append(f"malformed {path}");continue
        n,f=int(count[1]),int(offset[1]);stats["old_personal_files"]+=1
        if n<stock_count(i):errors.append(f"stock form count lost {i}")
        if n>stock_count(i) and i!=493:
            stats["ordinary_extra_form_families"]+=1
            stats["ordinary_extra_form_definitions"]+=n-stock_count(i)
        if i in STOCK_FORM_FAMILIES:
            if f<650 or f+stock_count(i)-2>825:errors.append(f"stock form range invalid {i}")
            for j in range(stock_count(i)-1):
                if f+j in own_offsets:errors.append(f"overlap stock alternate-form record {f+j}")
                own_offsets[f+j]=i
    for i in [*range(1,650),*sorted(own_offsets)]:
        path=f"data/pml/learnsets/{i:03}.yml";s=read(path)
        if s:
            stats["learnset_files"]+=1
            refs=re.findall(r"^\s*-\s*MOVE:\s*(\w+)\s*$",s,re.M)
            for name in refs:
                if name!="0xFFFF":check_move(name,path)
            if refs.count("0xFFFF")!=1:errors.append(f"bad terminator {path}")
        path=f"data/pml/evolutions/{i:03}.yml";s=read(path)
        if s:
            stats["evolution_files"]+=1
            for name in re.findall(r"^\s*-\s*Target Species:\s*(\w+)\s*$",s,re.M):
                stats["evolution_slots"]+=1;check_species(name,path)
    for i in range(135):
        path=f"data/encounters/a127_{i:08}.yml";s=read(path)
        if not s:continue
        stats["wild_files"]+=1;stats["wild_containers"]+=len(re.findall(r"^ENCOUNTER_CONTAINER_\d+:",s,re.M))
        matches=re.findall(r"^\s*Species:\s*(SPECIES_\w+)\s*\r?\n\s*Form:\s*(\d+)\s*\r?\n\s*Minimum Level:\s*(\d+)\s*\r?\n\s*Maximum Level:\s*(\d+)",s,re.M)
        for name,form,lo,hi in matches:
            stats["wild_slots"]+=1;check_species(name,path,int(form))
            if name!="SPECIES_NONE" and not 1<=int(lo)<=int(hi)<=100:errors.append(f"invalid level range {path}")
    for i in range(814):
        path=f"data/trainers/a091_{i:08}.yml";s=read(path)
        if not s:continue
        stats["trainer_files"]+=1
        entries=re.findall(r"^\s*-\s*SPECIES:\s*(SPECIES_\w+)\s*\r?\n\s*LEVEL:\s*(\d+)\s*\r?\n\s*FORM:\s*(\d+)",s,re.M)
        if len(entries)!=len(re.findall(r"^\s*-\s*SPECIES:",s,re.M)):errors.append(f"trainer schema mismatch {path}")
        for name,level,form in entries:
            stats["trainer_species_slots"]+=1;check_species(name,path,int(form))
        for name in re.findall(r"^\s*-\s*(MOVE_\w+)\s*$",s,re.M):
            stats["trainer_move_refs"]+=1;check_move(name,path)
    for name,want in {"wild_files":135,"wild_containers":174,"wild_slots":9744,
                      "old_personal_files":649,"learnset_files":673,"evolution_files":673,
                      "trainer_files":814,"trainer_species_slots":1809}.items():
        if stats[name]!=want:errors.append(f"unexpected {name}: {stats[name]}, want {want}")
    stats["errors"]=errors
    return stats
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--root",type=Path,default=Path(__file__).resolve().parents[1]);a=p.parse_args()
    r=audit(a.root);print(json.dumps(r,indent=2));return bool(r["errors"])
if __name__=="__main__":
    raise SystemExit(main())
