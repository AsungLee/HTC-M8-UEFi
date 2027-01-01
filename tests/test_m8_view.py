"""Run the firmware FAT routines against a small synthetic directory tree."""
from pathlib import Path
import subprocess, sys, tempfile
g = (Path(sys.argv[1])/'M8Pkg/Gop/Gop.c').read_text()
def part(a,b):
    return g[g.index(a):g.index(b,g.index(a))]
assert g.index('S=Prepare8();') < g.index('CheckSd14();') < g.index('if(!Live14){Line("SD PROBE FAIL"') < g.index('S=Build310();') < g.index('S=Mount170();')
src = r'''
#include <stdint.h>
#include <string.h>
#include <assert.h>
#define STATIC static
#define CONST const
#define VOID void
#define EFI_ERROR(s) ((s)<0)
#define EFI_SUCCESS 0
#define EFI_NOT_FOUND -14
#define EFI_VOLUME_CORRUPTED -10
#define EFI_ALREADY_STARTED -20
#define EFI_VOLUME_FULL -11
#define EFI_DEVICE_ERROR -7
#define CopyMem memcpy
#define ZeroMem(p,n) memset(p,0,n)
typedef int EFI_STATUS,INTN,BOOLEAN;
typedef uint32_t UINT32,UINTN;
typedef unsigned short CHAR16,UINT16;
typedef uint8_t UINT8;
typedef char CHAR8;
static UINT32 M[16],Active15=1;
static UINT8 Disk[8][512];
#define TRUE 1
#define Field15(a,b,c,d) ((void)0)
''' + part('STATIC UINT32 Overlay310','STATIC EFI_STATUS EFIAPI ReadBImpl') + part('STATIC INTN Match8','STATIC BOOLEAN Fetch14') + r'''
static int Bio,Live;
static int ReadB(int *dev,int id,UINTN i,UINTN size,void *B){
 if(i>=8||(!Live&&i==5))return EFI_DEVICE_ERROR;
 memcpy(B,Disk[i],512);View310(M[6]+i,B);return 0;
}
''' + part('STATIC BOOLEAN Fetch14','STATIC BOOLEAN Valid14') + part('STATIC BOOLEAN Valid14','STATIC VOID FatInit14') + part('STATIC EFI_STATUS Find14','STATIC EFI_STATUS Extra14') + r'''
int main(void){
 UINT8 before[8][512],buf[512];
 const char *dirs[]={"WINDOWS    ","SYSTEM32   ","BOOT       "};
 M[6]=184320;Root14=2;Sp14=1;Count14=6;Data14=2;Fat14=1;
 for(int i=0;i<3;i++){
  memcpy(Disk[i+2],dirs[i],11);Disk[i+2][11]=16;Disk[i+2][26]=i+3;
 }
 M[5]=8;
 memcpy(before,Disk,sizeof Disk);
 assert(Build310()==EFI_DEVICE_ERROR && !Overlay310 && Rel320==5 && Step320==4);
 Live=1;Active15=0;
 assert(!Build310() && Overlay310==M[6]+5);
 assert(!memcmp(before,Disk,sizeof Disk));
 Active15=1;
 assert(Fetch14(5,buf) && FsHits320==1 && Hits310==0);
 assert(!ReadB(&Bio,1,5,512,buf) && Hits310==1 && FsHits320==1);
 assert(buf[0]==0x42 && buf[32]==1 && !memcmp(buf+64,"FIRSTB~9DON",11) && !buf[96]);
 Overlay310=0;memcpy(Disk[5],buf,512);
 assert(Build310()==EFI_ALREADY_STARTED && !Overlay310);
 memset(Disk[5],0,512);memcpy(Disk[5],"FIRSTB~9DON",11);
 assert(Build310()==EFI_ALREADY_STARTED && !Overlay310);
 memset(Disk[5],229,13*32);
 assert(Build310()==EFI_VOLUME_FULL && !Overlay310);
 Disk[4][0]=0;assert(Build310()==EFI_NOT_FOUND && !Overlay310);
}
'''
with tempfile.TemporaryDirectory() as t:
    exe=Path(t)/'fat'
    subprocess.run(['gcc','-Wall','-Werror','-fshort-wchar','-fsanitize=undefined','-fno-sanitize-recover=all','-x','c','-','-o',str(exe)],input=src,text=True,check=True)
    subprocess.run([str(exe)],timeout=5,check=True)
print('FAT overlay, unchanged media, existing file, alias, full sector and missing directory passed')
