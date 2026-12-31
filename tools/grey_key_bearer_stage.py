#!/usr/bin/env python3
"""Owner-local ordinary field-script Key Bearer staging. No engine/executable changes."""
from pathlib import Path
import argparse,hashlib,json,struct
from ndspy.narc import NARC
P=lambda *x:struct.pack('<'+'H'*len(x),*x)
H=lambda b,o=0:struct.unpack_from('<H',b,o)[0]
I=lambda b,o:struct.unpack_from('<i',b,o)[0]
U=lambda b,o:struct.unpack_from('<I',b,o)[0]
sha=lambda b:hashlib.sha256(b).hexdigest()
EXPECTED={
'a/0/5/6':'cc66bba9d15d9e4c88a9f8efb51b88f35d2f482f3d0fdb0eb7307ed1b3488e59',
'a/0/0/3':'9b11abf02b2b05cc19460bf3332bc34a589f3cddf88c52a541ad55c8f1c93d68',
'a/1/2/6':'e9325453549b04b5fda78bdb235ddef4df1c9345986b6ea1c51049c71c23d0ae'}
SCRIPT='a/0/5/6';TEXT='a/0/0/3';ACTORS='a/1/2/6'
MEM=870;BANK=172;FLAG=0x943;WORK=0x8010
KEYS=(0,1,3,4) # EASY, CHALLENGE, IRON, ICEBERG. CITY(2) cannot enable alternate city in stock receipt.
PROMPT="Key Bearer! Save first.\nWant four keys?"
DONE="Save, then restart and open\nUnova Link to change settings."
def msg_codes(s):return [0xfffe if c=='\n' else ord(c) for c in s]+[0xffff]
def crypt(codes,index):
 k=(0x7c89+0x2983*index)&65535;out=[]
 for c in codes:out.append(c^k);k=((k<<3)|(k>>13))&65535
 return out
def rows(d):
 n=H(d,2);offset=U(d,12);return [(d[offset+U(d,offset+4+8*i):offset+U(d,offset+4+8*i)+2*H(d,offset+8+8*i)],H(d,offset+10+8*i)) for i in range(n)]
def patch_bank(old):
 assert sha(old)=='fc05ec7b9dd28d2c6f9825868eee31028f743fb6724e7621afd127d91b76055d'
 n=H(old,2);assert n==13 and H(old,0)==1 and U(old,12)==16
 head=20+8*n;block=old[head:];out=bytearray(old[:head]);added=[PROMPT,DONE]
 for i in range(n):struct.pack_into('<I',out,20+8*i,U(old,20+8*i)+8*len(added))
 for i,s in enumerate(added):
  enc=crypt(msg_codes(s),n+i);out+=struct.pack('<IHH',4+8*(n+len(added))+len(block),len(enc),0);block+=P(*enc)
 out+=block;out+=bytes(-len(out)%4);struct.pack_into('<H',out,2,n+len(added))
 for q in (4,16):struct.pack_into('<I',out,q,len(out)-16)
 assert rows(out)[:n]==rows(old)
 for i,s in enumerate(added):d,attr=rows(out)[n+i];assert not attr and crypt(struct.unpack('<'+'H'*(len(d)//2),d),n+i)==msg_codes(s)
 return bytes(out)
class Writer:
 def __init__(self,old):self.buf=bytearray(old);self.labels={};self.fix=[]
 def cmd(self,*words):self.buf+=P(*words)
 def label(self,key):self.labels[key]=len(self.buf)
 def jump(self,label,condition=None):
  if condition is None:self.cmd(30)
  else:self.cmd(31);self.buf.append(condition)
  self.fix.append((len(self.buf),label));self.buf+=bytes(4)
 def finish(self):
  for pos,l in self.fix:struct.pack_into('<i',self.buf,pos,self.labels[l]-(pos+4))
  return bytes(self.buf)
def patch_script(old):
 assert sha(old)=='83321ae0102c8e747cd964168f2b57e4d75b60d60c284b20b7a2e930737be5c8'
 root=20+U(old,16);assert root==1025
 advice=P(46,166,0x547,116,61,1024,12,0,0,50,62)
 close=root+len(advice)
 assert old[root:close]==advice and old[close:close+6]==P(48,47,2)
 w=Writer(old);w.label('key_bearer')
 w.cmd(16,FLAG);w.jump('finish',255) # Already received: original advice remains.
 w.cmd(61,1024,13,0,0,71,WORK,25,WORK,0);w.jump('decline',5)
 w.cmd(62) # close text before stock key overlay transition
 for key in KEYS:w.cmd(688,key)
 w.cmd(35,FLAG,61,1024,14,0,0,50,62);w.jump('finish')
 w.label('decline');w.cmd(62)
 w.label('finish');w.cmd(48,47,2);new=bytearray(w.finish())
 new[close:close+6]=P(30)+struct.pack('<i',w.labels['key_bearer']-(close+6))
 assert new[:close]==old[:close] and new[close+6:len(old)]==old[close+6:]
 assert new[:24]==old[:24] # all six dispatch offsets untouched
 return bytes(new),close
def simulate(data,close,already,yes):
 pc=close;flag=already;stack=False;eq=False;window=False;keys=[];messages=[];finish=[]
 for _ in range(100):
  op=H(data,pc);pc+=2
  if op==30:pc+=4+I(data,pc)
  elif op==31:
   cond=data[pc];delta=I(data,pc+1);pc+=5
   if (cond==255 and stack)or(cond==5 and not eq):pc+=delta
  elif op==16:assert H(data,pc)==FLAG;pc+=2;stack=flag
  elif op==61:
   bank,msg,x,y=struct.unpack_from('<HHHH',data,pc);pc+=8;assert bank==1024 and (x,y)==(0,0)
   window=True;messages.append(msg)
  elif op==71:assert window and H(data,pc)==WORK;pc+=2
  elif op==25:assert (H(data,pc),H(data,pc+2))==(WORK,0);pc+=4;eq=yes
  elif op==62:assert window;window=False
  elif op==688:assert not window;keys.append(H(data,pc));pc+=2
  elif op==35:assert H(data,pc)==FLAG and tuple(keys)==KEYS;flag=True;pc+=2
  elif op==50:assert window
  elif op in (48,47):assert not window;finish.append(op)
  elif op==2:assert finish==[48,47] and not window;return dict(keys=keys,flag=flag,messages=messages,clean_exit=True)
  else:raise AssertionError((op,pc))
 raise AssertionError('unbounded script')
def stage(source,output):
 blobs={n:(source/n).read_bytes() for n in EXPECTED}
 for n,d in blobs.items():assert sha(d)==EXPECTED[n],f'Expected exact authorized r16 ordinary archive: {n}'
 token=P(FLAG)
 assert token not in blobs[SCRIPT] and token not in blobs[ACTORS]
 s=NARC(blobs[SCRIPT]);b=NARC(blobs[TEXT]);assert len(s.files)==1289 and len(b.files)==676
 old_s=list(s.files);old_b=list(b.files)
 s.files[MEM],close=patch_script(s.files[MEM]);b.files[BANK]=patch_bank(b.files[BANK])
 checks=[]
 for already,yes in [(False,False),(False,True),(True,True),(True,False)]:
  r=simulate(s.files[MEM],close,already,yes)
  assert r['keys']==(list(KEYS)if not already and yes else [])
  assert r['flag']==(already or yes) and r['messages']==([]if already else [13,14]if yes else [13])
  checks.append(dict(already=already,accept=yes,**r))
 assert all(s.files[i]==d for i,d in enumerate(old_s)if i!=MEM)
 assert all(b.files[i]==d for i,d in enumerate(old_b)if i!=BANK)
 result={SCRIPT:s.save(),TEXT:b.save()}
 for name,data in result.items():
  test=NARC(data);expected=s.files if name==SCRIPT else b.files
  assert test.files==expected
  file=output/name;file.parent.mkdir(parents=True,exist_ok=True);file.write_bytes(data)
 proof={'status':'ordinary source data staging, no native ROM build','actor':'Aspertia City Pokemon Center existing advice NPC; original advice runs before optional prompt','script_member':MEM,'message_bank':BANK,'receipt_flag':hex(FLAG),'grant_keys':KEYS,'excluded_city_key':2,'exact_input_sha256':EXPECTED,'output_sha256':{n:sha(d)for n,d in result.items()},'vm_isolated_cases':checks,'all_other_archive_members_preserved':True,'playthrough_verified':False}
 (output/'grey-key-bearer-proof.json').write_text(json.dumps(proof,indent=2));return proof
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--source-romfs',required=True,type=Path);p.add_argument('--stage-dir',required=True,type=Path);a=p.parse_args()
 dest=a.stage_dir.resolve()
 if any((q/'.git').exists()for q in (dest,*dest.parents)) or (dest.exists() and any(dest.iterdir())):p.error('stage to new empty private folder outside Git')
 assert dest!=a.source_romfs.resolve();dest.mkdir(parents=True,exist_ok=True)
 print(json.dumps(stage(a.source_romfs,dest),indent=2))
