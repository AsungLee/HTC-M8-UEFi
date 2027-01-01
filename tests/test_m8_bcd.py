"""Synthetic registry hive and read-only FAT directory tests for bcd350."""
import contextlib, io, struct, sys
from pathlib import Path
sys.path.insert(0,str(Path(sys.argv[1]).resolve()))
import bcd350 as m
h=bytearray(4128)
h[:4]=b'regf'
def pack(buf,off,*numbers):
    struct.pack_into('<'+'I'*len(numbers),buf,off,*numbers)
def cell(data):
    ref=len(h)-4096
    total=(len(data)+11)&~7
    h.extend(struct.pack('<i',-total)+data+bytes(total-4-len(data)))
    return ref
def key(name,children=(),value=None):
    b=bytearray(76)+name.encode()
    b[:4]=b'nk \0'
    struct.pack_into('<H',b,72,len(name))
    if children:
        pack(b,20,len(children))
        pack(b,28,cell(b'li'+struct.pack('<H',len(children))+b''.join(struct.pack('<I',i) for i in children)))
    if value:
        raw=(value+'\0').encode('utf-16le')
        v=bytearray(20)+b'Element'
        v[:4]=b'vk\x07\0'
        pack(v,4,len(raw),cell(raw),3,1)
        pack(b,36,1,cell(struct.pack('<I',cell(v))))
    return cell(b)
def obj(guid,code,string):
    return key(guid,[key('Elements',[key(code,value=string)])])
manager=obj('{9dea862c-5cdd-4e70-acc1-f32b344d4795}','23000003','{test}')
app=obj('{test}','12000002',r'\Windows\System32\winload.efi')
pack(h,36,key('BCD',[key('Objects',[manager,app])]),20480)
h.extend(bytes(24576-len(h)))
out=io.StringIO()
with contextlib.redirect_stdout(out):
    m.report(m.parse(h))
assert '* {test} \\Windows\\System32\\winload.efi' in out.getvalue()
esp=bytearray((m.Q-m.P)*512)
struct.pack_into('<HBHB',esp,11,512,1,32,2)
pack(esp,36,608,0,2)
esp[510:512]=b'\x55\xaa'
for i,n in enumerate([b'EFI        ',b'MICROS~1   ',b'BOOT       ',b'BCD        ']):
    p=(1248+i)*512
    esp[p:p+11]=n
    esp[p+11]=16 if i<3 else 32
    esp[p+26]=i+3
    pack(esp,p+28,len(h) if i==3 else 0)
for i in range(6,54):
    pack(esp,16384+i*4,i+1 if i<53 else 0xfffffff)
esp[1252*512:1300*512]=h
class MockCRC:
    @staticmethod
    def crc32(data):
        assert data==h
        return 0x0b16892f
m.zlib=MockCRC
assert m.inventory(esp)==h
pack(esp,16384+6*4,6)
try: m.inventory(esp)
except ValueError: pass
else: raise AssertionError('cyclic FAT accepted')
print('Synthetic BCD path, default and FAT loop tests passed')

# Model the observed RM1045 manager, its one-time application and the OS loader.
h=bytearray(4128)
h[:4]=b'regf'
def app360(guid,fields):
    return key(guid,[key('Elements',[key(code,value=data) for code,data in fields])])
manager=app360(m.MANAGER,[('23000003',m.WIN),('24000002',m.MOBILE.upper()+'\0')])
mobile=app360(m.MOBILE,[('12000002',r'\Windows\System32\Boot\mobilestartup.efi')])
device='\0'*8+'\x06\0'
win=app360(m.WIN,[('12000002',r'\Windows\System32\Boot\winload.efi'),('11000001',device),('21000001',device)])
pack(h,36,key('BCD',[key('Objects',[manager,mobile,win])]),20480)
h.extend(bytes(24576-len(h)))
orig=bytes(h)
import zlib
m.zlib=zlib
try: m.plan(orig)
except ValueError: pass
else: raise AssertionError('wrong CRC accepted')
m.zlib=MockCRC
off=m.plan(h)
assert off==h.index(m.MOBILE.upper().encode('utf-16le')) and orig==h
h[off+2]=ord('9')
try: m.plan(h)
except ValueError: pass
else: raise AssertionError('different bootsequence accepted')
print('Synthetic bootsequence, offset, loader device, CRC rejection and unmodified input passed')
