"""Host checks for the V3 reset diagnostics and optional key comparison."""
from pathlib import Path
import subprocess
import sys
import tempfile

def extract(src, start, end):
    i = src.index(start)
    return src[i:src.index(end, i)]

def check(root):
    pkg = Path(root)/'M8Pkg/Gop'
    g = (pkg/'Gop.c').read_text()
    c = (pkg/'Clock.c').read_text()
    source = r'''
#include <assert.h>
#include <stdint.h>
#include <string.h>
#define STATIC static
#define CONST const
#define EFIAPI
#define TRUE 1
#define EFI_VARIABLE_BOOTSERVICE_ACCESS 2
#define EFI_VARIABLE_RUNTIME_ACCESS 4
#define EFI_BUFFER_TOO_SMALL -5
#define EFI_NOT_FOUND -14
#define CompareGuid(a,b) (!memcmp(a,b,sizeof(EFI_GUID)))
#define CopyMem memcpy
typedef uint8_t UINT8;
static void Signal250(int n){}
#define FALSE 0
#define EFI_ERROR(x) ((x)<0)
#define EFI_INVALID_PARAMETER -2
#define EFI_NOT_READY -6
#define EFI_SUCCESS 0
#define SCAN_UP 1
typedef void VOID;
typedef int EFI_STATUS,EFI_SIMPLE_TEXT_INPUT_PROTOCOL;
typedef char CHAR8;
typedef unsigned short CHAR16;
typedef uint32_t UINT32;
typedef unsigned UINTN;
typedef struct {UINT32 Data1; CHAR16 Data2,Data3; unsigned char Data4[8];} EFI_GUID;
typedef struct {CHAR16 ScanCode,UnicodeChar;} EFI_INPUT_KEY;
static int Active15=1,Pin300,Up300,Gone,Virtual,Keys14,Pending14,Held15,Key15;
static UINT32 M[16], Fields[21];
static void Field15(UINTN i,const char *s,UINT32 v,int f){Fields[i]=v;}
static void Line(const char *s,int n){}
static void Poll14(void){}
''' + extract(g,'STATIC EFI_STATUS Protocol300','STATIC EFI_STATUS EFIAPI Locate8Impl') + extract(
        g,'STATIC EFI_STATUS EFIAPI Key14Impl','STATIC EFI_STATUS EFIAPI Key14('
    ) + extract(c,'STATIC CHAR8 Var300','STATIC EFI_STATUS EFIAPI Set250') + r'''
int main(void){
 EFI_GUID G={0xabcdef01,0xff22,0x4455,{0x88,0x99,0xaa,0xbb,0xcc,0xdd,0xee,0xff}};
 EFI_INPUT_KEY k;
 assert(Key14Impl(0,&k)==-6 && !Up300);
 M[15]=4;
 assert(Key14Impl(0,&k)==0 && k.ScanCode==1 && !k.UnicodeChar);
 assert(Key14Impl(0,&k)==-6);
 Up300=0;Pending14=2;
 assert(Key14Impl(0,&k)==0 && k.ScanCode==2 && Key14Impl(0,&k)==-6);
 Up300=0;Held15=1;
 assert(Key14Impl(0,&k)==-6 && Up300);
 assert(Protocol300("fail",&G,-14)==-14 && Pin300 && Fields[1]==(UINT32)-14);
 assert(Fields[2]==G.Data1 && Fields[3]==0xff224455 && Fields[4]==0x8899aabb && Fields[5]==0xccddeeff);
 assert(Protocol300("ok",&G,0)==0 && Fields[1]==(UINT32)-14);
 Note300(0,L"abcdefghijklmnopqrstuvwxy",&G);
 assert(!strcmp(Var300[0],"abcdefghijklmnopqrstuvwx") && Vendor300[0]==G.Data1);
 Note300(1,L"X\nY",&G);
 assert(!strcmp(Var300[1],"X?Y"));
 Gone=1;Note300(1,L"ignored",&G);
 Gone=0;Virtual=1;Note300(0,L"ignored",&G);
 assert(Count300[0]==1 && Count300[1]==1);
 Virtual=0;
 for(int i=1;i<=9;i++){G.Data1=i;Note300(0,L"test",&G);}
 assert(Rows340==6 && Guid340[Next340]==3 && Guid340[(Next340+5)%6]==8 && Vendor300[0]==9);
 EFI_GUID global=Global350;
 CHAR16 name[11]={0};
 UINT8 value=99;
 UINT32 attr=0;
 UINTN size=0;
 assert(Read250(L"SetupMode",&global,&attr,&size,0)==-5 && size==1 && attr==6);
 assert(!Read250(L"SetupMode",&global,&attr,&size,&value) && value==1);
 assert(!Read250(L"SecureBoot",&global,0,&size,&value) && value==0);
 assert(Read250(L"DeviceID",&G,0,&size,&value)==-14);
 global.Data4[7]^=1;
 assert(Read250(L"SetupMode",&global,0,&size,&value)==-14);
 assert(Hits350==2 && Small350==1 && Miss350==2);
 size=2;
 assert(Next250(&size,name,&global)==-5 && size==20);
 assert(!Next250(&size,name,&global) && !memcmp(name,L"SetupMode",20));
 assert(Next250(&size,name,&global)==-5 && size==22);
 assert(!Next250(&size,name,&global) && !memcmp(name,L"SecureBoot",22));
 assert(Next250(&size,name,&global)==-14);

}
'''
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp)/'check'
        subprocess.run(['gcc','-Wall','-Werror','-fshort-wchar','-x','c','-','-o',str(exe)],
                       input=source,text=True,check=True)
        subprocess.run([str(exe)],check=True,timeout=10)
    print('One-shot key, GUID display and variable diagnostics passed')

if __name__ == '__main__':
    check(sys.argv[1])
