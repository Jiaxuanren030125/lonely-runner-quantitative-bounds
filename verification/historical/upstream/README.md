# Exact checks for the upstream estimates and earlier bounds

Run any of the following commands from this directory with Python 3.11 or later. Each script uses only the standard library, takes no input and writes no files. A successful run exits with status zero and prints counts. All mathematical comparisons use integers or exact fractions. The scripts reject optimization flags that disable assertions.

```sh
python -I -B centres.py
python -I -B local_sieve.py
python -I -B historical_scalar.py
python -I -B four_rows.py
python -I -B resultant.py
python -I -B axis.py
```

The first two programs test finite steps in the pair, sieve and strip arguments. The other four document earlier calculations. Each has a separate scope. In particular these computations give no asymptotic threshold for the size of a speed table and no proof of the general Lonely Runner Conjecture.

## Rational centres and overlaps

[centres.py](centres.py) works on one time period. A hit is $`|vt-m|\le B/N`$ for an integer $m$. The $n$ tested speeds are distinct positive integers with $`n\le N`$, and common factors are retained. Endpoints have measure zero for the integrations. The standard strict avoidance set uses $B=1$ and requires $`\|vt\|\gt 1/N`$ in every row, where $`\|x\|`$ is distance to the nearest integer. For the conjecture itself, equality at $1/(n+1)$ qualifies.

* For all ordered $`1\le v,w\le20`$ with $`v\ne w`$, $`N\in\{5,9,17\}`$ and $`B,C\in\{1,2\}`$, a sweep of all arc endpoints computes the integral in each signed difference class $`j=(wm-v\ell)/\gcd(v,w)`$, where $`m,\ell`$ are the two integer labels. The script independently intersects intervals at displacement $`j/\mathrm{lcm}(v,w)`$ and multiplies by $`\gcd(v,w)`$. It compares the entire histogram, including zero. With zero removed it tests the bound $`4BC/(hN^2)`$ for $`h\mid j`$, $h=1,2,3,5,6$, and $`4BC/(deN^2)`$ for $`d\mid m,\ e\mid\ell`$ with all $`d\mid v,\ e\mid w`$. There are **4,560** pair tests and **49,104** divisor tests. These are local calculations on two rows at a time.
* At $N=7$, six speed sets are listed in `check_selection`. Every vector of phase radii in $`\{0,1/3,1\}/N`$ is tested, with zero read as empty. Of 738 width vectors, 93 have nonincreasing time radii. The program checks the retained count and two second-moment bounds against the sweep. For nonincreasing radii, the slowest owner covers the centre. For arbitrary radii, the longest arc can be on another row. The sweep finds **2,023** such changes across 11,520 centre and width combinations.
* A separate historical test checks the simultaneous map $`c\mapsto pc+b/p^a`$ on pairs of distinct reduced centres. Take $p=3,5$, $N=4p+1$, $`a,\Delta=0,1,2`$ independently and denominators $`d=p^a u,\ e=p^{a+\Delta}v`$ with $`1\le u,v\le12`$, $`p\nmid uv`$, $`d\ne e`$. Enumerate $`0\le x\lt d`$ and all integer $y$ with $(x,d)=(y,e)=1$ and $`0\lt N|xe-yd|\le d+e`$. For $`0\le b\lt p^a`$, retain the first denominator $d$ and require the second to be $e$ if $`\Delta=0`$ or $e/p$ otherwise. With the branch and denominators fixed, each output pair has at most $`p^a`$ preimages. Of **319,612** trials from 17,140 pairs, **239,236** pass these denominator conditions. The count includes 69 retained trials across zero and 15,264 repeated output pairs. The test does not estimate a large-multiplicity tail.

## Prime determinants and frames

[local_sieve.py](local_sieve.py) enumerates all bottom matrices $B$ and increments $x,y$ over $`\mathbb F_p`$ for $(p,m)=(2,2),(3,2),(5,2),(2,3)$. The four matrices are $B$, each of its two shifts and their combined shift. The first shift adds $x$ to row one, the second adds $y$ to row one or row two. The code checks the invertibility probability $`\prod_{j=1}^m(1-p^{-j})`$, the simultaneous singularity bound $`5/p^2`$ and the zero-parameter local factors for every subset of the four vertices, both inside and outside a prime cutoff. The run covers **860,420** configurations, 48 pair comparisons and 256 factor comparisons. A vanishing direction at $p=7$ gives a counterexample to the same numerical pair bound because $`55/343\gt 5/49`$.

For $p=2,3,5$, the frame test enumerates $`\mathrm{SL}_m(\mathbb F_p)`$ for $m=2,3$, with $s=1$ free row when $m=2$ and $s=0,1$ when $m=3$. It counts free rows by multiplicity. The probability for a prescribed kernel line with nonzero ordinary part is $`(p-1)/(p^s(p^m-1))`$. The checks cover 377,934 special linear matrices and **307** lines. For $(p,m)=(2,2),(2,3),(3,3)$ the program also tests all bottom blocks of determinant $p$ and all free rows with entries in $`\{-1,0,1\}`$, giving **61,188** integral left quotients by canonical lattice bases. The uniform frame law is an input to this computation. Its replacement in a limit and the analytic sieve estimates need separate proofs.

## Earlier scalar certificate

[historical_scalar.py](historical_scalar.py) includes a complete list of dyadic cells and their choices. It checks a variable-span inequality used before the three-choice simplification. All variables here are local to that inequality.

For each of the following two cases take the piecewise linear interpolant $d$ of the indicated nodes $(c,d)$, with $`0\le c\le0.98`$.

| Case | Nodes | Admissible losses $g(b)$ |
| --- | --- | --- |
| Planar | $(0,.38),(.62,.38),(.98,.02)$ | $`b^2/4`$ |
| Dispersed | $(0,.38),(.45,.38),(.75,.25),(.98,.02)$ | $`0,\ (b-1/2-b^2/4)/2,\ (b-1/3-2b^2/5)/4,\ (b-1/4-3b^2/5)/5`$ |

Put $`0\le b\le c`$, $a=c-b$, $M=2-c-d$, $`1-d\le y\le M`$ and $`0\le w\le c-\max_g g(b)`$. Write $`f=63/10^6`$, $`K=\lfloor(k+2)^2/4\rfloor`$ and $`H=\lfloor(\ell+1)^2/4\rfloor`$. The certificate supplies integers $`4\le k\le6013`$, $`0\le\ell\le k`$ for which

```math
\begin{aligned}
&k y^2-(k-\ell)(a y^2+bM^2)-M^3+6(M-y)(y-1)_+\\
&\quad+K\big((1-w)(1-y)-d^2/2\big)-H y w
 -f\big(k y^2+6(M-y)y\big)\gt 1/200.
\end{aligned}
```

The first unit coordinate interpolates $c,d$ on a segment. The other two give $b=cs$ and $y=1-d+(1-c)t$. A path in `CERTIFICATE` halves these coordinates cyclically. The verifier checks that no path is a prefix of another and that the cell volumes sum to one. Closed cells therefore cover the cube. Each leaf lowers $`(y-1)_+`$ to either zero or $y-1$, and checks both $w=0$ and $w=c-g(b)$ for the same admissible rule. Affinity in $w$ then covers its entire interval.

Each resulting polynomial has coordinate degrees at most $(3,2,2)$. Inverting the equally spaced evaluation map gives its 36 Bernstein coefficients on that cell. The Bernstein basis is nonnegative and sums to one, so the least coefficient bounds the polynomial throughout the cell. There are **129 leaves** in groups of $28,14,40,36,11$ and **9,288 coefficients**. The minimum is $`43810466811/8192000000000\gt 1/200`$.

The separate tail test checks endpoint signs for $d=.001,.02$ in $`1/2-11d-32d^2-f(6/d+14)\gt 1/10`$. The dyadic certificate stops at $c=.98$. Extending it by the tail argument and deriving the scalar hypotheses from actual intersections both require additional reasoning.

## Historical four-row exponents

[four_rows.py](four_rows.py) evaluates the balanced section $`0\le e_i\le k`$, $`\sum_{i=1}^4e_i=2k`$. Let $`a_j`$ be the size of layer $`\sum e_i=j`$. Write $`R=a_{2k}`$, $`T=\sum_{j\lt 2k}(R-a_j)`$ with $`j\ge0`$, and $`B=\sum\binom{r}{2}`$ over blocks of length $r$ in the balanced section with the last two exponents fixed. Direct counts and formulae agree for $`1\le k\le99`$ and $k=500$.

For $k=1,2,3$, take the coprime modulus pairs $(q,D)=(8,9),(9,25),(15,14),(18,35),(49,10)$. Three fixed examples per pair and degree give **45 nonzero integer determinants**. Each evaluation uses $`\prod_i A_i^{e_i}B_i^{k-e_i}`$ with unit entries, $`A_i/B_i\equiv u_i v\pmod q`$ and the ratio of the first two entries constant modulo $D$. The $`u_i`$ are fixed across observations and $v$ varies. The determinant is checked for divisibility by $`q^T D^B`$. Example integers are generated deterministically from the first eight bytes of SHA-256 of the ASCII text `q/D/k/index/counter`, using indices $0,1,2$ and a counter starting at zero. The sample need not come from a speed table.

Coprimality matters. For $q=D=2,3,5,8,9,15$ and $k=1$, the first six lexicographic tuples in $`\{1,1+q\}^4`$, with denominators one, give absolute determinant $`q^7`$. Here $T=7$ and $B=2$, so multiplying the two divisors would be invalid.

For the historical numerical checks put $`d=2-2\lambda-\ell-c`$, $`Q_0=3-\xi-\ell`$ and $`m=1-4\lambda-(\ell+c)/2`$. Take the simplex $`\lambda,\ell,c\ge0`$, $`2\lambda+\ell+2c\le\xi`$, $`0\le\xi\le x`$. The table gives minima of $`Q_0 T+\delta B-2kdR`$ at its vertices. Both $`\delta`$ and $`\mu`$ subtract $`4\lambda`$ from the tabulated constants. At $k=500$ they also subtract $`(\ell+c)/2`$. All three choices pass $`0\lt \delta\lt \mu\lt m`$ and $`(4R+1)\delta/J\lt \mu-\delta`$.

| Earlier exponent | $k$ | $x$ for the determinant | $`\delta_0`$ | $`\mu_0`$ | $`J/R`$ | Minimum |
| --- | --- | --- | --- | --- | --- | --- |
| 2.9452 | 80 | .055 | .88 | .94 | 100 | 24597 |
| 2.93832 | 80 | .062 | .92 | .96 | 100 | 200627.28 |
| 2.90718 | 500 | .093 | .986 | .997 | 500 | $302657607/4$ |

The curve comparisons use the smaller values $x=.0548,.06168,.09282$ respectively. With $`A=(\sqrt3/4)(3d-5Q_0/3)`$ and $`\beta=d-Q_0/2`$ they check $`m\gt \max(2A,A+\beta-\sigma,\beta)`$ for $`\sigma=0,A/57,.0475`$ respectively, using a rational enclosure of $`\sqrt3/4`$. These are affine comparisons, so the vertex checks cover each simplex. Substituting $.093$ into the third curve test fails at the origin in $`(\lambda,\ell,c)`$. The earlier parameter $.88$ also fails the second determinant comparison at $`\xi=.06168`$. The large degrees are used for counts and inequalities only. No large determinant or threshold theorem is computed here.

## The two common points

[resultant.py](resultant.py) uses $`U=A/B`$ with $A=aX+b$, $B=cX+d$ and $V=(Y+1)/(2Y-1)$. It enumerates all 1,624 choices with $`1\le |a|,|b|,|c|,|d|\le4`$, primitive rows and $`q=|ad-bc|\ge2`$. For $t=2,3$ it pulls back $`U^2+UV^2+2V`$ and $`U+V^2+tU^2V`$. Clearing denominators in each gives a Sylvester resultant in $Y$ equal to

```math
81AB(tA^3-2B^3)^2.
```

The code checks all eight nonzero permutation patterns, counts **196** drops from degree eight to six and recomputes the result after making both equations primitive. This removes nontrivial content in **600** cases. For $`(R_X,R_Y)=(1,1),(2,3),(5,2),(13,17)`$ take $`L=\max|c_{ij}|R_X^iR_Y^j`$ over both primitive forms, and $`\|P\|_R=\max_i |P_i|R^i`$ for their resultant. All **12,992** comparisons satisfy $`4qR_X\le\|P\|_{R_X}`$ and $`\|P\|_{R_X}R_Y^4\le8\cdot3^4 L^4`$ on the stated family. Rescaling both rows by $`10^6`$ illustrates the danger of using a nonprimitive presentation. The numerical lower constant is specific to this test. The general intersection-multiplicity argument across three projections is outside its scope.

## Historical one-axis calculation

[axis.py](axis.py) enumerates distinct $`x,y\in[1,28]`$, $D$ in `MODULI` and nonzero signed integers $`|p|,|q|\le10`$. Write $`px+qy=wD`$, $`M=D/\gcd(D,x,y)`$, $`X=Mx/D`$, $`Y=My/D`$, $`h=\gcd(X,Y)`$. Require $w$ integral, $`w\gt h`$ and $`\gcd(p,q,w)=1`$. With $m=w/h$ the program solves

```math
X/h\equiv-qR,\qquad Y/h\equiv pR\pmod m.
```

There are **187,304** generators. In 12,161 cases $`b=\gcd(q,m)`$ shares a factor with $m/b$. Dividing the first congruence by $b$ preserves actual row labels, including 3,436 repeated classes. Write $`d_z=D/\gcd(z,D)`$, $`f=d_x/\gcd(d_x,d_y)`$, $`g=d_y/\gcd(d_x,d_y)`$. With $`P,Q`$ the dyadic lower endpoints of $`|p|,|q|`$, retain $`P/f\le Q/g`$ and $`4Q\le m`$. Group by $`(D,d_x,d_y,h,w,P,Q,x,R)`$. Among **54,400 groups**, 2,076 allow multiple reconstructions. The check uses the bound $`1+4\gcd(q/g,x/\gcd(x,D))`$.

For each of the 14 moduli in `MOMENT_MODULI` and $H=1,2,4,7,11,16$, use all unit residues in increasing order, every third starting at the first, the first five or the singleton $`\{1\}`$. For each chosen set $S$, count collisions $E$ of $`ar\bmod m`$ with $`r\in S`$ and $`0\lt |a|\le H`$ coprime to $m$. The program recomputes $E$ by primitive directions and checks $`E^4\le M_8|S|^5`$, where $`M_8`$ counts collisions of products of four such signed integers. These **336** identities concern finite sets. They imply no conclusion at a limiting exponent on their own.
