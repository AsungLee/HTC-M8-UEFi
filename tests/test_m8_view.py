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
#define EFI_UNSUPPORTED -3
#define EFI_DEVICE_ERROR -7
#define CopyMem memcpy
#define ZeroMem(p,n) memset(p,0,n)
typedef int EFI_STATUS,INTN,BOOLEAN;
typedef uint32_t UINT32,UINTN;
typedef unsigned short CHAR16,UINT16;
typedef uint8_t UINT8;
typedef char CHAR8;
static UINT32 M[16],Active15=1;
static UINT8 Disk[16][512];
#define TRUE 1
#define FALSE 0
#define Field15(a,b,c,d) ((void)0)
#define Apply360(a,b,c,d,e) ((void)0)
''' + part('STATIC UINT32 Overlay310','STATIC EFI_STATUS EFIAPI ReadBImpl') + part('STATIC INTN Match8','STATIC BOOLEAN Fetch14') + r'''
static int Bio,Live;
static int ReadB(int *dev,int id,UINTN i,UINTN size,void *B){
 if(i>=16||(!Live&&i==5))return EFI_DEVICE_ERROR;
 memcpy(B,Disk[i],512);View310(M[6]+i,B);return 0;
}
''' + part('STATIC BOOLEAN Fetch14','STATIC BOOLEAN Valid14') + part('STATIC BOOLEAN Valid14','STATIC VOID FatInit14') + part('STATIC EFI_STATUS Find14','STATIC EFI_STATUS Extra14') + r'''
int main(void){
 UINT8 before[16][512],buf[512];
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
 Disk[0][16]=1;Disk[0][36]=1;
 memset(Disk[1],255,32);
 assert(Build310()==EFI_VOLUME_FULL && !Overlay310 && Step320==8);
 memset(Disk[1]+24,0,4);
 for(int n=13;n<=16;n++){
  memset(Disk[5],0,512);memset(Disk[5],229,n*32);
  memcpy(before,Disk,sizeof Disk);
  assert(!Build310() && Free330==6 && Next14(5)==6 && Next14(6)==0xfffffff);
  assert(Fetch14(6,buf) && buf[0]==0x42 && buf[32]==1 && !memcmp(buf+64,"FIRSTB~9DON",11));
  assert(!memcmp(before,Disk,sizeof Disk));Overlay310=0;
 }
 Disk[1][20]=7;memset(Disk[1]+21,0,3);Disk[5][480]=0;
 assert(!Build310() && !Free330 && Spill330==M[6]+7);
 Overlay310=0;
 Disk[1][20]=5;
 assert(Build310()==EFI_VOLUME_CORRUPTED && !Overlay310);
 Disk[4][0]=0;assert(Build310()==EFI_NOT_FOUND && !Overlay310);
 /* Two FAT copies and a directory ending at a cluster boundary. */
 memset(Disk,0,sizeof Disk);
 M[5]=16;Data14=3;Disk[0][16]=2;Disk[0][36]=1;
 for(int i=0;i<3;i++){
  memcpy(Disk[i+3],dirs[i],11);Disk[i+3][11]=16;Disk[i+3][26]=i+3;
 }
 memset(Disk[1],255,24);memcpy(Disk[2],Disk[1],512);
 memset(Disk[6],229,480);Disk[2][24]=1;
 assert(Build310()==EFI_VOLUME_CORRUPTED && !Overlay310);
 Disk[2][24]=0;memcpy(before,Disk,sizeof Disk);
 assert(!Build310() && Free330==6);
 assert(Fetch14(2,buf) && (U32p(buf+20)&0xfffffff)==6 && U32p(buf+24)==0xfffffff);
 assert(!memcmp(before,Disk,sizeof Disk));
 assert(Free330==6 && Bound340 && !Resize340(3) && Used340==1 && Cl340[0]==7);
 memcpy(Data290,"abc",3);
 assert(Fetch14(8,buf) && !memcmp(buf,"abc",3) && buf[3]==0);
 assert(Fetch14(7,buf) && U32p(buf+92)==3 && U16p(buf+90)==7);
 assert(Resize340(513)==EFI_VOLUME_FULL && Used340==1 && U32p(Entry340+28)==3);
 assert(!Resize340(0) && !Used340 && !Next14(7));
 assert(!memcmp(before,Disk,sizeof Disk));
 Overlay310=0;Sp14=2;
 memset(Disk+3,0,sizeof Disk-3*512);
 for(int i=0;i<3;i++){
  memcpy(Disk[i*2+3],dirs[i],11);Disk[i*2+3][11]=16;Disk[i*2+3][26]=i+3;
 }
 memset(Disk[9],229,448);
 assert(!Build310() && !Free330 && Spill330==M[6]+10);
 assert(!Resize340(1025) && Used340==2 && Next14(6)==7 && Next14(7)==0xfffffff);
 Data290[1024]=42;assert(Fetch14(13,buf) && buf[0]==42);
 assert(Fetch14(2,buf) && U32p(buf+24)==7 && U32p(buf+28)==0xfffffff);
 assert(Resize340(4097)==EFI_VOLUME_FULL);

}
'''
with tempfile.TemporaryDirectory() as t:
    exe=Path(t)/'fat'
    subprocess.run(['gcc','-Wall','-Werror','-fshort-wchar','-fsanitize=undefined','-fno-sanitize-recover=all','-x','c','-','-o',str(exe)],input=src,text=True,check=True)
    subprocess.run([str(exe)],timeout=5,check=True)
print('FAT overlay, unchanged media, existing file, alias, full sector and missing directory passed')
