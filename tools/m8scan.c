// HTC M8 8.10.15143.154 read-only NBH input. C99, macOS/Linux.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <setjmp.h>
#include <sys/mman.h>
#include <sys/stat.h>
#include <fcntl.h>
#include <unistd.h>
#define BS 67108864u
static unsigned char out[BS];
static const uint8_t *src;
static size_t bit,limit,used;
static jmp_buf fail;
static unsigned u32(const uint8_t *p){return p[0]|p[1]<<8|p[2]<<16|(unsigned)p[3]<<24;}
static unsigned get(unsigned n){
 if(n>24 || bit+n>limit)longjmp(fail,1);
 unsigned v=0;
 while(n){unsigned j=8-bit%8,k=n<j?n:j;v=(v<<k)|((src[bit/8]>>(j-k))&((1u<<k)-1));bit+=k;n-=k;}
 return v;
}
typedef struct {int fixed,first[17],count[17],base[17],sym[512];} Tree;
static void build(Tree*t,int*a,int n){
 memset(t,0,sizeof(*t));t->fixed=-1;int c=0,b=0;
 for(int k=1;k<=16;k++){
  c*=2;t->first[k]=c;t->base[k]=b;
  for(int j=0;j<n;j++)if(a[j]==k){t->sym[b++]=j;c++;t->count[k]++;}
 }
 if(c!=65536)longjmp(fail,2);
}
static int readcode(Tree*t){
 if(t->fixed>=0)return t->fixed;
 int c=0;
 for(int k=1;k<=16;k++){c=2*c+get(1);int j=c-t->first[k];if(j>=0&&j<t->count[k])return t->sym[t->base[k]+j];}
 longjmp(fail,3);
}
static void pt(Tree*t,int w,int special){
 int n=get(w),a[40]={0},i=0;
 if(!n){t->fixed=get(w);return;}
 while(i<n){int v=get(3);if(v==7)while(get(1))if(++v>16)longjmp(fail,4);a[i++]=v;if(special&&i==3)i+=get(2);}
 build(t,a,n);
}
static int decode(const uint8_t*p,size_t len,size_t target){
 src=p;bit=0;limit=len*8;used=0;int err=setjmp(fail);if(err)return err;
 while(used<target){
  unsigned cnt=get(16);if(!cnt)cnt=65536;
  Tree t,c,d;pt(&t,5,1);int n=get(9),a[512]={0},i=0;
  if(!n)c.fixed=get(9);else{
   while(i<n){int v=readcode(&t);if(v<3)i+=v==0?1:v==1?get(4)+3:get(9)+20;else a[i++]=v-2;}
   build(&c,a,n);
  }
  pt(&d,5,0);
  while(cnt-- && used<target){
   int v=readcode(&c);
   if(v<256)out[used++]=v;
   else{
    int k=readcode(&d);if(k>25)longjmp(fail,5);
    unsigned dist=1;if(k)dist+=(1u<<(k-1))+get(k-1);
    if(dist>used||v>509||used+v-253>BS)longjmp(fail,6);
    for(int j=0;j<v-253;j++){out[used]=out[used-dist];used++;}
   }
  }
 }
 return used==target?0:7;
}
#ifndef SAMPLE
int main(int argc,char**argv){
 if(argc!=2)return 1;
 int fd=open(argv[1],O_RDONLY);struct stat st;
 if(fd<0||fstat(fd,&st)||st.st_size!=883449752){puts("Expected original 883449752-byte RUU");return 1;}
 size_t len=st.st_size;const uint8_t*b=mmap(NULL,len,PROT_READ,MAP_PRIVATE,fd,0);
 if(b==MAP_FAILED||memcmp(b,"Htc@egi$",8)||memcmp(b+0xbce26e,"W6A%",4))return 1;
 size_t pos=0xbce46e,offs[38]={0},total=0;unsigned found=0;
 for(size_t j=pos;j+520<=len;j++){
  if(b[j]!=0x54||u32(b+j)!=0x98651254)continue;
  unsigned i=u32(b+j+4),z=u32(b+j+8);
  if(i>=38||z<9||z>BS+8||j+512+z>len||u32(b+j+512)!=z-8||u32(b+j+516)>BS)continue;
  printf("Block %02u at 0x%zx packed=%u raw=%u gap=%lld\n",i,j,z,u32(b+j+516),(long long)j-(long long)pos);
  if(offs[i]){puts("Duplicate block");return 1;}
  offs[i]=j;found++;pos=j+512+z;
 }
 printf("Found %u/38 headers\n",found);
 unsigned ok=0;
 for(unsigned i=0;i<38;i++){
  size_t j=offs[i];if(!j){printf("Missing %u\n",i);continue;}
  unsigned z=u32(b+j+512),raw=u32(b+j+516);
  if(raw!=(i==37?0x7b4000:BS)){printf("Block %u unexpected size %u\n",i,raw);continue;}
  int e=decode(b+j+520,z,raw);
  printf("Decode %02u status=%d output=%zu input_end=0x%zx\n",i,e,used,j+520+bit/8);
  if(!i && used>=19852)printf("NTFS=%d MainOS=%d\n",!memcmp(out+3,"NTFS    ",8),!memcmp(out+19840,"M\0a\0i\0n\0O\0S\0",12));
  if(!e){total+=raw;ok++;}
  fflush(stdout);
 }
 printf("Decoded %u/38, total=%zu bytes. No disk image written.\n",ok,total);
 return ok==38?0:2;
}
#endif
