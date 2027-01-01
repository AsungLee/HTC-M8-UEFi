"""Run against an extracted V2.7 Actions artifact using Python 3 and GCC on Linux.

Exercises the packaged control app and map audit in a user-mode harness. It
doesn't emulate ARM, EDK II, the Windows loader, or any physical device.
"""
import pathlib
import subprocess
import sys
import tempfile

PRE = r'''
#include <assert.h>
#include <setjmp.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#define STATIC static
#define CONST const
#define VOID void
#define TRUE 1
#define FALSE 0
#define EFIAPI
#define EFI_MEMORY_RUNTIME (1ULL<<63)
#define EFI_MEMORY_DESCRIPTOR_VERSION 1
#define EFI_INVALID_PARAMETER 0x80000002U
#define EFI_ABORTED 0x80000015U
#define EFI_SUCCESS 0
#define EFI_NOT_FOUND 0x8000000eU
enum { EfiRuntimeServicesCode=5, EfiRuntimeServicesData=6 };
typedef uint8_t BOOLEAN, UINT8;
typedef char CHAR8;
typedef uint16_t UINT16;
typedef uint32_t UINT32, EFI_STATUS;
typedef uint64_t UINT64;
typedef uintptr_t UINTN;
typedef void *EFI_HANDLE;
typedef struct { UINT32 a; UINT16 b,c; UINT8 d[8]; } EFI_GUID;
typedef struct { UINT32 Year,Month,Day,Hour,Minute,Second,Nanosecond; } EFI_TIME;
typedef struct { UINT32 Type,Pad; UINT64 PhysicalStart,VirtualStart,NumberOfPages,Attribute; } EFI_MEMORY_DESCRIPTOR;
typedef struct { UINT64 Signature; UINT32 Revision,HeaderSize,CRC32,Reserved; } EFI_TABLE_HEADER;
typedef struct {
 EFI_TABLE_HEADER Hdr;
 EFI_STATUS (*GetTime)(EFI_TIME *,void *);
 UINTN SetTime,GetWakeupTime,SetWakeupTime;
 EFI_STATUS (*SetVirtualAddressMap)(UINTN,UINTN,UINT32,EFI_MEMORY_DESCRIPTOR *);
 UINTN ConvertPointer;
 EFI_STATUS (*GetVariable)(UINT16 *,EFI_GUID *,void *,UINTN *,void *);
 UINTN GetNextVariableName,SetVariable,GetNextHighMonotonicCount,ResetSystem;
 UINTN UpdateCapsule,QueryCapsuleCapabilities,QueryVariableInfo;
} EFI_RUNTIME_SERVICES;
typedef struct {
 EFI_STATUS (*GetMemoryMap)(UINTN *,EFI_MEMORY_DESCRIPTOR *,UINTN *,UINTN *,UINT32 *);
 EFI_STATUS (*ExitBootServices)(EFI_HANDLE,UINTN);
} EFI_BOOT_SERVICES;
typedef struct {
 EFI_TABLE_HEADER Hdr;
 EFI_BOOT_SERVICES *BootServices;
 EFI_RUNTIME_SERVICES *RuntimeServices;
 void *FirmwareVendor,*ConfigurationTable;
 UINTN NumberOfTableEntries;
} EFI_SYSTEM_TABLE;
static jmp_buf End;
static int Pass,StopCode;
static UINT16 Screen[1080*1920];
#include "../Include/M8.h"
#undef M8_FB
#define M8_FB ((UINTN)Screen)
'''
POST = r'''
typedef struct { EFI_MEMORY_DESCRIPTOR D; UINT64 Tail; } Pad;
static int Scenario, Maps, Exits, Times, MapsVA, Vars, Exited;
static EFI_SYSTEM_TABLE St;
static EFI_RUNTIME_SERVICES Rt;
static EFI_BOOT_SERVICES Bs;
static void Seal(EFI_TABLE_HEADER *H, UINT32 Len) {
  H->HeaderSize=Len;
  H->CRC32=0;
  UINT32 CRC=~0U;
  for (unsigned i=0; i<Len; i++){
    CRC^=((UINT8*)H)[i];
    for(unsigned j=0; j<8; j++) CRC=(CRC&1)?(CRC>>1)^0xedb88320U:CRC>>1;
  }
  H->CRC32=~CRC;
}
static EFI_STATUS GetMap(UINTN *N,EFI_MEMORY_DESCRIPTOR *M,UINTN *K,UINTN *Size,UINT32 *V){
  assert(!Exited && *N>=3*sizeof(Pad));
  *Size=sizeof(Pad); *K=++Maps; *V=1;
  *N=3*sizeof(Pad);
  Pad rows[]={
    {{7,0,0x200000,0,1,0},11},
    {{5,0,0x400000,0,256,EFI_MEMORY_RUNTIME},22},
    {{6,0,0x500000,0,4096,EFI_MEMORY_RUNTIME},33}
  };
  if (Scenario==3) rows[1].D.Attribute=0;
  if (Scenario==4) (*N)--;
  if (Scenario==8) rows[2].D.NumberOfPages=0x100000;
  memcpy(M,rows,sizeof rows);
  return 0;
}
static EFI_STATUS Exit(EFI_HANDLE Image,UINTN K){
  assert(!Exited && Image==&Bs && K==(UINTN)Maps);
  ++Exits;
  if (Scenario==2 || (Scenario==1 && Exits==1)) return EFI_INVALID_PARAMETER;
  Exited=1;
  St.BootServices=NULL;
  Seal(&St.Hdr,sizeof St); Seal(&Rt.Hdr,sizeof Rt);
  if(Scenario==5) Rt.Hdr.CRC32^=1;
  return 0;
}
static EFI_STATUS ReadTime(EFI_TIME *T,void *Cap) {
  assert(Exited && Times==MapsVA && !Cap);
  *T=(EFI_TIME){2027,1,1,0,0,0,0};
  if(Scenario==9 && MapsVA) T->Year=0;
  ++Times;
  return 0;
}
static EFI_STATUS Var(UINT16 *name,EFI_GUID *g,void *a,UINTN *n,void *d) {
  assert(Times==2 && MapsVA==1 && *n==0 && name && g && !a && !d);
  ++Vars;
  return Scenario==7 ? EFI_ABORTED : EFI_NOT_FOUND;
}
static EFI_STATUS VA(UINTN n,UINTN size,UINT32 v,EFI_MEMORY_DESCRIPTOR *m) {
  assert(Exited && Times==1 && !MapsVA && size==sizeof(Pad) && n==2*size && v==1);
  Pad *p=(Pad*)m;
  assert(p[0].Tail==22 && p[1].Tail==33);
  assert(p[0].D.VirtualStart==0x400000 && p[1].D.VirtualStart==0x500000);
  ++MapsVA;
  return Scenario==6 ? EFI_INVALID_PARAMETER : 0;
}
int main(void) {
  Bs=(EFI_BOOT_SERVICES){GetMap,Exit};
  Rt=(EFI_RUNTIME_SERVICES){{0},ReadTime,0x400001,0x400002,0x400004,VA,0x400005,Var,
    0x400007,0x400008,0x400009,0x40000a,0x40000b,0x40000c,0x40000d};
  St=(EFI_SYSTEM_TABLE){{0},&Bs,&Rt,&Rt,&St,1};
  UINTN n=sizeof(Storage),k,s; UINT32 v;
  EFI_MEMORY_DESCRIPTOR *m=(EFI_MEMORY_DESCRIPTOR*)Storage;
  GetMap(&n,m,&k,&s,&v);
  assert(Audit270(&St,m,n,s)==0);
  Rt.ResetSystem=0x500001;
  assert(Audit270(&St,m,n,s)==(1U<<10));
  Rt.ResetSystem=0x4fffff;
  St.FirmwareVendor=NULL;
  assert(Audit270(&St,m,n,s)==(1U<<16));
  St.FirmwareVendor=&Rt;
  assert(Audit270(&St,m,n,0)==~0U && Audit270(&St,m,n-1,s)==~0U);
  assert(!Identity270(m,n,0));
  static const int Expect[]={0,0,5,3,3,6,10,14,8,12};
  for (Scenario=0; Scenario<10; Scenario++) {
    St.BootServices=&Bs;
    Maps=Exits=Times=MapsVA=Vars=Exited=0;
    Pass=StopCode=-1;
    if(!setjmp(End)) { UefiMain(&Bs,&St); assert(0); }
    assert(StopCode==Expect[Scenario] && Pass==(StopCode==0));
    if (Scenario<=1) assert(Exits==1+Scenario && Times==2 && Vars==1 && MapsVA==1);
    if (Scenario==2) assert(Exits==3 && !Exited && !Times);
    if (Scenario==3 || Scenario==4) assert(!Exited && Exits==0);
    printf("case %d: expected %s at row %X\n",Scenario,Pass?"PASS":"STOP",StopCode);
  }
  puts("All M8Probe host cases passed");
}
'''
if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('Usage: python3 tests/test_m8_probe.py EXTRACTED_DIRECTORY')
    ROOT = pathlib.Path(sys.argv[1]).resolve() / 'M8Pkg' / 'Gop'
    src = (ROOT / 'Probe.c').read_text().replace('#include <Uefi.h>', '')
    src = src.replace('__asm__ volatile ("dsb sy" ::: "memory");', '')
    src = src.replace('for (;;) __asm__ volatile ("wfi");',
                      'Pass=Success;StopCode=(int)Code;longjmp(End,1);')
    assert 'longjmp(End,1)' in src and '__asm__' not in src
    with tempfile.TemporaryDirectory() as path:
        test = pathlib.Path(path) / 'test.c'
        exe = pathlib.Path(path) / 'test'
        test.write_text(PRE + src + POST)
        subprocess.run(['gcc', '-std=c11', '-Wall', '-Wextra', '-Werror', '-fshort-wchar',
                        '-O1', '-fno-pie', '-no-pie', '-I', str(ROOT), str(test), '-o', str(exe)], check=True)
        subprocess.run([str(exe)], check=True, timeout=10)
