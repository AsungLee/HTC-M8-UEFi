"""Linux mock of M8 MMIO and VA events. No CP15 instructions or real MMIO."""
from pathlib import Path
import subprocess,sys,tempfile
pkg=Path(sys.argv[1])/'M8Pkg/Gop'
g=(pkg/'Gop.c').read_text()
c=(pkg/'Clock.c').read_text()
rt=(pkg.parent.parent/'Runtime.c').read_text()
def part(s,start,end):
    i=s.index(start)
    return s[i:s.index(end,i)]
assert part(c,'STATIC BOOLEAN Page380','STATIC BOOLEAN Trace380').strip()==part(rt,'STATIC BOOLEAN Page380','STATIC VOID M8Mark').strip()
assert 'if(Handoff380)Panel380();' in g and 'if (Virtual)Signal250(3);' in c
src=r'''
#include <stdint.h>
#include <assert.h>
#include <string.h>
#include <stdio.h>
#define STATIC static
#define CONST const
#define VOID void
#define EFIAPI
#define TRUE 1
#define FALSE 0
#define M8_FB 0x10a44000U
#define M8_FB_MAP_SIZE ((1080*1920*2+4095)&~4095)
#define EFI_MEMORY_RUNTIME (1ULL<<63)
#define EFI_MEMORY_UC 1
#define EFI_SUCCESS 0
#define EFI_UNSUPPORTED -3
#define EFI_ERROR(s) ((s)<0)
#define EfiMemoryMappedIO 11
#define EfiGcdMemoryTypeMemoryMappedIo 3
typedef uint32_t UINT32;
typedef uint16_t UINT16;
typedef uintptr_t UINTN;
typedef int BOOLEAN, EFI_STATUS, EFI_EVENT;
typedef struct {int GcdMemoryType;uint64_t BaseAddress,Length,Capabilities,Attributes;} EFI_GCD_MEMORY_SPACE_DESCRIPTOR;
typedef struct {int Type;uint64_t Attribute,PhysicalStart,NumberOfPages;} EFI_MEMORY_DESCRIPTOR;
typedef struct {int (*ConvertPointer)(int,void**);} EFI_RUNTIME_SERVICES;
static EFI_GCD_MEMORY_SPACE_DESCRIPTOR desc={3,M8_FB,M8_FB_MAP_SIZE,EFI_MEMORY_RUNTIME,0};
static int Get(UINTN addr,EFI_GCD_MEMORY_SPACE_DESCRIPTOR *d){assert(addr==M8_FB);*d=desc;return 0;}
static int Set(UINTN addr,UINTN n,uint64_t a){assert(addr==M8_FB&&n==M8_FB_MAP_SIZE&&a==EFI_MEMORY_RUNTIME);return 0;}
static struct {int (*GetMemorySpaceDescriptor)(UINTN,EFI_GCD_MEMORY_SPACE_DESCRIPTOR*);int (*SetMemorySpaceAttributes)(UINTN,UINTN,uint64_t);} ds={Get,Set},*gDS=&ds;
static UINT16 mFb[1920*1080];
static UINT32 Seen;
static int Gone,Virtual,Fail,Bad;
static int convert(int zero,void **p){assert(!zero&&(UINTN)*p==M8_FB);*p=(void*)0xb0000000U;return Fail;}
static int Pixel380(UINT32 va,UINT32 pa,int lng){return !Bad&&(va==pa||va==pa-M8_FB+0xb0000000U);}
'''
src+=part(g,'STATIC EFI_STATUS ArmTrace380','STATIC UINTN AuditKey270').replace('__asm__ volatile("dsb sy" ::: "memory");','')
src+=part(c,'STATIC BOOLEAN Page380','STATIC BOOLEAN Pixel380')
strip=part(c,'STATIC VOID Strip380','STATIC BOOLEAN Trace380')
strip=strip[:strip.index('  UINT32 Control')]+ '  UINT32 Y,X,Off; BOOLEAN Long=1;\n'+strip[strip.index('  if(!Base'):strip.index('  __asm__')]+strip[strip.index('  for(Y=Row'):strip.index('  if(Long)__asm__ volatile("mcrr')]+'}\n'
src+=strip.replace('(volatile UINT16 *)(UINTN)(Base+Off+630)','&mFb[(Off+630)/2]').replace('(volatile UINT16 *)(UINTN)(Base+Off)','&mFb[Off/2]')
src+=part(c,'STATIC BOOLEAN Trace380','STATIC UINT64 EpochTicks152')
src+=r'''
#define SLOT(row,col) mFb[1080*(row)+32+344*(col)]
int main(void){
  EFI_RUNTIME_SERVICES R={convert};
  EFI_MEMORY_DESCRIPTOR D={11,EFI_MEMORY_RUNTIME|1,M8_FB,M8_FB_MAP_SIZE>>12};
  assert(!ArmTrace380()&&Covers380(&D));
  D.NumberOfPages--;assert(!Covers380(&D));D.NumberOfPages++;
  D.Attribute=1;assert(!Covers380(&D));
  desc.Length--;assert(ArmTrace380()==EFI_UNSUPPORTED);
  assert(Page380(M8_FB,0,M8_FB,0)&&Page380(M8_FB|0x800,0,M8_FB,1));
  assert(!Page380(M8_FB|0x800,1,M8_FB,1)&&!Page380(M8_FB,0,M8_FB,1));
  assert(!Page380(M8_FB|1,0,M8_FB,0)&&!Page380(M8_FB+4096,0,M8_FB,0));
  Panel380(); OnExit(0,NULL); assert(SLOT(90,0)==0xffff);
  OnVirtual(0,&R);assert(!Alias380&&SLOT(144,1)==0x2104);
  Trace380=1;Fail=1;OnVirtual(0,&R);assert(!Alias380&&SLOT(144,2)==0xf800);
  Fail=0;OnVirtual(0,&R);assert(Alias380==0xb0000000&&SLOT(144,1)==0x7ff&&SLOT(144,2)==0x7e0);
  Signal250(1);assert(SLOT(190,0)==0x7e0&&SLOT(221,0)==0x7e0);
  SLOT(190,1)=0x1234;Signal250(2);assert(SLOT(190,1)==0x1234&&SLOT(191,1)==0x2104);
  Bad=1;Signal250(3);assert(SLOT(190,2)==0x2104);
  puts("GCD range, translation masks, physical/virtual events and display guards passed");
}
'''
with tempfile.TemporaryDirectory() as tmp:
    exe=Path(tmp)/'handoff'
    subprocess.run(['gcc','-Wall','-Werror','-std=c11','-x','c','-o',str(exe),'-'],input=src,text=True,check=True)
    subprocess.run([str(exe)],check=True)
