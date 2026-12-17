# Independent check of the translated progression bound

**Finding.** Both statements in *A translated progression as a test of the pair theorem* hold with their stated strict inequalities. The family with no qualifying pairs gives a necessary upper bound on the constant. It leaves the endpoint and the existence of a positive universal constant undecided.

For an integer $`N\ge3`$, let $V$ consist of $`1\le n\le N`$ distinct positive integer speeds starting together. Write $`G_N(V)`$ for the normalized measure of times modulo one at which every $`\|vt\|\gt 1/N`$. Write $P$ for the ordered count of distinct $`x,y\in V`$ with $`\max(x,y)/\gcd(x,y)\lt N^{357/125}`$.

## Transfer from two independent phases

The comparison in this section also holds for real $`N\ge3`$. For $`W=\{A+iD:0\le i\lt m\}`$ with positive integers $A,D,m$ and $`m\le N`$, put $`a=A/\gcd(A,D)`$, $`d=D/\gcd(A,D)`$, $H=a+(m-1)d$. Common division preserves the measure by the invariance of uniform time under integer multiplication. It preserves every reduced pair height.

Let $`F_{m,N}`$ use independent uniform $`\theta,u`$ in the tests $`\|\theta+iu\|\gt 1/N`$. Given $`at=\theta`$ modulo one, the possible times are $`(\theta+j)/a`$ for $`0\le j\lt a`$, with equal weights. Since $d$ permutes residues modulo $a$, the corresponding rotations form a shifted grid. A proper closed arc of length $`\ell`$ contains between $`a\ell-1`$ and $`a\ell+1`$ grid points, including when both endpoints lie on the grid. A full circle contributes zero error. Merging the excluded arcs gives at most $`\sum_{i=1}^{m-1}i`$ components unless the entire circle is excluded. Reversing the conditioning gives at most $m$ components on a grid of size $d$. Taking the weighted average of the two bounds with weights $a,(m-1)d$ verifies (1), including $m=1$.

For (2), near each reduced fraction $b/q$ with $`q\lt N/2`$ the phase available at $u=b/q+s$ is at least $`(1-2q/N-Nq|s|)_+`$. This follows by grouping centres by index modulo $q$. Within each class their lifts span at most $`(m-1)|s|`$. Distinct reduced fractions have circular separation at least $1/(qq')$. The triangles have disjoint interiors since their radii sum to at most $`(q+q')/(Nqq')\lt 1/(qq')`$. The class $0/1$ contributes once across the circular cut. Each triangle has area $`(1-2q/N)^2/(Nq)`$. Among ordered pairs in $`\{1,\ldots,Q\}^2`$ the noncoprime fraction is at most $`\sum_{j\ge2}j^{-2}\le3/4`$. Thus $`\sum_{q\le Q}\varphi(q)/q\ge Q/8`$. Partial summation with the decreasing squared weight gives $`F_{m,N}\ge 1/48-1/(8N)`$.

If $`H\ge N^{357/125}`$ and $`N\ge1024`$, the error in (1) is at most $`3N^{-107/125}/2\lt 3/512`$. Therefore every nonempty $`V\subseteq W`$ satisfies

```math
G_N(V)\ge G_N(W)\gt \frac1{48}-\frac1{8192}-\frac3{512}\gt \frac1{100}.
```

Consequently $`G_N(V)\lt 1/100`$ forces $`H\lt N^{357/125}`$, so $P=n(n-1)$. This step keeps $N$ fixed under deletion and uses the length bound on the containing progression.

## Gap formula and limit

For $`V_N=N^5+\{0,\ldots,N-1\}`$ every pair gcd is at most $N-1$. Every height exceeds $`N^4`$, hence $P=0$. The first grid estimate gives $`|G_N(V_N)-F_{N,N}|\le N(N-1)/(2N^5)`$.

To check (3), set $`n=N`$. On an interval between successive reduced fractions $`a/q\lt b/r`$ of order $n-1$, the proposed forward gaps have lengths $`\alpha=qu-a`$, $`\beta=b-ru`$ and $`\alpha+\beta`$ with respective multiplicities $n-q,n-r,q+r-n$. The determinant identity gives $`r\alpha+q\beta=1`$. The three index ranges partition all indices and each proposed move reaches another point. In particular $q=r$ would force $q=r=1$, impossible for $`q+r\ge n\ge3`$. The true forward gaps are bounded individually by the proposed ones and also sum to one. This proves equality, including the case of zero third multiplicity. Each ordered coprime pair of denominators in the indicated range occurs once because $`ar\equiv-1\pmod q`$ determines the unique numerator $`0\le a\lt q`$, and $`q+r\ge n`$ rules out intervening fractions of order $n-1$. The rational interval endpoints have measure zero.

Both denominators at least $n/2$ give zero excess above $2/n$. Otherwise reflection gives the factor two for $`q\lt n/2\lt r`$. After integrating the two contributing gap lengths in the parameter $z=qr(u-a/q)$, the multiplicity factor simplifies to

```math
(n-r)+(q+r-n)\frac{r}{r-q}=\frac{q(2r-n)}{r-q}.
```

Together with the interval length $1/(qr)$ this gives precisely (3).

For the passage to the limit, the rescaled integrand is

```math
f(x,y)=\frac{(1-2x)^2(2y-1)}{xy(y-x)},
\qquad 0\lt x\lt 1/2,\quad 1-x\le y\lt 1.
```

The bound $4/x$ controls both corners. For $`x\lt \epsilon`$ each vertical section has length $x$ and the discrete row at $x=q/n$ has exactly $q$ possible terms before imposing coprimality. Both discarded contributions are at most $`4\epsilon`$. For $`x\ge\epsilon`$ the sum over multiples of $d$, normalized by $`n^2`$, is bounded by $`4/(\epsilon d^2)`$. This justifies summing the Möbius expansion after taking each fixed-$`d`$ Riemann limit, before removing the strip cutoff.

The identity $`(2y-1)/(y(y-x))=x^{-1}(1/y+(2x-1)/(y-x))`$ gives the logarithmic integral in the addendum. The bracket $`(1-2x)\log(1-2x)-2(1-x)\log(1-x)`$ has nonnegative Taylor coefficients. Multiplication by the nonnegative weight $`(1-2x)^2/x^2`$ preserves termwise monotonicity of the partial sums, justifying integration. The limit is

```math
C=\frac{\displaystyle\sum_{k\ge2}\frac{4(1-2^{1-k})}{(k-1)^2 k^2(k+1)}}
        {\displaystyle\sum_{d\ge1}d^{-2}}.
```

At truncation $J=200$ the omitted numerator lies between zero and $`(J-1)^{-4}`$ and the omitted denominator between $1/(J+1)$ and $`1/J`$. Exact rational evaluation confirms $`0.118647\lt C\lt 0.118650`$.

For every fixed $`c\gt C`$, eventually $`G_N(V_N)\lt c`$ while $`P=0\lt cN^2`$. Thus any common constant in $`G_N\lt c\Rightarrow P\ge cN^2`$ valid for all sufficiently large $N$ must satisfy $`c\le C`$. These examples have positive limiting avoidance and use $`n=N`$. The lonely runner threshold uses $N=n+1$ and allows equality.

## Arithmetic checks

From the directory containing the two programs, run

~~~text
python -B whole_table_stress.py
python -B rotation_addendum.py
~~~

The second program compares (3) with stored values. Running the first regenerates all 16 comparison values for $`3\le n=N\le18`$. A separate exact calculation for $`3\le n=N\le40`$ also agreed with (3). It cut the rotation interval only where centres coincide, sorted the centres at each midpoint and integrated each affine gap above $2/n$ by splitting at its zero excess. These finite tests check the arithmetic. The limiting statement uses the bounds above.
