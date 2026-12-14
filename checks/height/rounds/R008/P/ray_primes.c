/* Exact rolling prime certificates for the modulus-eight height window.
   clang -O3 -std=c11 ray_primes.c -o ray_primes
   No probable-prime tests, no upper bounds on uncomputed prime gaps. */
#if defined(_WIN32) && defined(__has_include)
# if !__has_include(<stdio.h>)
#  define LRC_HEADERLESS
# endif
#endif
#ifdef LRC_HEADERLESS
extern int printf(const char*, ...);
extern void abort(void);
#else
#include <stdio.h>
#include <stdlib.h>
#endif
typedef unsigned long long I;
#define req(x) do { if(!(x)){ printf("FAIL line %d\n", __LINE__); abort(); } }while(0)
enum { MAXDIV=1200000, MAXP=130000 };
static unsigned char comp[MAXDIV+1];
static int count;
static I pr[MAXP], p2[MAXP], inv[MAXP], cap[MAXP];
static void make(void) {
    req(sizeof(I)==8 && (~(I)0)==18446744073709551615ULL);
    for(I q=3;q<=MAXDIV;q+=2)if(!comp[q]){
        for(I j=q*q;j<=MAXDIV;j+=q+q)comp[j]=1;
        I u=1;
        for(int t=0;t<6;t++)u*=2-u*q;
        req(u*q==1 && count<MAXP);
        inv[count]=u;
        cap[count]=(~(I)0)/q;
        pr[count]=q;
        p2[count]=q*q;
        count++;
    }
}
static int prime(I z){
    req(z>=3 && z%2 && z<=(I)MAXDIV*MAXDIV);
    for(int j=0;j<count && p2[j]<=z;j++){
#ifdef PLAIN
        if(z%pr[j]==0)return 0;
#else
        if(z*inv[j]<=cap[j])return 0;
#endif
    }
    return 1;
}
static void roll(I lo,I hi,I a,I b){
    /* (2+1/a)N < p <= (2+1/b)N, for every lo <= N <= hi. */
    req(1<=lo && lo<=hi && hi<=600000000000ULL && b<a && a<=20000 && b>=1);
    for(I r=1;r<=7;r+=2){
        I steps=0, gap=0;
        for(I N=lo;N<=hi;){
            I high=2*N+N/b, low=2*N+N/a;
            I z=high-(high-r)%8;
            while(z>low && !prime(z))z-=8;
            if(z<=low){ printf("gap N=%llu mod=%llu\n",N,r);req(0); }
            req(z%8==r && low<z && z<=high);
            if(high-z>gap)gap=high-z;
            I last=(a*z-1)/(2*a+1);
            req(last>=N);
            N=last+1;
            steps++;
        }
        printf("%llu..%llu a=%llu b=%llu r=%llu blocks=%llu max_backward=%llu\n",lo,hi,a,b,r,steps,gap);
    }
}
int main(void){
    make();
    printf("odd trial primes %d\n",count);
    roll(20000000ULL,600000000000ULL,20000,8000);
    printf("PASS\n");
    return 0;
}
