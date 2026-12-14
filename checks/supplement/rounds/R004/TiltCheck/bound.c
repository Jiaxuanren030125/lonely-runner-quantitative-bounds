/* Independent replay of TiltReview witnesses. Untrusted grid and logarithm
   inputs must come from check.py. No floating point or compiler intrinsics. */
/* Use the standard headers whenever available. The minimal Windows
   Clang in the Lean toolchain has the CRT libraries but no C headers. */
#if defined(_WIN32) && defined(__has_include)
# if !__has_include(<stdio.h>) || !__has_include(<stdlib.h>)
#  define LRC_HEADERLESS_CRT
# endif
#endif
#ifdef LRC_HEADERLESS_CRT
extern int scanf(const char *, ...);
extern int printf(const char *, ...);
extern int _flushall(void);
extern void exit(int);
static void flush_output(void) { (void)_flushall(); }
#else
#include <stdio.h>
#include <stdlib.h>
static void flush_output(void) { (void)fflush(NULL); }
#endif
typedef long long i64;
typedef __int128 wide;
#define S 1000000000LL
#define CHECK(t) do { if(!(t)){printf("error %d\n", __LINE__); flush_output(); exit(1);} }while(0)
enum { P=430,B=1710,J=216,H=9 };
static i64 read_int(void){i64 x;CHECK(scanf("%lld",&x)==1);return x;}
static i64 hi(i64 x, i64 y){return x>y?x:y;}
static i64 lo(i64 x, i64 y){return x<y?x:y;}
static i64 ceiling(wide num, wide den){
    CHECK(den>0);
    wide z=num/den+(num>0 && num%den!=0);
    CHECK(z<1000000*S && z>-1000000*S);
    return (i64)z;
}
static i64 positive(wide x,wide y){CHECK(y>0);return x>0?(i64)(x/y):0;}
static i64 prime[P],logp[P];
typedef struct {i64 a,b,c,d,f[J+1];} frame;
static frame grid[B];
static int suggestion[B][P];
static i64 old_beta=-1;
static void propose(i64 beta){
    if(beta==old_beta) return;
    old_beta=beta;
    for(int i=0;i<B;i++){
        const i64 *f=grid[i].f;
        for(int p=0;p<P;p++){
            i64 z=24*logp[p];
            int left=1,right=(int)((z-1)/beta);
            CHECK(1<=right && right<=J);
            /* This search is only a proposal, checked again for feasibility. */
            while(left<right){
                int j=(left+right)/2;
                if((wide)f[j]*(z-beta*(j+1))>(wide)f[j+1]*(z-beta*j))left=j+1;
                else right=j;
            }
            suggestion[i][p]=left;
        }
    }
}
static i64 A,E;
static i64 V(i64 x){
    return ceiling((wide)x*A*A,(wide)S*S+2*(wide)x*(A-S));
}
static i64 U(i64 x){
    if(x==0 || 2*x<E)return V(x);
    return lo(V(x),ceiling((wide)S*(2*x+E)*(2*x+E),4*(wide)x*(S+E)));
}
static i64 edge(i64 x){
    return positive((wide)x*(S-V(x)),S);
}
static i64 cut(i64 l,i64 h){
    CHECK(0<=l && l<=h && h<=S);
    i64 a=positive((wide)l*(S-U(h)),S);
    i64 b=positive(4*lo(l*(S-l),h*(S-h))-E*E,4*(S+E));
    return hi(hi(a,b),lo(edge(l),edge(h)));
}
static i64 log_lower(i64 x){
    /* t <= 1/3, all operations rounded down. */
    CHECK(x>=S && x<=3000*S);
    i64 r=0;
    while(x>=2*S){ x/=2; r+=693147180LL; }
    i64 t=(x-S)*S/(x+S);
    i64 q=t*t/S,u=t;
    for(int j=1;u && j<35;j+=2){r+=2*u/j;u=u*q/S;}
    return r;
}
typedef struct {i64 slope,excess,h,base,ans;} price;
static price coeff[H];
static i64 best[P][H];
static int count;
static void evaluate(frame *f,int row,i64 a,i64 b,i64 L,i64 beta){
    i64 u1=U(f->b),u2=U(f->d);
    CHECK(u1>=u2 && u1<=56*S/100);
    i64 u=ceiling((wide)(S+L)*u1,S)-L;
    if(u<=0)return; /* all penalties are nonnegative */
    i64 t=cut(f->a,f->b),v=cut(f->c,f->d),w=cut(f->a+f->c,f->b+f->d);
    i64 delta=hi(hi(t,hi(v,w)),(t+v+w)/2);
    CHECK(delta>=0 && delta<=S);
    i64 y=S+hi(0,delta-a)*S/b;
    if(y>prime[P-1]*S)return;
    i64 g=positive((wide)y*log_lower(y)-(wide)S*(y-S),S);
    i64 q=positive((wide)(y-S)*(y-S),2*S);
    i64 discount=positive((wide)(S+L)*(u1-u2)*f->c,(wide)S*S);
    i64 excess[H];
    for(int k=0;k<count;k++)excess[k]=hi(0,delta-coeff[k].h)*coeff[k].excess;
    for(int p=0;p<P;p++){
        i64 z=prime[p],m=24*logp[p];
        if(z*S<y)continue;
        wide num=(wide)m*(S-u);
        i64 den=S*beta;
        int j=(int)(num/den);
        CHECK(1<=j && j<J);
        /* The cost of b=1 can be evaluated by one ceiling on the chord. */
        i64 r=(i64)(num-(wide)j*den);
        i64 cost=ceiling((wide)(den-r)*f->f[j]+(wide)r*f->f[j+1],S*S);
        i64 removed=discount*logp[p]/S;
        if(cost<=removed)continue;
        int k=suggestion[row][p];
        if(k>j)k=j;
        CHECK(k>=1 && (wide)u*m<=(wide)S*(m-beta*k) && m>beta*k);
        i64 base=ceiling((wide)beta*f->f[k],S);
        cost=lo(cost,ceiling((wide)base*u*m,(wide)S*(m-beta*k)))-removed;
        if(cost<=0)continue;
        i64 kl=(g*(z-1)+q)/(z*(z-1));
        CHECK(kl>=0 && kl<=20*S);
        for(int s=0;s<count;s++){
            i64 tax=kl*coeff[s].slope/1000+(z==2?0:excess[s]/z);
            best[p][s]=hi(best[p][s],cost-tax);
        }
    }
}
static void request(i64 beta){
    A=read_int();E=read_int();
    i64 a=read_int(),b=read_int(),L=read_int();
    count=(int)read_int();
    CHECK(1<=count && count<=H && S<=beta && beta<=2*S);
    CHECK(S<A && A<17*S/10 && 0<=E && E<=S/10 && 0<=a && a<S && 0<b && b<S && L>=0 && L<S/2);
    for(int i=0;i<count;i++){
        i64 x=read_int(),y=read_int(),h=read_int(),q=read_int();
        CHECK(x>=0 && x<=1000 && y>=0 && y<=5000 && h>=0 && h<=S && q>=0 && q<10000*S);
        coeff[i]=(price){x,y,h,q,0};
        for(int p=0;p<P;p++)best[p][i]=0;
    }
    propose(beta);
    for(int i=0;i<B;i++)evaluate(&grid[i],i,a,b,L,beta);
    for(int k=0;k<count;k++){
        i64 cost=coeff[k].base;
        for(int p=0;p<P;p++)cost+=best[p][k];
        printf("%lld ",cost);
    }
    printf("\n");flush_output();
}
int main(void){
    CHECK(read_int()==S && read_int()==B && read_int()==P);
    for(int p=0;p<P;p++){
        prime[p]=read_int();logp[p]=read_int();
        CHECK(2<=prime[p] && prime[p]<=3000 && logp[p]>S/2 && logp[p]<9*S);
    }
    for(int i=0;i<B;i++){
        frame *f=grid+i;
        f->a=read_int(); f->b=read_int(); f->c=read_int(); f->d=read_int();
        CHECK(0<=f->c && f->c<=f->a && f->a<f->b && f->c<f->d && f->d<=f->b && f->b<=S/2);
        for(int j=1;j<=J;j++){f->f[j]=read_int();CHECK(-12*S<f->f[j] && f->f[j]<12*S);}
    }
    for(;;){i64 x=read_int();if(!x)break;request(x);}
    return 0;
}
