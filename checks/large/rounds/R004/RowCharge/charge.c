/* Integer optimization of separate positive/negative tails.  Input bounds
   from charge.py are integers scaled by S, except for primes and indices. */
/* Use the standard headers whenever available. The minimal Windows
   Clang in the Lean toolchain has the CRT libraries but no C headers. */
#if defined(_WIN32) && defined(__has_include)
# if !__has_include(<stdio.h>) || !__has_include(<stdlib.h>)
#  define LRC_HEADERLESS_CRT
# endif
#endif
#ifdef LRC_HEADERLESS_CRT
extern int printf(const char *,...);
extern int scanf(const char *,...);
extern int _flushall(void);
extern int puts(const char *);
extern void abort(void);
static void flush_output(void) { (void)_flushall(); }
#else
#include <stdio.h>
#include <stdlib.h>
static void flush_output(void) { (void)fflush(NULL); }
#endif
static void assert(int pass){if(!pass)abort();}
typedef long long I;
typedef __int128 W;
#define S 1000000000LL
#define M 32
#define N 288
#define TMAX 510
#define PMAX 430
#define DMAX 40
#define KMAX 1200
static I grid[TMAX][N+1],L[PMAX],fee[PMAX];
static int ps[PMAX],who[PMAX][TMAX],count,nd,ncut;
static I cy[KMAX],ca[KMAX],cb[KMAX],tlo[TMAX],thi[TMAX];
static I mutual[TMAX][TMAX];static int which[TMAX][TMAX];
static I prices[DMAX];
typedef struct {I U,needplus,d,plus;} row;
static row rows[TMAX];
static I max(I a,I b){return a>=b?a:b;}
static I min(I a,I b){return a<=b?a:b;}
static I input(void){I a; int ok=scanf("%lld",&a); assert(ok==1); return a;}
static I up(W a,W b){assert(b>0); return (I)(a>0?(a+b-1)/b:a/b);}
static void setup(void){
  assert(input()==S && input()==M && input()==N);
  count=(int)input(); nd=(int)input();
  assert(0<count && count<TMAX && 0<nd && nd<=DMAX);
  for(int k=0;k<nd;k++){prices[k]=input();assert(prices[k]>=0 && prices[k]<=1000);}
  ncut=(int)input(); assert(1<ncut && ncut<KMAX);
  for(int k=0;k<ncut;k++){
    cy[k]=input();ca[k]=input();cb[k]=input();
    assert(cy[k]>=S && cy[k]<=3000*S && (k?cy[k]>cy[k-1]:cy[k]==S));
    assert(ca[k]>=0 && ca[k]<=30000*S && cb[k]>=0 && cb[k]<=4500000*S);
  }
  for(int i=1;i<count;i++){
    tlo[i]=input();thi[i]=input();
    assert(tlo[i]==thi[i-1] && tlo[i]<thi[i] && thi[i]<=S/2);
  }
  assert(thi[count-1]==S/2);
  for(int i=0;i<count;i++)for(int j=0;j<count;j++){
    I x=tlo[i],y=tlo[j],u=S,v=S,w=S;
    for(I r=1;r<=36;r++){
     u=(I)((W)u*(x+y)/S);v=up((W)v*x,S);w=up((W)w*y,S);
     if(r>1)mutual[i][j]+=max(0,(u-v-w)/(r*(r-1)));
    }
  }
  for(int i=0;i<count;i++)for(int j=1;j<=N;j++){
    grid[i][j]=input();assert(-10*S<grid[i][j] && grid[i][j]<10*S);
  }
  for(int p=0;p<PMAX;p++){
    ps[p]=(int)input(); L[p]=input(); fee[p]=input();
    assert(2<=ps[p] && ps[p]<=3000 && L[p]>S/2 && L[p]<9*S && fee[p]>0 && fee[p]<S);
    I ml=M*L[p];
    for(int i=0;i<count;i++){
      int best=1;
      for(int j=2;j<=N && j*S<ml;j++)
        if((W)grid[i][j]*(ml-best*S)<(W)grid[i][best]*(ml-j*S)) best=j;
      who[p][i]=best;
    }
  }
}
static void solve(I logbound){
  I total[DMAX],best[DMAX];
  assert(logbound>0 && logbound<50*S);
  I C=input(); I e=input(); I a=input(); I b=input();
  assert(S<=C && C<=15*S && e>0 && e<=S/2 && a>=0 && a<S && b>0 && b<S);
  for(int i=1;i<count;i++){
    row r; r.U=input(); r.needplus=input(); r.d=input(); r.plus=input();
    assert(0<r.U && r.U<=7*S/10 && 1<=r.needplus && r.needplus<=3001 && r.d>=0 && r.d<=S/2);
    rows[i]=r;
  }
  for(int i=count-1;i>=0;i--) for(int j=count-1;j>=0;j--){
    I l=tlo[i]+tlo[j],h=thi[i]+thi[j];
    I z=max(rows[i].d,rows[j].d);
    z=max(z,rows[i].d+rows[j].d-up((W)C*thi[i]*thi[j],S*S));
    I h1=min(l*(S-l),h*(S-h));
    I both=max(0,(h1-up((W)e*e,4))/(S+e));
    z=max(z,both);
    z=max(z,(rows[i].d+rows[j].d+both)/2);
    I num=max(max(0,z-a),rows[i].plus);
    int low=0,high=ncut;
    while(low+1<high){
      int t=(low+high)/2;
      if((W)(cy[t]-S)*b<=(W)num*S)low=t; else high=t;
    }
    if(i+1<count)low=(int)min(low,which[i+1][j]);
    if(j+1<count)low=(int)min(low,which[i][j+1]);
    which[i][j]=low;
  }
  for(int k=0;k<nd;k++)total[k]=up((W)logbound*prices[k],1000);
  for(int g=0;g<PMAX;g++){
    I p=ps[g],ml=M*L[g];
    I pos[TMAX]={0},neg[TMAX]={0},full[TMAX]={0},by[KMAX]={0};
    int ix[TMAX]={0},iy[TMAX]={0},nx=1,ny=1;
    for(int k=0;k<nd;k++)best[k]=0;
    for(int i=1;i<count;i++){
      row r=rows[i];
      W top=(W)(S-r.U)*ml;
      I j=(I)(top/(S*S)),rem=(I)(top%(S*S));
      assert(0<j && j<N);
      I t=grid[i][j]+up((W)(grid[i][j+1]-grid[i][j])*rem,S*S);
      full[i]=t; I u=t;
      {
        I z=who[g][i];
        if((W)z*S*S<=top){
          I trial=up((W)grid[i][z]*r.U*ml,(W)S*(ml-z*S));
          if(p==2)trial+=up((W)82*thi[i],100);
          if(trial<u)u=trial;
        }
      }
      if(t>pos[nx-1] && r.needplus<=p){pos[nx]=t;ix[nx++]=i;}
      if(u>0){neg[ny]=u;iy[ny++]=i;}
    }
    int top=0;
    for(int i=0;i<nx;i++)for(int j=0;j<ny;j++){
      int r=which[ix[i]][iy[j]];
      if(cy[r]>p*S)break;
      I x=tlo[ix[i]],yy=tlo[iy[j]];
      I corr=(I)((W)x*yy*(2*S+x+yy)/(2*(W)S*S));
      I ne=min(neg[j],full[iy[j]]-max(corr,mutual[ix[i]][iy[j]]));
      if(pos[i]+ne>by[r])by[r]=pos[i]+ne;
      if(r>top)top=r;
    }
    I previous=0;
    for(int h=0;h<=top;h++){
      if(by[h]<=previous)continue;
      previous=by[h];
      I penalty=(ca[h]*(p-1)+cb[h])/(p*(p-1));
      I rest=cb[h]/(p*(p-1));
      for(I a=3;a<=12;a++){
        rest=(I)((W)rest*(cy[h]-S)*(a-2)/((W)S*(p-1)*a));penalty+=rest;
      }
      assert(0<=penalty && penalty<5000000*S);
      for(int k=0;k<nd;k++){
        I val=by[h]-(I)((W)penalty*prices[k]/1000);
        if(val>best[k])best[k]=val;
      }
    }
    for(int k=0;k<nd;k++)total[k]+=best[k]-fee[g];
  }
  b=0;
  for(int k=1;k<nd;k++)if(total[k]<total[b])b=k;
  printf("%lld %lld\n",total[b],prices[b]); flush_output();
}
int main(void){
  setup();puts("READY");flush_output();
  for(;;){I l=input();if(!l)break;solve(l);}
  return 0;
}
