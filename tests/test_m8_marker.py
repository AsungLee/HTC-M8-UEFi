"""Combine the synthetic FAT volume and file handle harnesses to test shared data."""
from pathlib import Path
import runpy,subprocess,tempfile
root=Path(__file__).resolve().parent
s=runpy.run_path(str(root/'test_m8_view.py'))
src=s['src'];g=s['g']
o=(root/'test_m8_open.py').read_text()
f=o[o.index('typedef struct file'):o.index('static UINT8 Data290')].replace('static int M[16],Use210=1;','static int Use210=1;')
a=src.index('int main(void)')
src=src[:a]+"""
#include <stdlib.h>
#define EFIAPI
#define EFI_FILE_MODE_READ 1ULL
#define EFI_FILE_MODE_WRITE 2ULL
#define EFI_FILE_MODE_CREATE (1ULL<<63)
#define EFI_WRITE_PROTECTED -8
#define EFI_INVALID_PARAMETER -2
#define EFI_ACCESS_DENIED -15
#define EFI_WARN_DELETE_FAILURE 2
#define EFI_FILE_DIRECTORY 16
#define MAX_UINT64 UINT64_MAX
#define MIN(a,b) ((a)<(b)?(a):(b))
#define FreePool free
typedef uint64_t UINT64;
typedef int EFI_GUID;
typedef struct {int Attribute;} EFI_FILE_INFO;
static int gEfiFileInfoGuid;
#define CompareGuid(a,b) ((a)==(b))
"""+f+g[g.index('STATIC UINTN Bytes290'):g.index('STATIC EFI_STATUS EFIAPI OpenF(')]+src[a:]
a=src.index(' assert(Free330==6 && Bound340')
src=src[:a]+"""
 EFI_FILE_PROTOCOL *out=NULL;
 M[15]=12;Found=0;
 assert(!OpenFImpl(&obj,&out,Path290,EFI_FILE_MODE_CREATE|3,0));
 UINTN bytes=3;
 assert(!out->Write(out,&bytes,"abc"));
 out->Close(out);
 UINTN cluster,len;BOOLEAN folder;
 assert(!Find14(5,L"FirstBootPostFlash.Done",&cluster,&len,&folder));
 assert(cluster==7 && len==3 && !folder);
 assert(Fetch14(8,buf) && !memcmp(buf,"abc",3));
 assert(!OpenFImpl(&obj,&out,Path290,3,0));
 assert(!out->Delete(out));
 assert(Find14(5,L"FirstBootPostFlash.Done",&cluster,&len,&folder)==EFI_NOT_FOUND);
 assert(!memcmp(before,Disk,sizeof Disk));
}
"""
with tempfile.TemporaryDirectory() as tmp:
    exe=Path(tmp)/'marker'
    subprocess.run(['gcc','-Wall','-Werror','-fshort-wchar','-fsanitize=undefined','-fno-sanitize-recover=all','-x','c','-','-o',str(exe)],input=src,text=True,check=True)
    subprocess.run([str(exe)],check=True,timeout=10)
print("Combined marker open/write/FAT lookup/sector content/delete verified")
