# Audit of the five-row determinant argument

**Finding.** The five-row step is valid under the stated array hypotheses. It forces a bounded-degree homogeneous relation on a four-coordinate projection, with the required number of original column labels. The two bounds for the same primitive five-variable polynomial differ by at least $329/12750$ in the exponent. The argument below derives the section asymptotics independently by counting pairs of powers and applying inclusion-exclusion.

Two inputs remain separate. The first supplies a family of weighted triples and the exponent inequalities below. The second excludes four-variable relations in the specified ranges by a surface and curve argument. This audit checks how those inputs are used. It does not establish the underlying avoidance theorem for arbitrary speeds or the Lonely Runner Conjecture.

## 1. The precise array statement

All limits are along sequences with $`N\to\infty`$. The errors denoted by $o(1)$ are uniform within a table. Columns have distinct labels, even when their rational values coincide. Say that a relation **retains exponent $m$** if it holds on at least $`N^{m-o(1)}`$ original labels along a subsequence. Its coefficients may depend on the table. Its positive total degree has a fixed upper bound independent of $N$.

Use the following limiting parameters.

```math
\begin{gathered}
\lambda,\ell,c,E\ge 0,\qquad
2\lambda+\ell+2c\le 0.144,\qquad
1-\lambda\le w\le 1,\\
0\le b\le a\le 1-\lambda,\qquad
d=a+b=2-2\lambda-\ell-c,\\
Q=2.856-\ell+E\le 3,\qquad
\rho=w-a,\qquad m(r)=rw-(r-1),\\
\delta_r=1-r\lambda-(\ell+c)/2.
\end{gathered} \qquad\mathrm{(1)}
```

For $r=4$ or $5$, consider an array with $r$ fixed rows and at least $`N^{m(r)-o(1)}`$ columns, at most polynomially many. The entries $`t_{iz}=A_{iz}/B_{iz}`$ are reduced nonzero rational numbers with

```math
|A_{iz}|=N^{a+o(1)},\qquad |B_{iz}|=N^{b+o(1)} .
```

All numerators and denominators are units modulo a common integer $`q=N^{Q+o(1)}`$. The columns modulo $q$ are unit multiples of a single vector. For each ordered pair of distinct rows and each rational value, the ratio $`t_{iz}/t_{jz}`$ takes this value on at most $`N^{\rho+o(1)}`$ labels. In particular

```math
m(r)-\rho=(r-1)w+a-(r-1)\ge\delta_r,\qquad
\delta_5\ge 0.64. \qquad\mathrm{(2)}
```

The following are the two implications being checked.

* If no nonzero homogeneous relation on an initial four-row array retains exponent $m(4)$, then $`E+\lambda+\ell/3+c\lt 0.003`$.
* On a five-row array satisfying (1) and the stated hypotheses, some four-coordinate projection has a nonzero homogeneous relation retaining exponent $m(5)$. The five-row implication itself does not require $`\lambda\lt 0.003`$.

In the application, the first implication makes the second four-coordinate exclusion available. The rows in the second array are chosen anew. The exclusion must hold for every projection in the second array and for every fixed degree bound, on all subsequences. Complex coefficient relations are covered if rational coefficient relations are excluded, since evaluation at rational columns has the same rank over both fields.

## 2. Original labels and the extraction

Here are the details connecting a weighted family to the array hypotheses. The convention is $`n\le N`$ distinct positive integer relative speeds, starting together, with closed hits $`\|vt\|\le1/N`$. The strict avoidance measure $`G_N`$ uses $`\gt 1/N`$ in every row. The original conjecture takes $N=n+1$ and accepts equality. This step uses a single table of polynomial height after a common division. A reduction to such a table is an upstream requirement.

Each ordered triple $(x,y,z)$ has at most one assigned primitive integer relation $h$ with all coefficients nonzero. Its nonnegative weight $`\omega`$ is supported on simultaneous hits with distinct rational centres, where $h$ annihilates both the speed vector and the actual nearest-integer vector. For any two fixed slots and speeds the pointwise sum over completions is at most $`N^{o(1)}`$. Write $`W=N^2\int\omega`$. A family with $`\sum W\ge N^{2-o(1)}`$ will be called saturated. Work in a saturated dyadic weight class $`W=N^{-w+o(1)}`$ with the upstream exponent restrictions (1).

### Divisibility and common labels

Write $`g=\gcd(x,y,z)`$ and define cyclically

```math
d_x=\gcd(y,z)/g,\qquad X_x=x/(g d_y d_z),\qquad r_x=h_x/d_x.
```

The $`d_i`$ are pairwise coprime. Since $`d_x`$ is coprime to $x/g$, it divides $`h_x`$. The three $`X_i`$ are pairwise coprime by the definition of the pairwise gcds. The $`r_i`$ are primitive and $`\sum_i r_i X_i=0`$.

With $`m_x,m_y`$ the actual nearest integers, set

```math
j=\frac{y m_x-x m_y}{\gcd(x,y)}.
```

The cross product of the speed vector divided by $g$ with the nearest-integer vector is an integer multiple of $h$. Its third component gives $`r_z\mid j`$ and the distinct centres give $`j\ne0`$. For $`L=\max(x,y)/\gcd(x,y)`$ we have $`|j|\le2L/N`$. Each nonzero value of $j$ has measure at most $2/(NL)$ since there are at most $`\gcd(x,y)`$ solution classes on the circle. Thus for every positive integer $D$ and fixed pair,

```math
\sum_{z\,\text{with }D\mid r_z}W_{xyz}\le \frac{8N^{o(1)}}{D}. \qquad\mathrm{(3)}
```

This uses the pointwise sum before integration. The term $j=0$ would invalidate the count.

Each of $`g,d_x,d_y,d_z`$ can be fixed in succession on a saturated subfamily. Indeed each label divides two speeds. If the weight with a particular label $D$ is $`w_D`$, and the two counts of rows divisible by $D$ are $`n_1(D),n_2(D)`$, then $`w_D\le N^{o(1)}n_1(D)n_2(D)`$ by (3). The elementary divisor bound on polynomial-height integers gives $`\sum_D n_i(D)\le N^{1+o(1)}`$. Hence $`\sum_D\sqrt{w_D}\le N^{1+o(1)}`$ by Cauchy–Schwarz. A largest class is saturated. Also $`(r_y,r_z)\mid x`$ by primitivity and the speed relation. Use (3) with divisors of $x$ larger than $`N^\varepsilon`$ and then let $`\varepsilon`$ decrease slowly. We may assume all pairwise gcds of the $`r_i`$ are $`N^{o(1)}`$.

### The row and column factors

For each ordered pair of slots $(i,x)$ the upstream construction fixes $`D_{ix}\mid |r_i|`$ as a function of the two actual rows alone. Its maximality property bounds, for any fixed $`\varepsilon\gt 0`$, the total weight where $`|r_i|/D_{ix}`$ has gcd at least $`N^\varepsilon`$ with a test integer up to $`N^4`$. The bound is $`N^{2-\eta}`$ for some $`\eta\gt 0`$, **even when the worst test integer is chosen separately for each pair before summation**.

For clarity, this property follows by maximizing the sum of the six limiting exponents of the $`D_{ij}`$ over saturated subfamilies and subsequences. The supremum is attained by a diagonal choice of tables, since all six exponents are bounded. If the property failed, keep a subsequence on which the exceptional weight is saturated. For each pair choose its worst integer and then one divisor of that integer at least $`N^\varepsilon`$ carrying the most exceptional weight. There are only $`N^{o(1)}`$ divisors per integer. On the retained subfamily multiply the corresponding $`D_{ij}`$ by this divisor and pass to a dyadic class of its size. This increases the exponent sum by at least $`\varepsilon`$, a contradiction.

For the chosen anchor $x$, let $`d_0=(r_y,r_z)`$. We have

```math
d_0=(r_y,X_x)=(r_z,X_x).
```

Indeed $`d_0\mid X_x`$ since $`r_x`$ is coprime to $`d_0`$. Conversely a common divisor of $`r_y,X_x`$ divides $`r_zX_z`$ and is coprime to $`X_z`$. Define

```math
q=X_x/d_0,\qquad D'_{ix}=D_{ix}/(D_{ix},d_0),\qquad
A=-\frac{r_z}{d_0D'_{zx}},\qquad B=\frac{r_y}{d_0D'_{yx}} .
```

The identity $`d_0D'_{ix}=\mathrm{lcm}(d_0,D_{ix})`$ allows shared primes, including repeated prime powers. The integers $`A,B`$ are coprime and are units modulo $q$. Dividing the original relation by $`d_0`$ gives

```math
\frac AB\equiv \frac{X_yD'_{yx}}{X_zD'_{zx}}\pmod q . \qquad\mathrm{(4)}
```

After $`x,d_0`$ are fixed the two factors on the right depend on the row and column separately. The actual $`A,B`$ on the left may depend on the whole triple. The upstream choice of anchor and ordering gives exactly the sizes in (1) with $`a\ge b`$.

### From local choices to repeated directions

Consider the neighbourhood of a fixed $`(x,z,d_0)`$, of size $`m_z`$ in the remaining row $y$. For a previously specified integer of size at most $`N^4`$, the large-gcd test for $A$ follows from maximality for $(z,x)$. For $B$ use (3) over the divisors of that integer. Taking the worst test separately for each $`d_0`$ costs at most $`N^{o(1)}`$, since $`d_0\mid X_x`$. Discard neighbourhoods whose worst relative exceptional weight is too large. For each fixed positive test exponent and relative tolerance the discarded weight is negligible. Both thresholds may therefore decrease sufficiently slowly by a diagonal choice. In a dyadic weight class the corresponding relative counts also tend to zero. At the fifth choice there are at most eight previous integers to test against both new entries. This yields pairwise gcds at most $`N^{o(1)}`$ among the $2r$ integers in each selected column.

There are at least $`N^{2+w-o(1)}`$ edges and at most $`N^{2+o(1)}`$ neighbourhoods, so one may first discard neighbourhoods below the average size divided by $`\log N`$. The remaining $`m_z`$ are at least $`N^{w-o(1)}`$. The separate four-coordinate analysis forbids $`o(m_z^3)`$ triples and $`o(m_z^4)`$ quadruples locally, uniformly on the retained neighbourhoods. Each forbidden $`j`$-tuple eliminates at most $`O(m_z^{r-j})`$ ordered $`r`$-tuples, including all permutations. Apply these exclusions **before** fixing the rows. There remain $`\gg m_z^r`$ legitimate choices.

Fix $`x,d_0`$ carrying at least $`N^{1+w-o(1)}`$ edges. By convexity,

```math
\sum_z m_z^r\ge N^{1-r}\left(\sum_z m_z\right)^r
             \ge N^{1+rw-o(1)} .
```

There are at most $`N^r`$ ordered row choices, each paired at most once with a given label $z$. This gives the claimed $`N^{m(r)-o(1)}`$ labels. The constituent edges may have positive weight at different times.

For fixed $`t_i/t_j`$, its reduced numerator retains a divisor of $`|A_i|`$ of size $`N^{a-o(1)}`$ by the within-column gcd condition. Enumerate the $`N^{o(1)}`$ divisors of that fixed numerator and apply (3) to $`(x,y_i)`$ since $`A_i\mid r_z`$. Divide by the lower endpoint of the weight class. The result is at most $`N^{w-a+o(1)}`$ original labels. This is distinct from fixing $x,z$ inside a single column, where the denominator of a prescribed $`t_i`$ divides $`r_y`$ and the row count is at most $`N^{w-b+o(1)}`$.

## 3. Removing the auxiliary modulus without losing labels

The following argument is used twice, once for an entire section and once for a quotient. Let $`v_i\in\mathbb Q^h`$ be nonzero vectors indexed by at least $`N^{m-o(1)}`$ labels and at most polynomially many. Give each index a rational $`u_i`$ of polynomial height and a nonzero forbidden integer $`b_i`$ of polynomial size divisible by the reduced denominator of $`u_i`$. Assume each value of $`u_i`$ occurs at most $`B_0=N^{\rho+o(1)}`$ times. Take $`0\lt \delta\lt m-\rho`$, choose a fixed integer $`J_0`$ with

```math
\delta+(4h+1)\delta/J_0\lt m-\rho,\qquad P=N^{\delta/J_0}.
\qquad\mathrm{(5)}
```

For every product $D$ of $`J_0`$ distinct primes in $`[P,8P]`$, suppose every class $`u_i\bmod D`$ among labels with $`(b_i,D)=1`$ has rank less than $h$. Then a single rational hyperplane contains the vectors of at least $`N^{m-o(1)}`$ original labels.

**Proof.** The number $`T_0`$ of eligible primes after a fixed prefix of fewer than $`J_0`$ primes is $`\gg P/\log P`$. One elementary verification uses $`\vartheta(x)=\sum_{p\le x}\log p`$. The central binomial coefficient bounds $`\vartheta(2l)-\vartheta(l)`$ above by $`2l\log2`$, giving $`\vartheta(x)\le4x\log2`$ by summing at powers of two. Also

```math
2l\log2-\log(2l+1)\le\log\binom{2l}{l}
\le\vartheta(2l)+O(\sqrt l\log(2l)).
```

For the upper bound, each prime power contributes at most one copy of $`\log p`$ in the factorial valuation formula, and powers beyond the first occur only for $`p\le\sqrt{2l}`$. Taking $`l=\lfloor4P\rfloor`$ gives the required lower bound in the interval.

Work backwards through prefixes. Suppose every child class is covered by at most $`L_0`$ proper hyperplanes except for at most $`E_0`$ labels, with $`1\le L_0\le(\log N)^{O(1)}`$. At a parent, use any subset of size

```math
s_0\ge 128P E_0+B_0P^{4h+2}.
```

Assign to each pair $(i,p)$ one covering hyperplane $`H_{i,p}`$ containing $`v_i`$. Assign the entire space if $`p\mid b_i`$ or the index is missed by the cover. For independent uniform $i,p$ the entire space is assigned with probability at most $`8PE_0/s_0+O(1/T_0)\lt 1/8`$. Each forbidden integer has only boundedly many prime factors in the chosen interval.

For the same $i$ inspect $4h$ primes independently with replacement. The intersection of the assigned spaces can decrease in dimension at most $h$ times. At some prefix of length less than $4h$ the probability of a further decrease is at most $1/4$. Fix the primes of this prefix by averaging so that the probability that the next assigned space is proper and contains the prefix intersection is at least $5/8$. Repeated inspection concerns a single parent. The products defining children use distinct primes.

Group the labels by the sequence of assigned prefix spaces. There are at most $`(1+8PL_0)^{4h}`$ blocks. Blocks of fewer than $`B_0P`$ labels collectively have size $`o(s_0)`$. Thus blocks $A$ of total size $`\gg s_0`$ have size at least $`B_0P`$ and have the desired event on at least $`|A|T_0/4`$ pairs. Each such block has one common intersection containing every vector in the block.

Inside a good block count successful pairs by the triple consisting of prime, residue and assigned hyperplane. If these counts are $`n_\tau`$, then

```math
\sum_\tau n_\tau^2\le B_0|A|T_0+O(|A|^2)\ll |A|^2 .
```

Indeed equal rational values account for the first term. For unequal values the nonzero cross difference has polynomial size, so only boundedly many eligible primes divide it. Cauchy–Schwarz gives $`\gg T_0^2`$ triples for this block. Every such hyperplane contains the entire block. Sum block sizes over the triples and divide by their total number, at most $`8PT_0L_0`$. Some proper hyperplane contains $`\gg s_0/(L_0\log N)`$ labels.

Greedily remove all labels on each selected hyperplane. This gives a parent cover of size $`O(L_0(\log N)^2)`$ with at most $`\lceil128PE_0+B_0 P^{4h+2}\rceil`$ exceptions. Beginning with one hyperplane and no exceptions at each leaf, the $`J_0`$ steps give a polylogarithmic cover and $`O_{J_0}(B_0P^{J_0+4h+1})`$ exceptions. Condition (5) makes the exceptions negligible. The largest hyperplane proves the assertion.

No step lifts one representative of a ratio to all labels with that ratio. Also the condition $`(b_i,D)=1`$ is applied **separately to each column**. A product of the forbidden integers over all columns would lose the polynomial bound.

## 4. Exact indices of the complete monomial section

Let $`C=(C_1,\ldots,C_r)`$ be a vector of nonnegative integer capacities, $S$ a total degree, and $`C_\Sigma=\sum_i C_i`$. Write

```math
\mathcal E(C,S)=\{e\in\mathbb Z_{\ge0}^r\mid e_i\le C_i,\ \sum_i e_i=S\},
\qquad R_j=|\mathcal E(C,j)|,\quad R=R_S.
```

Put $`v=\min(S,C_\Sigma-S)`$ and assume $`v\ge0`$. The section consists of **all** monomials $`X^e`$ for $`e\in\mathcal E(C,S)`$. Write $`\Lambda`$ for their standard coefficient lattice over $`\mathbb Z_p`$.

### Original modulus

For $`p^s\parallel q`$ and a vector of units $U$, enlarge $`\Lambda`$ to the coefficient vectors for which the substitution $`X=U+qZ`$ gives integral coefficients. Its index over $`\Lambda`$ is $`p^{sT}`$, where

```math
T=\sum_{j=0}^v j(R_j-R_{j-1})=vR-\sum_{j\lt v}R_j,\qquad R_{-1}=0. \qquad\mathrm{(6)}
```

Here is an integral basis proof, including small characteristics. The functions $`B_f(e)=\prod_i\binom{e_i}{f_i}`$ with $`|f|\le j`$ span a primitive sublattice of rank $`R_j`$ for $`0\le j\le v`$. To see this, reflect $`e_i`$ to $`C_i-e_i`$ to reduce to $`S\le C_\Sigma/2`$. Integer affine substitution preserves the integer binomial span of each bounded degree by the Newton finite difference formula.

Merge the first two coordinates. For $`n_0=e_1+e_2`$ fixed, the allowable $`e_1`$ form a consecutive interval of length $`1+\min(n_0,C_1,C_2,C_1+C_2-n_0)`$. The functions $`\binom{e_1}{j}`$ up to one less than this length form a unimodular basis on the interval by consecutive differences. For each $`0\le j\le\min(C_1,C_2,S)`$ take by induction a basis on the section with capacities $`(C_1+C_2-2j,C_3,\ldots,C_r)`$ and total $S-j$. For each polynomial representative $`P_0`$ of this basis use

```math
\binom{e_1}{j}P_0(n_0-j,e_3,\ldots,e_r).
```

Assign it the degree of the representative plus $j$. In the local interval bases the resulting matrix is block triangular. On fibres admitting index $j$ its $`j`$-component is exactly the inductive evaluation, and shorter fibres have only lower components. The diagonal blocks are unimodular. The single-coordinate base case is the constant function. The number of basis vectors of assigned degree at most $`d_0\le S`$ is $`R_{d_0}`$, by the identity

```math
(1+\cdots+X^{C_1})(1+\cdots+X^{C_2})
=\sum_{j=0}^{\min(C_1,C_2)}X^j(1+\cdots+X^{C_1+C_2-2j}).
```

Over the rationals, $`(S-|f|)B_f=\sum_i(f_i+1)B_{f+\mathbf e_i}`$ gives the matching rank upper bound by raising degrees to $`d_0`$. Terms exceeding the capacities vanish. The selected vectors are part of an integral basis, hence span the entire integer lattice in that rational subspace.

In the Taylor coefficient matrix, removal of row and column units leaves rows $`q^{|f|}B_f`$. In the basis just proved their lattice is diagonal with one weight $`q^j`$ for each vector of assigned degree $j$. Both inclusions follow from the nested integral spans. Dualizing gives (6). This computes an exact index, which is essential when two sections are subtracted.

### Auxiliary modulus

At a prime $`p^s\parallel D`$ with $D$ coprime to $q$, restrict to a common unit class $`u_0`$ of $`t_1/t_2`$ and take

```math
X_1=(u_0+p^sY)X_2.
```

For fixed $`e_3,\ldots,e_r`$, the powers of $`X_1`$ run through an interval of length $l$. Distinct blocks have different monomials in the remaining variables. Removing the initial common power of $`u_0+p^sY`$ preserves the minimum coefficient valuation by multiplicativity of polynomial content. An integral triangular change of basis then gives powers $`(p^sY)^j`$ for $`0\le j\lt l`$. The index of the enlarged coefficient lattice is therefore $`p^{sB}`$ with

```math
B=\sum_{\text{blocks}}\binom l2
 =\sum_{j=1}^{\min(C_1,C_2)}
 R(C_1-j,C_2-j,C_3,\ldots,C_r,S-j). \qquad\mathrm{(7)}
```

Here $R(C,S)$ denotes section size, with size zero outside the range. For the second expression, count two exponents in a block with first coordinates separated by $j$. In the smaller one, reduce the second coordinate by $j$. This is a bijection to the indicated smaller section.

### Evaluation at the actual columns

For a central section $`2S=C_\Sigma`$, clear each column by $`\prod_i B_{iz}^{C_i}`$. Each entry $`\prod_i A_{iz}^{e_i}B_{iz}^{C_i-e_i}`$ has absolute value at most $`N^{Sd+o(1)}`$ for fixed capacities. At $`p\mid q`$, homogeneity permits multiplying the column point by a local unit to put it in $`U+q\mathbb Z_p^r`$. At $`p\mid D`$ the substituted $Y$ is integral. Thus the enlarged lattices evaluate integrally at their respective primes whenever the per-column forbidden integer $`q\prod_i|A_{iz}B_{iz}|`$ is coprime to $D$. For each choice of $R$ columns in a class the integer determinant $`\mathcal D`$ satisfies

```math
q^T D^B\mid\mathcal D,\qquad |\mathcal D|\le N^{SdR+o(1)}. \qquad\mathrm{(8)}
```

The index gives the divisibility by comparing the images of the two lattices in $`\mathbb Z_p^R`$ when the determinant is nonzero. The two prime supports are disjoint.

## 5. The two determinant comparisons

### Why four rows come first

Suppose the first four-row exclusion holds. In (8) use capacities $(K,K,L,L)$, $`S=K+L`$, with $`u=L/K`$ fixed rational in $`(0,1]`$. For every fixed $`0\lt \delta\lt \delta_4`$ we necessarily have

```math
QT+\delta B\le SdR .
```

Otherwise every allowed residue class in (5) has rank less than $R$, and the hyperplane argument produces the forbidden relation on the original labels. Here $`h=R`$ and $`u_i`$ in that argument is the ratio of the first two entries of a column.

For a fixed sum $`e_3+e_4=L+j`$ there are $`L+1-|j|`$ blocks of length $`K+1-|j|`$. Summing their lengths and binomial coefficients, and using $`T=(S+1/2)R-(K+1)^2(L+1)^2/2`$ from symmetry, gives

```math
\begin{aligned}
R/(K^3u^2)&\longrightarrow A_0=1-u/3,\\
T/(K^4u^2)&\longrightarrow B_1=(1+u)A_0-1/2,\\
B/(K^4u^2)&\longrightarrow C_0=(1-2u/3+u^2/6)/2 .
\end{aligned}
```

For example the first and third limits are the integrals of $`2(u-v)(1-v)/u^2`$ and $`(u-v)(1-v)^2/u^2`$ over $`0\le v\le u`$. Take $`\delta\uparrow\delta_4`$ and then these capacity limits. Substitution of (1) yields

```math
E+\frac{2(1+u)A_0-4C_0}{B_1}\lambda
 +\frac{1-C_0}{2B_1}\ell
 +\frac{(1+u)A_0-C_0/2}{B_1}c
\le 0.144-\frac{u(4-3u)}{6+8u-4u^2}.
\qquad\mathrm{(9)}
```

The rational choice $u=59/100$ gives coefficients $36757/23319$, $80119/186552$, $266671/186552$, respectively. They exceed $1,1/3,1$, and $`0.144-13157/93276\lt 0.003`$. This proves the first implication. The sharper continuous choice $`u=(\sqrt{129}-9)/4`$ follows by rational approximation and replaces $13157/93276$ by $`(17-\sqrt{129})/40`$.

No growing-degree exclusion has been used. For each fixed capacity the limit in $N$ is taken first. In particular a strictly positive limiting determinant margin could be realized with one fixed capacity and one fixed number of auxiliary primes.

### Where the lower column count enters

To locate the boundary of the separate four-coordinate argument, write $`\beta=d-(2.856-\ell)/2`$ and $`\sigma=(0.57-\ell/5)/8`$. If a surviving quadric of height exponent $`\gamma_0`$ and gradient divisor exponent $g$ has

```math
A_*=\max(0,3d/2-Q+(g-\gamma_0)/4),\qquad
m(r)-\rho\le\max(2A_*,A_*+\beta-\sigma,\beta),
```

then $`\delta_r-\beta=0.428-(r-2)\lambda+c/2\ge0.212`$. Solving the two remaining inequalities gives

```math
\begin{aligned}
g-\gamma_0\ge 4E+\min\big\{&
1.424+(12-2r)\lambda+\ell+5c,\\
&1.421+(20-4r)\lambda+1.9\ell+8c\big\}.
\end{aligned}
```

The coefficients of $`\lambda`$ are $(4,4)$ on the first pass and $(2,0)$ on the second. This is the location where the loss of $1-w$ in the column exponent must be charged. The first exclusion uses the entire parameter domain. The restriction from (9) is available only for the second exclusion. The geometric estimates giving the displayed hypothesis and the local deletion of such quadrics are separate inputs.

### The complete five-row section

Take $`(C_1,\ldots,C_5)=(16,16,8,8,8)`$ and $S=28$. Equations (6) and (7) give

```math
\begin{aligned}
R&=[X^{28}](1+\cdots+X^{16})^2(1+\cdots+X^8)^3=9753,\\
T&=(28+1/2)R-17^2 9^3/2=172620,\\
B&=\sum_{i,j,l=0}^8\binom{17-|i+j+l-12|}{2}=62874 .
\end{aligned}
```

Use $`\delta=\delta_5-0.01\gt 0`$. Even with $Q$ replaced by the weaker $`2.813-\ell`$,

```math
QT+\delta B-28dR
\ \ge\ \frac{41433}{25}+231798\lambda+69027\ell+241647c\gt 0.
```

Consequently (8) forces rank loss in each permitted residue class. With $`h=R`$ and $`J_0=1000R`$, the extra exponent $`(4R+1)\delta/J_0`$ is below $0.005$, so (2) and (5) allow removal of the auxiliary modulus. There is a nonzero homogeneous polynomial of degree 28 vanishing on at least $`N^{m(5)-o(1)}`$ original columns.

## 6. The same factor and the same minors

Assume now that no four-coordinate relation retains exponent $m(5)$. Choose an absolutely irreducible factor $F$ of the degree-28 relation vanishing on the most columns and retain these columns. This costs only a bounded factor. Every variable occurs. If a second bounded-degree homogeneous relation $`P_0`$ on a subset retaining the exponent were not divisible by $F$, eliminate any variable in $F$. If $`P_0`$ omits it, use $`P_0`$ directly. Otherwise primitivity in this variable and irreducibility over the fraction field give a nonzero resultant. For total degrees $`f,g_0`$ and degrees $i,j$ in that variable, the Sylvester determinant is homogeneous of degree $`jf+ig_0-ij`$. It vanishes at every projected common point, even where leading coefficients specialize to zero. A nonzero constant is impossible. This contradicts the projection hypothesis.

In particular the kernel at total degree $`f=\deg F`$, using all degree-$`f`$ monomials, has dimension one. The rational evaluations have polynomial height after clearing denominators. Maximal nonzero minors give a primitive integral $F$ with coefficient height $`H=N^{\gamma+o(1)}`$ for bounded $`\gamma`$ after passage to a subsequence. Fix the partial degrees $`m_i\ge1`$ and $`M=\sum_i m_i`$ on this subsequence. We have $`1\le f\le M-1`$, since equality $`f=M`$ would leave just one monomial, which cannot vanish at a point with all entries nonzero.

For each $`p\mid q`$ let $`j_p`$ be the smallest coefficient valuation of $F(U+qZ)$, with $U$ any retained column. For any other retained column $`t=uU+qW_0`$ with local unit $u$,

```math
F(t+qZ)=u^f F\big(U+q(W_0+Z)/u\big).
```

The change is invertible over $`\mathbb Z_p`$, so $`j_p`$ is unchanged. Primitivity and the terms of total degree $f$ imply $`j_p\le f v_p(q)`$. Pass to a further subsequence with $`\sum_{p\mid q} j_p\log_N p\to J`$.

### Archimedean bound

Put $`\mathbf c=(1,1,1/2,1/2,1/2)`$ and $s=7/4$. For a sufficiently large fixed multiple $k$ of four let $`\mathcal L`$ be the full section of capacities $`k\mathbf c`$ and total $ks$. Use a prime to denote the section with capacities $`k c_i-m_i`$ and total $ks-f$. The multiples of $F$ in $`\mathcal L`$ are exactly $`F\mathcal L'`$ by additivity of the total and individual degrees. Set $h=R-R'$. If some $h$ chosen columns have full rank on the quotient, take the integer $`R\times h`$ evaluation matrix obtained after clearing denominators, and let $`\Delta`$ be the positive gcd of all its $`h`$-row minors.

The $`R\times R'`$ multiplication matrix for $`F\mathcal L'`$ has full column rank modulo every prime. The reduction of $F$ is nonzero and each polynomial ring over a field is an integral domain. Hence its column lattice is primitive. It is the integral kernel of the transposed evaluation matrix by the rank hypothesis. The complementary maximal minors of these two matrices agree up to signs and a common factor $`\Delta`$. Indeed one may extend the primitive kernel basis to an integral unimodular basis. In these coordinates the transpose annihilates the first $R'$ basis vectors and the remaining square block has determinant of magnitude $`\Delta`$. The complementary minor formula for the inverse basis matrix gives the claim.

The largest multiplication minor has size at least $`c_k H^{R'}`$ with $`c_k\gt 0`$. Divide the coefficients of $F$ by $H$ and use compactness of the unit sphere in coefficient sup norm. Multiplication is injective at every point of that sphere, including limits with smaller support. Comparing with the upper bound on each evaluation minor yields

```math
\log_N\Delta\le ksdh-\gamma R'+o_N(1). \qquad\mathrm{(10)}
```

This use of compactness is for fixed $k$.

### The original modulus on the quotient

At $`p^e\parallel q`$, let $`\widehat\Lambda,\widehat\Lambda'`$ be the two enlarged coefficient lattices in §4. The intersections with the space of multiples are

```math
\Lambda\cap F\mathcal L'(\mathbb Q_p)=F\Lambda',
\qquad
\widehat\Lambda\cap F\mathcal L'(\mathbb Q_p)
     =p^{-j_p}F\widehat\Lambda'.
```

The first identity uses primitivity. The second uses additivity of the minimum coefficient valuation under multiplication, obtained by scaling each polynomial to have a unit coefficient and reducing modulo $p$. The index on the quotient therefore has base-$`p`$ logarithm $`e(T-T')-j_p R'`$. Every element of the larger image evaluates integrally, and $F$ vanishes on the selected columns. The standard image in $`\mathbb Z_p^h`$ has index $`p^{v_p(\Delta)}`$ by the maximal minors. It follows that

```math
\sum_{p\mid q}v_p(\Delta)\log_Np
\ge Q(T-T')-JR'+o_N(1). \qquad\mathrm{(11)}
```

Using lower estimates for both pre-quotient indices and subtracting them would not justify (11).

### The auxiliary modulus on the quotient

Expand $`F(XT_2,T_2,T_3,T_4,T_5)`$ as a polynomial in the last four variables with coefficients in $`\mathbb Z[X]`$. Those coefficients have no common complex root. Such a root $u$ would give the factor $`T_1-uT_2`$, contrary to irreducibility and use of all variables. Hence a polynomial combination of the coefficients equals a nonzero integer $`C_F`$ of size $`N^{O(1)}`$. For example successive univariate gcd computations bound the required degrees in terms of $f$ alone. Solve the resulting bounded rational linear system for a combination equal to 1 and clear denominators using a nonzero minor.

Include $`C_F`$ in the per-column forbidden integer. Then at $`p^e\parallel D`$, the substitution of §4 leaves at least one unit coefficient of $F$, by reduction at $`X=u_0`$. The same intersection calculation now has zero content correction. It gives

```math
\sum_{p\mid D}v_p(\Delta)\log_Np
\ge (B-B')\log_N D . \qquad\mathrm{(12)}
```

In particular $`B-B'\ge0`$ as a quotient index exponent. Equations (11) and (12) address the **same** $`\Delta`$ on disjoint prime supports.

### The rank alternative

For every sufficiently large fixed $k$ and every $`0\lt \delta\lt \delta_5`$ we must have

```math
Q(T-T')-J R'+\delta(B-B')\le ksdh-\gamma R'. \qquad\mathrm{(13)}
```

Indeed strict failure would rule out every full-rank choice in every permitted class with $`D\ge N^\delta`$ by (10)–(12). Choose $h$ monomial representatives forming a basis of $`\mathcal L/F\mathcal L'`$ over the rationals. Their evaluations are nonzero vectors and have exactly the quotient evaluation rank. They give a single coordinate system for all classes. Use §3 with dimension $h$, forbidden integer $`q C_F\prod_i|A_{iz}B_{iz}|`$ at label $z$, and sufficiently many fixed auxiliary primes. The resulting hyperplane gives a homogeneous polynomial not divisible by $F$ on a subset retaining exponent $m(5)$. This contradicts the resultant argument. Thus (13) does not presume that a full-rank class has been found. Rank failure is itself covered by the alternative.

## 7. Off-centre sections by inclusion-exclusion

This calculation keeps every monomial in both sections. It also handles $`2f\ne M`$. For a subset $I$ of the five coordinates use subscripts $I$ to denote sums. For real $`0\le u\le1`$ define

```math
\begin{aligned}
\mathbf c(u)&=(1-u,1-u,1/2,1/2,1/2),\\
a_I(u)&=s-u-c_I(u),\\
V(u)&=\sum_I(-1)^{|I|}\frac{(a_I(u))_+^4}{24},\\
r(u)&=\sum_I(-1)^{|I|}(f-m_I)\frac{(a_I(u))_+^3}{6},
\qquad x_+=\max(x,0).
\end{aligned}
```

For an integer vector $C$ the exact section size is

```math
R(C,S)=\sum_I(-1)^{|I|}\binom{S-C_I-|I|+4}{4},
```

where the binomial coefficient is zero when its top is below 4. Set $u=j/k$, $`C=k\mathbf c(u)`$, $S=ks-j$. As long as both sections are defined, subtraction of the corresponding shifted formula gives

```math
R(C,S)-R(C-m,S-f)=k^3r(u)+O(k^2).
```

The error is uniform in $j$. Away from the truncation point this is subtraction of two quartic polynomials with bounded shifts. If the two tops straddle the truncation point, both are bounded. The coefficient of $f$ in $r(u)$ vanishes. Indeed $V(u)$ is the density at the centre of the sum of coordinates in the box with widths $`\mathbf c(u)`$, using ordinary unnormalized volume. Replacing $s-u$ by the variable total gives this density by inclusion-exclusion for the volume below the sum, followed by differentiation. Its derivative at the centre vanishes by reflection symmetry and continuous differentiability. The endpoint $u=1$ follows by continuity.

Write $V=V(0)$ and $`r_0=r(0)`$. We have $`R'/k^4\to V`$ and $`h/k^3\to r_0`$. By (7) the difference $B-B'$ sums the rank differences just computed. In at most $`\max(m_1,m_2)`$ unpaired terms near $j=k$ the first two capacities are bounded, leaving at most $`O(k^2)`$ choices for the other three entries with fixed sum. Consequently

```math
\frac{B-B'}{k^4}\longrightarrow b_*=\int_0^1 r(u)\,du .
```

For the Taylor index, (6) and symmetry of the levels give, in either section,

```math
T=\left(C_\Sigma/2+1/2\right)R-\frac12\prod_i(C_i+1)+O(k^3).
```

The levels between $v$ and $`C_\Sigma-v`$ are within bounded distance of the centre, and each differs from $R$ by $`O(k^3)`$ by the same binomial formula. Subtracting gives

```math
\frac{T-T'}{k^4}\longrightarrow
t_* = s r_0+\frac M2 V-\frac12\sum_i m_i\prod_{j\ne i} c_j .
```

First take $N$ to infinity at fixed $k$ and $`\delta`$, as in (13). Then take $`\delta\uparrow\delta_5`$ and $`k\to\infty`$ along multiples of four. The result is

```math
J-\gamma\ge\frac{Q t_*+\delta_5 b_*-sd r_0}{V}. \qquad\mathrm{(14)}
```

All five cyclic permutations give (14) for the same $F$ and the same label set. The auxiliary ratio may change because the multiplicity hypothesis holds for every pair. The left side is unchanged, and the right side is linear in the $`m_i`$. Averaging therefore replaces each $`m_i`$ by $M/5$. No intersection of different residue classes is required.

For reproducibility, with all $`m_i=1`$ there are only twelve terms after grouping subsets by $i$ of the first two indices and $j$ of the last three. The sign and multiplicity are $`(-1)^{i+j}\binom2i\binom3j`$ and the positive part is taken at $(1-i)(1-u)+3/4-j/2$. The integral of $`(z+\omega u)_+^3/6`$ from 0 to 1 is $`((z+\omega)_+^4-z_+^4)/(24\omega)`$ for $`\omega\ne0`$, and $`z_+^3/6`$ for $`\omega=0`$. Substitution gives

```math
V=\frac{51}{512},\qquad r_0=\frac{43}{64},\qquad
t_*=\frac{947}{1024},\qquad b_*=\frac{159}{512}.
```

Thus the averaged inequality reads

```math
\begin{aligned}
J-\gamma
&\ge \frac{M}{510}\left(947Q+318\delta_5-1204d\right)\\
&=\frac M5\left(\frac{76829}{12750}
 +\frac{409}{51}\lambda+\frac{49}{51}\ell
 +\frac{1045}{102}c+\frac{947}{102}E\right).
\end{aligned} \qquad\mathrm{(15)}
```

## 8. A derivative at an actual rational root

Fix a variable $`T_i`$. Some retained column $t$ has $`\partial_i F(t)\ne0`$, since otherwise this nonzero polynomial of lower degree supplies a second relation. A nonzero constant derivative already suffices. Use the actual reduced coordinates $`t_j=A_j/B_j`$ of this one column and form

```math
P(X,Y)=Y^{m_i}\prod_{j\ne i} B_j^{m_j}
 F(t_1,\ldots,t_{i-1},X/Y,t_{i+1},\ldots,t_5).
```

This is an integral binary form. The equality $`P(A_i,B_i)=0`$ gives the factor $`B_i X-A_iY`$ over the rationals. Since this factor is primitive, the quotient $K$ has integer coefficients. Differentiate with respect to $X$ and evaluate at the root to obtain

```math
0\ne K(A_i,B_i)=\frac{P_X(A_i,B_i)}{B_i}
 = B_i^{m_i-2}\prod_{j\ne i}B_j^{m_j}\,\partial_i F(t).
\qquad\mathrm{(16)}
```

This proves integrality also for $`m_i=1`$. The local Taylor coefficient of $`Z_i`$ is $`q\partial_i F(t)`$, and its valuation is at least $`j_p`$ for each $`p\mid q`$. All the $`B_j`$ are units there. It follows that

```math
\prod_{p\mid q}p^{\max(0,j_p-v_p(q))}\mid K(A_i,B_i),\qquad
J-Q\le\liminf\log_N |K(A_i,B_i)|.
```

For a monomial of exponent $`\nu`$ with $`\nu_i\gt 0`$, its contribution in (16) has numerator exponents summing to $f-1$ and denominator factors with exponents summing to $M-f-1$. The power of $`B_i`$ is $`m_i-\nu_i-1`$ and may equal $-1$. The actual two-sided size hypothesis in §1 is what permits its use in this estimate. For instance $`F=T_1-pT_2`$ at $(1,1/p)$ gives $K=p$ in the first slot. Substituting an upper bound $p$ for its actual denominator $1$ in the negative power would incorrectly give $1$ in that term.

The bounded number of terms and the coefficient height give

```math
J-\gamma\le Q+(f-1)a+(M-f-1)b
            \le Q+M-2\le M+1. \qquad\mathrm{(17)}
```

The lower and upper bounds refer to the same polynomial after selection of its primitive integral representative. By (15) and $`M\ge5`$ their discrepancy is at least

```math
\frac M5\,\frac{76829}{12750}-(M+1)
 =\frac{M-5}{5}+\frac{M}{5}\,\frac{329}{12750}
 \ge\frac{329}{12750}\gt 0 .
```

This contradiction proves the second implication. A mere modular solution would not give the integral quotient (16). Neither an assumption about simultaneous hits of five triples nor a bound on the degree of an unknown surface in terms of a growing $N$ enters the proof.

## 9. A finite check of the local exponents

As a check involving prime powers, use $q=12$, $D=49$ and

```math
F=2(T_1-T_2)(T_3-T_4)+5(T_3-T_5)(T_2-T_4).
```

At $U=(1,1,1,1,1)$ one has $`F(U+qZ)=q^2 F(Z)`$. The rational point $(589,1,1,-11,1181/5)$ is an exact root in this class, with $`t_1/t_2\equiv 1\bmod D`$. Its fifth derivative equals $-60$ and the integer (16) equals $-12$. The original modulus bound for this quotient is attained. At the auxiliary prime $7$, setting $`T_1=T_2`$ leaves a polynomial with a unit coefficient. At $5$ the same specialization has positive content, illustrating the need to exclude primes using $`C_F`$.

For capacities $(2,2,2,1,1)$ and total degree 4 the original and shifted ranks are 26 and 3. The quotient rank is 23. Formulas (6) and (7) give $T-T'-2R'=55$ and $B-B'=17$. Thus any full-rank choice of 23 admissible columns on this polynomial, all congruent to unit multiples of $U$ modulo $12$ and with the specified ratio modulo $49$, has maximal-minor gcd divisible by $`12^{55}49^{17}`$. This calculation tests local exponents only. It makes no claim that an array of this type can satisfy the large-sample hypotheses in §1.
