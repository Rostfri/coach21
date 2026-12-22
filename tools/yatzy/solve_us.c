// Optimal strategi för Yatzy med amerikanska regler (5 tärningar, 13 rutor), en spelare.
// Bonus 35 vid 63 i övre delen, 100 poäng per extra Yatzy (när Yatzy-rutan har 50) och tvingande joker:
// slår man fem lika när Yatzy-rutan är ifylld måste siffrans ruta i övre delen användas om den är ledig,
// annars en valfri ledig ruta i undre delen (kåk 25, liten stege 30, stor stege 40), annars 0 i övre delen.
//
// Läge = (ifyllda rutor, bit 13 = Yatzy-rutan har 50, summa i övre delen upp till 63).
// Rutor: 0-5 ettor-sexor, 6 tretal, 7 fyrtal, 8 kåk, 9 liten stege, 10 stor stege, 11 Yatzy, 12 chans.
// Skriver yatzy_us_ev.bin: (mask|flagga<<13)*64+summa -> förväntad återstående poäng * 100, uint16 little endian.
// Tyska regler (-DTYSKA): 50 i stället för 100 poäng per extra Yatzy, och då får valfri ledig ruta sin högsta möjliga poäng.
// Har Yatzy-rutan nollats räknas fem lika som ett vanligt slag. Skriver yatzy_de_ev.bin.
// Bygg: gcc -O3 -march=native -o solve_us solve_us.c && ./solve_us && gzip -9n yatzy_us_ev.bin
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define NC 13
#define Y 11
#define LOWER 0x1fc0
#ifdef TYSKA
#define UT "yatzy_de_ev.bin"
#else
#define UT "yatzy_us_ev.bin"
#endif
static int R[252][6],K[462][6],KN[462],nr,nk,sc[252][NC],jk[252][NC],five[252],trS[463],trR[4368],rkN[252],rk[252][32];
static double trP[4368],p0[252];
static double fact(int n){double f=1;for(int i=2;i<=n;i++)f*=i;return f;}
static void gen(int d,int left,int*c){if(d==6){memcpy(K[nk],c,24);KN[nk]=5-left;nk++;if(!left)memcpy(R[nr++],c,24);return;}
  for(int k=0;k<=left;k++){c[d]=k;gen(d+1,left-k,c);}c[d]=0;}
static int run(int*c){int b=0,n=0;for(int f=0;f<6;f++){n=c[f]?n+1:0;if(n>b)b=n;}return b;}
int main(void){
  int c[6]={0};gen(0,5,c);
  for(int r=0;r<nr;r++){int*q=R[r],sum=0,mx=0,h3=0,h2=0;five[r]=-1;
    for(int f=0;f<6;f++){sum+=q[f]*(f+1);if(q[f]>mx)mx=q[f];h3|=q[f]==3;h2|=q[f]==2;if(q[f]==5)five[r]=f;sc[r][f]=q[f]*(f+1);}
    sc[r][6]=mx>=3?sum:0;sc[r][7]=mx>=4?sum:0;sc[r][8]=h3&&h2?25:0;sc[r][9]=run(q)>=4?30:0;sc[r][10]=run(q)>=5?40:0;sc[r][11]=mx==5?50:0;sc[r][12]=sum;
    memcpy(jk[r],sc[r],sizeof sc[r]);jk[r][8]=25;jk[r][9]=30;jk[r][10]=40;}
  int t=0;
  for(int k=0;k<nk;k++){trS[k]=t;int m=5-KN[k];
    for(int r=0;r<nr;r++){double p=fact(m);int ok=1;for(int f=0;f<6;f++){int a=R[r][f]-K[k][f];if(a<0){ok=0;break;}p/=fact(a);}
      if(!ok)continue;for(int i=0;i<m;i++)p/=6;trR[t]=r;trP[t++]=p;rk[r][rkN[r]++]=k;if(!KN[k])p0[r]=p;}}
  trS[nk]=t;if(nr!=252||nk!=462||t!=4368)return 1;
  static unsigned char reach[64][64];reach[0][0]=1;
  for(int m=0;m<64;m++)for(int u=0;u<64;u++)if(reach[m][u])for(int f=0;f<6;f++)if(!(m>>f&1))for(int n=0;n<6;n++){int s=u+n*(f+1);reach[m|1<<f][s>63?63:s]=1;}
  double*E=calloc(16384*64,sizeof*E);
  for(int mask=8190;mask>=0;mask--)for(int fl=0;fl<2;fl++){if(fl&&!(mask>>Y&1))continue;
    for(int up=0;up<64;up++){if(!reach[mask&63][up])continue;
      double a[252],kv[462],b[252];
      for(int r=0;r<nr;r++){int allow=~mask&8191,*s=sc[r],f=five[r];double plus=0,best=-1;
        
#ifdef TYSKA
        static const int top[NC]={5,10,15,20,25,30,30,30,25,30,40,50,30};
        if(f>=0&&fl){plus=50;s=(int*)top;}
#else
        if(f>=0&&mask>>Y&1){if(fl)plus=100;if(allow>>f&1)allow=1<<f;else if(allow&LOWER){allow&=LOWER;s=jk[r];}}
#endif
        for(int k=0;k<NC;k++)if(allow>>k&1){int nu=up,g=fl;double v=s[k]+plus;if(k<6){nu+=s[k];if(nu>=63){nu=63;if(up<63)v+=35;}}if(k==Y&&s[k])g=1;
          v+=E[((mask|1<<k)|g<<13)*64+nu];if(v>best)best=v;}
        a[r]=best;}
      for(int st=0;st<2;st++){for(int k=0;k<nk;k++){double v=0;for(int i=trS[k];i<trS[k+1];i++)v+=trP[i]*a[trR[i]];kv[k]=v;}
        for(int r=0;r<nr;r++){double m=-1;for(int i=0;i<rkN[r];i++)if(kv[rk[r][i]]>m)m=kv[rk[r][i]];b[r]=m;}memcpy(a,b,sizeof a);}
      double v=0;for(int r=0;r<nr;r++)v+=p0[r]*a[r];E[(mask|fl<<13)*64+up]=v;}}
  double mx=0;FILE*o=fopen(UT,"wb");
  for(int i=0;i<16384*64;i++){if(E[i]>mx)mx=E[i];unsigned short v=(unsigned short)(E[i]*100+.5);fwrite(&v,2,1,o);}fclose(o);
  printf("optimalt snitt %.4f, högsta värde %.2f (måste vara < 655)\n",E[0],mx);return mx<655?0:1;}
