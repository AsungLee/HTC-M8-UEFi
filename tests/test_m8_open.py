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
typedef struct file {void (*Close)(struct file*);} EFI_FILE_PROTOCOL;
static int Closed, Found, Draw;
static void closef(EFI_FILE_PROTOCOL *F){Closed++;}
static EFI_FILE_PROTOCOL obj={closef};
static int Resolve280(EFI_FILE_PROTOCOL *f,EFI_FILE_PROTOCOL **o,CHAR16 *p,UINT64 m,UINT64 a){
 if(!Found)*o=&obj;
 return Found;
}
static void Draw151(int n,char *s,int code){Draw++;assert(code==Found);}
''' +g[g.index('STATIC EFI_STATUS OpenFImpl'):g.index('STATIC EFI_STATUS EFIAPI OpenF(')]+r'''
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
}
'''
    with tempfile.TemporaryDirectory() as tmp:
        test=Path(tmp)/'open.c'
        exe=Path(tmp)/'check'
        test.write_text(src)
        subprocess.run(['gcc','-Wall','-Werror',str(test),'-o',str(exe)],check=True)
        subprocess.run([str(exe)],check=True,timeout=10)
    assert 'RESET BEFORE EXIT' in c
    for k in ['WriteB','DiskWrite14','WriteF','SetF']:
        assert 'EFI_WRITE_PROTECTED' in next(z for z in g.splitlines() if 'EFIAPI '+k+'(' in z)
    print('Storage write guards present')

if __name__=='__main__':
    check_package(sys.argv[1])
