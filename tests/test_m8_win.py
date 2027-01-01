"""Host test for the RAM bootsequence sector overlay and LK command."""
from pathlib import Path
import sys,subprocess,tempfile
root=Path(sys.argv[1])
src=(root/'M8Pkg/Gop/Gop.c').read_text()
lk=(root/'m8_handoff.c').read_text()
def part(s,a,b):
    i=s.index(a)
    return s[i:s.index(b,i)]
code=r'''
#include <stdint.h>
#include <string.h>
#include <assert.h>
#define STATIC static
#define CONST const
#define TRUE 1
#define FALSE 0
#define EFI_INVALID_PARAMETER -2
#define EFI_VOLUME_CORRUPTED -10
#define EFI_SUCCESS 0
#define ZeroMem(a,b) memset(a,0,b)
#define CopyMem memcpy
#define CompareMem memcmp
typedef void VOID;
typedef int BOOLEAN,EFI_STATUS;
typedef uint32_t UINT32,UINTN;
typedef char CHAR8;
typedef uint8_t UINT8;
static int Active15;
static unsigned rows[21],blt240,launch,reject;
static void Field15(unsigned i,const char *label,unsigned v,int active){rows[i]=v;}
static void fastboot_fail(const char *s){reject++;}
static void cmd_oem_m8_start(const char *arg,void *data,unsigned sz){
  assert(!strcmp(arg,"CONFIRM 1790000000"));launch=blt240;
}
''' +part(src,'STATIC UINT32 BcdMap360','STATIC VOID Sector15')+part(lk,'static void cmd_m8win','static void cmd_m8auto')+r'''
static UINT8 cache[16384*512],marks[16384],hive[24576],orig[24576];
static UINT32 tags[16384];
int main(void){
  const char *from="{01DE5A27-8705-40DB-BAD6-96FA5187D4A6}";
  const char *to="{7619dcc9-fafe-11d9-b411-000476eba25f}";
  unsigned pos=4596;
  cmd_m8win(" 4596 CONFIRM 1790000000",0,0);
  assert(launch==((pos<<8)|16) && blt240==0);
  cmd_m8win(" 4597 CONFIRM",0,0);
  cmd_m8win(" 24502 CONFIRM",0,0);
  cmd_m8win(" -4 CONFIRM",0,0);
  cmd_m8win(" 4596x CONFIRM",0,0);
  assert(reject==4);
  for(int i=0;i<38;i++)hive[pos+2*i]=from[i];
  memcpy(orig,hive,sizeof hive);
  for(int i=0;i<48;i++){
    int slot=97*i;
    tags[slot]=1000-7*i;
    marks[slot]=1+i;
    memcpy(cache+slot*512,hive+i*512,512);
  }
  #define PLAN(x) Prepare360(hive,x,tags,marks,cache,77824)
  assert(PLAN(0)&&PLAN(24502)&&PLAN(pos+1)&&PLAN(pos-2));
  marks[0]=0;assert(PLAN(pos));
  marks[0]=2;assert(PLAN(pos));marks[0]=1;
  tags[0]=tags[97];assert(PLAN(pos));tags[0]=1000;
  cache[2]=1;assert(PLAN(pos));cache[2]=0;
  assert(!Ready360&&!memcmp(hive,orig,sizeof hive));
  assert(!PLAN(pos)&&Ready360);
  UINT8 b[512];
  for(int i=0;i<38;i++)assert(hive[pos+2*i]==to[i]&&!hive[pos+2*i+1]);
  assert(!memcmp(hive,orig,pos)&&!memcmp(hive+pos+76,orig+pos+76,sizeof hive-pos-76));
  Active15=1;
  for(int i=0;i<48;i++){
    memset(b,55,512);
    Apply360(184320+999-7*i,b,184320,77824,hive);
    assert(!memcmp(b,hive+512*i,512)&&!memcmp(cache+97*i*512,orig+512*i,512));
  }
  memset(b,55,512);
  Apply360(184320+1000,b,184320,77824,hive);
  Apply360(262144,b,184320,77824,hive);
  assert(b[0]==55&&rows[11]==48);
  MftRel360=0x200000;
  Record360(0,1);Record360(MftRel360,2);Record360(88,3);
  assert(!FirstRel360&&LastRel360==88&&rows[20]==1);
  return 0;
}
'''
with tempfile.TemporaryDirectory() as t:
    exe=Path(t)/'ram'
    subprocess.run(['gcc','-Wall','-Werror','-fsanitize=undefined','-fno-sanitize-recover=all','-x','c','-','-o',str(exe)],input=code,text=True,check=True)
    subprocess.run([str(exe)],timeout=10,check=True)
assert '((unsigned char *)0x14611000)[last_tag15]=(len==24576)?(done/512+1):1;' in lk
assert src.index('if(~Sum!=M[Id+1])')<src.index('S=Prepare360(')<src.index('Line("BCD VIEW VERIFIED"')<src.index('S=gBS->StartImage(C,')
print('LK argument checks, fragmented BCD, cross-sector GUID, cache and bounds tests passed')
