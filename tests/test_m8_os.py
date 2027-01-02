"""Synthetic RM1045 image, fastboot parser, sector trace and generated ACPI page."""
from pathlib import Path
import sys, subprocess, tempfile
root = Path(sys.argv[1]).resolve()
sys.path.insert(0,str(root))
import os370 as osmap

def put(b,p,n,size=2):
    b[p:p+size]=n.to_bytes(size,'little')
def rec(parent,name,cluster=0):
    buf=bytearray(1024)
    buf[:4]=b'FILE'
    put(buf,4,48)
    put(buf,6,3)
    put(buf,20,56)
    put(buf,22,1)
    buf[48:50]=buf[510:512]=buf[1022:]=b'XY'
    put(buf,56,48)
    put(buf,60,160,4)
    put(buf,76,24)
    put(buf,80,parent,6)
    buf[144]=len(name)
    buf[146:146+2*len(name)]=name.encode('utf-16le')
    if cluster:
        put(buf,216,128)
        put(buf,220,80,4)
        buf[224]=1
        put(buf,248,64)
        put(buf,264,20480 if name=='$MFT' else 8192,8)
        buf[280:285]=bytes([0x31,1])+cluster.to_bytes(3,'little')
        if name=='$MFT':
            buf[285:288]=bytes([0x11,1,4])
    return buf
boot=bytearray(512)
boot[3:11]=b'NTFS    '
boot[510:]=b'\x55\xaa'
put(boot,11,512)
boot[13]=32
boot[64]=246
put(boot,40,osmap.N-1,8)
put(boot,48,65536,8)
m=bytearray(20480)
for i,r in enumerate([(5,'$MFT',65536),(5,'Windows'),(1,'System32'),(2,'Boot'),(2,'Config')]):
    m[1024*i:1024*(i+1)]=rec(*r)
for i,r in enumerate([(3,'Winload.efi',10),(2,'ntoskrnl.exe',11),(4,'SYSTEM',12),(2,'hal.dll',13)],16):
    m[1024*i:1024*(i+1)]=rec(*r)
data={0:boot,1<<30:m[:16384],(65536+4)*16384:m[16384:]}
for i in range(10,14):
    data[i*16384]=(b'regf' if i==12 else b'MZ').ljust(512,b'\0')
def read(p,n):return data[p][:n]
assert osmap.locate(read)==[320,352,384,416]
data[11*16384]=bytes(512)
assert osmap.locate(read)==[320,0xffffff,384,416]
boot[13]=8
try: osmap.locate(read)
except ValueError: pass
else: raise AssertionError('invalid geometry passed')
print('Fragmented NTFS MFT, P2 targets, header mismatch and geometry passed')

src=(root/'M8Pkg/Gop/Gop.c').read_text()
lk=(root/'m8_handoff.c').read_text()
def part(s,a,b):
    i=s.index(a)
    return s[i:s.index(b,i)]
acpi=part(src,'STATIC CONST UINT8 T0[]={','S=gBS->InstallConfigurationTable(&Guid,B);')
acpi=acpi[:acpi.index('S=gBS->AllocatePages')]+acpi[acpi.index('CopyMem(B+0,'):]
acpi=acpi[:acpi.index('__asm__')]+acpi[acpi.index('Cpu&='):]
acpi=acpi.replace('gBS->FreePages(A,1);return EFI_CRC_ERROR;', 'assert(0);')
code=r'''
#include <string.h>
#include <stdint.h>
#include <assert.h>
#define STATIC static
#define CONST const
#define VOID void
typedef uint32_t UINT32,UINTN;
typedef uint8_t UINT8;
#define CopyMem memcpy
#define WriteUnaligned32(p,v) (*(p)=(v))
static unsigned targets370[4],reject,launch;
static void fastboot_fail(const char *msg){ reject++; }
static void cmd_m8win(const char *arg,void *data,unsigned sz){
  assert(!strcmp(arg,"24500 CONFIRM 1790000000"));
  assert(targets370[0]==320&&targets370[1]==352&&targets370[2]==384&&targets370[3]==0xffffff);
  Track370(targets370,0x521000); launch++;
}
'''
code=code.replace('static unsigned targets370',part(src,'STATIC UINT32 Target370','STATIC UINT32 BcdMap360')+'static unsigned targets370')
code+=part(lk,'static void cmd_m8os','static void cmd_m8view')
code+=part(src,'STATIC UINT8 Sum230','STATIC EFI_STATUS Acpi230')
code+=r'''
int main(void){
  unsigned A=0x33001000,Cpu=0x80000001;
  _Alignas(8) unsigned char B[4096]={0};
  cmd_m8os(" 000140000160000180ffffff 24500 CONFIRM 1790000000",0,0);
  assert(launch==1 && targets370[0]==0);
  cmd_m8os(" 000141000160000180ffffff 24500",0,0);
  cmd_m8os(" 000140000140000180ffffff 24500",0,0);
  cmd_m8os(" 521000000160000180ffffff 24500",0,0);
  cmd_m8os(" 00014",0,0);
  assert(launch==1 && reject==4);
  Observe370(321,(UINT8*)"MZ");
  assert(!Hit370[0] && !Hit370[1] && !Hit370[2] && Hit370[3]==0xffffffff);
  Observe370(320,(UINT8*)"MZ");
  Observe370(352,(UINT8*)"regf");
  Observe370(384,(UINT8*)"regf");
  assert(Hit370[0]==1 && Hit370[1]==2 && Hit370[2]==1);
''' + acpi + r'''
  assert(B[416+120]==12 && B[416+121]==24 && B[416+140]==2);
  assert(*(UINT32*)(B+416+128)==0xf9000000 && *(UINT32*)(B+416+76)==0xf9002000);
  assert(*(UINT32*)(B+108)==A+416 && *(UINT32*)(B+528)==1);
  assert(!memcmp(B+416,"APIC",4) && !Sum230(B+416,144));
  return 0;
}
'''
assert len('oem m8-os '+'f'*24+' 24500 CONFIRM 1790000000')<64
assert 'Sector15((UINTN)L,B);' in src and 'View310((UINT32)L,B);Sector15((UINTN)L,B)' in src
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)/'check'
    subprocess.run(['gcc','-std=c11','-Wall','-Werror','-fno-strict-aliasing','-x','c','-o',str(p),'-'],input=code,text=True,check=True)
    subprocess.run([str(p)],check=True)
print('Map parser, header read states and ACPI checksums/GICv2 passed')
