from pathlib import Path
import sys,subprocess,tempfile

def check_package(root):
    d=Path(root)/'M8Pkg/Gop'
    c=(d/'Clock.c').read_text()
    g=(d/'Gop.c').read_text()
    src=r'''
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#define STATIC static
#define EFI_FILE_MODE_READ 1ULL
#define EFI_FILE_MODE_WRITE 2ULL
#define EFI_FILE_MODE_CREATE (1ULL<<63)
#define EFI_ERROR(x) ((x)<0)
#define EFI_NOT_FOUND -14
#define EFI_WRITE_PROTECTED -8
#define EFI_INVALID_PARAMETER -2
typedef int EFI_STATUS;
typedef unsigned long long UINT64;
typedef unsigned short CHAR16;
#include <string.h>
#include <stdlib.h>
#define EFIAPI
#define EFI_SUCCESS 0
#define EFI_ACCESS_DENIED -15
#define EFI_VOLUME_FULL -11
#define EFI_DEVICE_ERROR -7
#define EFI_UNSUPPORTED -3
#define EFI_WARN_DELETE_FAILURE 2
#define EFI_FILE_DIRECTORY 16
#define MAX_UINT64 UINT64_MAX
#define MIN(a,b) ((a)<(b)?(a):(b))
#define ZeroMem(p,n) memset(p,0,n)
#define CopyMem memcpy
#define FreePool free
#define TRUE 1
#define FALSE 0
typedef int BOOLEAN, EFI_GUID;
typedef struct {int Attribute;} EFI_FILE_INFO;
static int gEfiFileInfoGuid;
#define CompareGuid(a,b) ((a)==(b))
typedef uint8_t UINT8;
typedef size_t UINTN;
typedef void VOID;
typedef struct file EFI_FILE_PROTOCOL;
struct file {
 int (*Close)(EFI_FILE_PROTOCOL*),(*Delete)(EFI_FILE_PROTOCOL*);
 int (*Read)(EFI_FILE_PROTOCOL*,UINTN*,void*),(*Write)(EFI_FILE_PROTOCOL*,UINTN*,void*);
 int (*SetPosition)(EFI_FILE_PROTOCOL*,UINT64);
 int (*GetInfo)(EFI_FILE_PROTOCOL*,EFI_GUID*,UINTN*,void*);
};
typedef struct {EFI_FILE_PROTOCOL F;UINTN Pos,Bytes;BOOLEAN Writable290;CHAR16 Name[256];} FILE8;
static int M[16],Use210=1;
static int NewFile(int i,EFI_FILE_PROTOCOL **o){*o=calloc(1,sizeof(FILE8));return 0;}
static int InfoF(EFI_FILE_PROTOCOL *f,EFI_GUID *g,UINTN *n,void *b){return -3;}
static int Closed, Found, Draw;
static int closef(EFI_FILE_PROTOCOL *F){Closed++;return 0;}
static EFI_FILE_PROTOCOL obj={closef};
static int Resolve280(EFI_FILE_PROTOCOL *f,EFI_FILE_PROTOCOL **o,CHAR16 *p,UINT64 m,UINT64 a){
 if(!Found)*o=&obj;
 return Found;
}
static void Draw151(int n,char *s,int code){Draw++;}
static UINT8 Data290[4096],entry[96],*Entry340=entry+64;
static int Bound340,Fail340;
static int Resize340(UINTN n){return Fail340;}
''' +g[g.index('STATIC UINTN Bytes290'):g.index('STATIC EFI_STATUS EFIAPI OpenF(')]+r'''
int main(void){
 EFI_FILE_PROTOCOL *out=NULL;
 CHAR16 name[]={65,0};
 Found=-14;
 assert(OpenFImpl(&obj,&out,name,3,0)==-14 && !out);
 assert(OpenFImpl(&obj,&out,name,EFI_FILE_MODE_CREATE|3,0)==-8 && !out);
 Found=-7;
 assert(OpenFImpl(&obj,&out,name,3,0)==-7 && !out);
 Found=0;
 assert(OpenFImpl(&obj,&out,name,3,0)==-8 && !out && Closed==1);
 assert(OpenFImpl(&obj,&out,name,EFI_FILE_MODE_CREATE|3,0)==-8 && !out && Closed==2);
 assert(OpenFImpl(&obj,&out,name,2,0)==-2 && !out);
 assert(OpenFImpl(&obj,&out,name,1,0)==0 && out==&obj && Draw==5);
 puts("OpenFImpl: 7 cases passed");
 UINT64 create=EFI_FILE_MODE_CREATE|3;
 UINTN n=3;
 char buf[8]={0};
 CHAR16 alias[]=L"\\windows\\SYSTEM32\\BOOT\\FirstBootPostFlash.Done";
 assert(Matches290(alias));
 assert(!Matches290(L"\\Windows\\System32\\boot\\FirstBootPostFlash.DoneX"));
 assert(!Matches290(L"\\Windows\\System32\\boot\\FirstBootPostFlash$Done"));
 Found=-14;
 M[14]=1;
 assert(OpenFImpl(&obj,&out,alias,create,0)==-8);
 M[14]=0;M[15]=1;assert(OpenFImpl(&obj,&out,alias,create,0)==-8);
 M[15]=4;assert(!OpenFImpl(&obj,&out,alias,create,0));assert(!out->Delete(out));
 M[15]=0;Checked290=0;
 Found=0;
 assert(OpenFImpl(&obj,&out,alias,create,0)==-8 && !Present290);
 Found=-7;
 assert(OpenFImpl(&obj,&out,alias,create,0)==-7);
 Found=-14;
 assert(OpenFImpl(&obj,&out,alias,1,0)==-14);
 assert(OpenFImpl(&obj,&out,alias,create,0)==0 && Present290);
 assert(out->Write(out,&n,"m8!")==0 && Bytes290==3);
 n=4094;assert(out->Write(out,&n,"x")==-11 && !n && Bytes290==3);
 assert(out->SetPosition(out,4)==-3);
 out->Close(out);
 assert(OpenFImpl(&obj,&out,alias,1,0)==0);
 n=8;assert(out->Read(out,&n,buf)==0 && n==3 && !memcmp(buf,"m8!",3));
 assert(out->Write(out,&n,buf)==-15);
 assert(out->Read(out,&n,buf)==0 && !n);
 out->Close(out);
 assert(OpenFImpl(&obj,&out,alias,3,0)==0);
 assert(!out->Delete(out) && !Present290 && !Bytes290);
 M[15]=6;Checked290=0;assert(!OpenFImpl(&obj,&out,alias,1,0) && Present290);out->Close(out);Present290=0;
 M[15]=12;assert(OpenFImpl(&obj,&out,alias,create,0)==-8);
 Found=0;Checked290=0;Bound340=1;
 assert(OpenFImpl(&obj,&out,name,create,0)==-8);
 assert(OpenFImpl(&obj,&out,alias,create,EFI_FILE_DIRECTORY)==-8);
 assert(!OpenFImpl(&obj,&out,alias,create,0) && Present290 && entry[0]==0x42);
 Fail340=-11;n=3;assert(out->Write(out,&n,"x")==-11 && !n && !Bytes290);
 Fail340=0;n=3;assert(!out->Write(out,&n,"abc") && Bytes290==3);
 out->Close(out);
 assert(!OpenFImpl(&obj,&out,alias,3,0));
 n=3;assert(!out->Read(out,&n,buf) && !memcmp(buf,"abc",3));
 assert(!out->Delete(out) && !entry[0] && !Bytes290);
 assert(OpenFImpl(&obj,&out,alias,1,0)==-14);
 assert(!OpenFImpl(&obj,&out,alias,create,0) && entry[0]==0x42);
 assert(!out->Delete(out));
 Bound340=0;Found=-14;
 M[14]=2;Checked290=0;M[15]=2;
 assert(!OpenFImpl(&obj,&out,alias,1,0) && Present290 && !Bytes290);
 out->Close(out);
 assert(!Handles290);
 puts("RAM marker: scope, fallback, readback, bounds, permissions, delete and simulation passed");
}
'''
    with tempfile.TemporaryDirectory() as tmp:
        test=Path(tmp)/'open.c'
        exe=Path(tmp)/'check'
        test.write_text(src)
        subprocess.run(['gcc','-fshort-wchar','-Wall','-Werror',str(test),'-o',str(exe)],check=True)
        subprocess.run([str(exe)],check=True,timeout=10)
    assert 'RESET BEFORE EXIT' in c
    for k in ['WriteB','DiskWrite14','WriteF','SetF']:
        assert 'EFI_WRITE_PROTECTED' in next(z for z in g.splitlines() if 'EFIAPI '+k+'(' in z)
    print('Storage write guards present')

if __name__=='__main__':
    check_package(sys.argv[1])
