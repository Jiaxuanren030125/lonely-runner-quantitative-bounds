# Audit of the subpower coefficient estimates and extraction of weighted triples

## Finding and scope

The six sections reviewed here establish the stated reduction, conditional on their explicit inputs. The proof uses two probability measures. Time is uniform on the circle. In the counting arguments the probability of a triple is proportional to its integrated weight. The common divisibility bounds require control of the completions at each time before integration.

Let $V$ comprise $`n\le N`$ distinct positive integer speeds starting together, with arbitrary common divisor. A hit is $`\|vt\|\le 1/N`$, where $`\|x\|`$ is distance to the nearest integer. Write $`G_N(V)`$ for the measure of strict avoidance and $`L(v,w)=\max(v,w)/\gcd(v,w)`$. The count $`P_b`$ uses ordered pairs of distinct speeds with $`L\lt N^b`$. Each ordered triple $e$ of distinct speeds occurs at most once, with one primitive relation $`\sum_i h_i v_i=0`$, all $`h_i\ne0`$, and height $`H=\max_i |h_i|`$. Its nonnegative measurable weight $`p_e`$ is supported on simultaneous hits, and $`W_e=N^2\int p_e(t)\,dt`$. For any two specified slots and actual rows in them, a capacity $K$ bounds the sum of the $`p_e(t)`$ over all completions at each time. Null exceptional sets are harmless as there are finitely many pairs in each table.

The theorem labelled `weak:tight` requires a polynomial upper bound on the speeds in the units used for these hits, a fixed $K$, a pair with $`L\ge N^{D-o(1)}`$ in each triple for a fixed $`D\gt 2`$, and $`H\le N^{o(1)}`$ uniformly. It gives
```math
\lim_{M\to\infty}\limsup_{N\to\infty}
       N^{-2}\sum_{H\gt M} W_e=0.
```
Under the additional hypothesis that two slots belong to $X$ with $`E_+(X)=o(N^3)`$, the entire integral vanishes in the limit. Here $`E_+`$ counts ordered equal-sum quadruples. The third slot may use the entire table.

The extraction into the next argument, `entry:triples`, assumes a sequence with $`G_N(W)\to0`$, $`P_{2.856}(W)=o(N^2)`$ and $`\max W\le N^C`$ with fixed $C$. The manuscript also assumes minimality against deleting a positive fraction of the rows. The proof makes no further use of minimality after applying the structural decomposition. It passes to a subsequence with a fixed $`\kappa\gt 0`$, all three pair heights in each retained triple at least $`N^{2.856}`$ and $`N^\kappa\le H\le 10^5N`$, while retaining integral at least $1/8000$ and capacity at most nine in every direction. This is a deduction conditional on the hypothesized sequence. It does not assert such a sequence exists.

## Reviewed versions

The following titles and source labels identify sections in the main paper. The last column gives the first 16 hexadecimal digits of the SHA-256 hash of the section source at review.

| Section | Principal labels | Source hash |
| --- | --- | --- |
| Common rational vectors for short relations | `wlift:box`, `wlift:quotient`, `wlift:lift` | 5dc1b6c8dabd2803 |
| A fixed coefficient ratio in a dyadic range | `wterminal:moduli`, `wterminal:slope`, `wterminal:end` | 31f16921426b3002 |
| Alternating walks for growing coefficients | `wwalk:divisors`, `wwalk:clean`, `wwalk:exclusion` | 4e36e534ff440925 |
| Subpower coefficients with large logarithm | `wlarge:modes`, `wlarge:large` | 25137f574ce445a7 |
| Tightness of the subpower coefficients | `weak:contract`, `weak:tight`, `weak:energy` | 006d473f1f2b3c11 |
| From a near cover to weighted triples | `entry:survival`, `entry:scalar`, `entry:slice`, `entry:triples` | 4e30fc3021b53c8f |

## Two rows and one common random integer

For two speeds $a=gx$, $b=gy$ with $`\gcd(x,y)=1`$, choose $ys-xr=1$. In the basis $(s,r),(x,y)$ the nearest integers are $j(s,r)+i(x,y)$. The classes of $i$ are taken modulo $g$. For coefficients $u,v$ primitive together modulo $q$ and $`q\mid ua+vb`$, put $`\kappa=\gcd(q,ux+vy)`$. The congruence $`q\mid um_a+vm_b`$ requires $`\kappa\mid j`$ and leaves exactly $`g\kappa/q`$ classes of $i$. This integer can be greater than one. The unimodular change of basis gives $`\gcd(us+vr,\kappa)=1`$.

For a compact convex region $`B=-B\subset[-1,1]^2`$ in the scaled errors $`N(at-m_a),N(bt-m_b)`$, the unfolded time slices form an even function decreasing weakly away from zero. The central slice has length at most $2/(NL)$ in the variable $gt-i$, with $`L=\max(x,y)`$. Right and left rectangular sums on spacing $`\kappa`$ give the error $`2N\kappa/(qL)`$ about $`|B|/q`$ after multiplying the probability by $`N^2`$. Removing the central slice gives the one-sided bound $`|B|/q`$. On simultaneous hits, equality of centres modulo one is equality of real centres for the common time lift. This checks `wterminal:moduli` including $q=1$, $`\kappa=q`$ and a degenerate region.

For `wterminal:slope` fix $`h_a/h_b=u/v`$ with coprime signed $u,v$. Write $`(h_a,h_b)=t_0(u,v)`$ and $`d=|h_c|`$. Primitivity gives $`\gcd(t_0,d)=1`$. At a contributing time,
```math
d\mid D=|ua+vb|,\qquad d\mid M=um_a+vm_b .
```
Here $`D\gt 0`$ by full support. With $`T\le H\lt 2T`$ and $`d\lt T`$, subtraction of the two relations gives a strip of area at most $`4d/T`$. At $`d\ge T`$ the full square satisfies the same bound.

The union over $d$ needs one common event. Use $`Z=M+DZ_0`$ with $`Z_0`$ uniform modulo the least common multiple of the integers through $`\lfloor R^{10}\rfloor`$, where $`H\le R=N^{o(1)}`$. Every active completion still has $`d\mid Z`$, including when $Z=0$. For $`q\le R^{10}`$ the conditional probability of $`q\mid Z`$ is $`(r/q)\mathbf1_{r\mid M}`$ with $`r=\gcd(q,D)`$. The two-row estimate applied at $r$ gives the main term $`|B|/q`$ with error $`O(N^{-\eta})`$ if $`L\ge N^{1+\eta}`$. Summing the completion weights pointwise first gives just one factor $K$ for the union.

The following checks concern the truncated prime expansion.

* Set $`\ell=\log\log T`$, $`k=2\lceil50\ell\rceil`$, $`c_0=1/\log 2`$, $`z=c_0/2`$. For $`z\lt 1`$ the even Taylor cutoff majorizes $`z^x`$ for integers $`x\ge0`$. For $`c_0\gt 1`$ the truncated polynomial is increasing on those integers and exact at $`\lceil c_0\ell\rceil`$.
* Subsets of at most $k$ primes through $`T^{1/(4k)}`$ give distinct products of size at most $`T^{1/4}`$. Omitting primes dividing $d$ makes the combined modulus $ds$ for a product $s$. The absolute integration error after summation is $`O(z^{-c_0\ell}T^{5/4}N^{-\eta})=N^{-\eta+o(1)}`$.
* The two exponential rates are $`c_0-1-c_0\log c_0`$ and $`2z-2-c_0\log z`$. They agree and equal $`-\delta_0`$, where $`\delta_0=1-c_0+c_0\log c_0\gt 0.086`$. The loss $`\ell^{3(1-z)}`$ is at most $`\ell`$ for large $T$.

Thus the one-ratio bound is $`O(K\ell/(\log T)^{\delta_0})`$. In `wterminal:end` choose the first specified coefficient to have magnitude $H$. For fixed row multipliers $`D_a,D_b`$ the signed cofactors $`f_a,f_b`$ then determine both the rational ratio and $`T=H=|D_a f_a|`$. There is no further sum over dyadic scales. If $`|f_af_b|\le(\log H)^{\delta_0-\epsilon}`$, summing over cofactor pairs costs at most $`O(X\log(2X))`$ with $`X=(2\log D_a)^{\delta_0-\epsilon}`$. For $`0\lt \epsilon\le\delta_0`$ this leaves $o(1)$ per fixed ordered slot pair and actual pair when the minimum $H$ tends to infinity. For $`\epsilon\gt \delta_0`$ the family eventually empties.

## The common rational representation

The proof of `wlift:box` supplies the needed quantitative progression estimate in the integers. The background source is Rushil Raghavan, [*Improved Bounds for the Freiman–Ruzsa Theorem*, arXiv 2512.11217v2](https://arxiv.org/pdf/2512.11217v2), Propositions 3.1, 4.2 and 4.3, beginning on printed and PDF pages 9, 12 and 13 respectively. It motivates the entropy and Fourier steps. The proof under review uses its own objective, alternating sums and a separate lattice argument. It imports no numerical bound from those propositions.

For $`|A-A|\le K|A|`$ put $`k=\log(3K)`$ and $`D=\lceil e^{20}k\rceil`$. The entropy penalty is $`\tau(2\log|A|-\mathsf H(X)-\mathsf H(Y))`$ with $`\tau=1/(100\log D)`$. Conditioning the last summands on the two separate partial sums leaves a product law on $`A^2`$. If $`u_j`$ is total marginal entropy growth and $`\Delta_j`$ the entropy of the difference minus half the sum of marginal entropies, minimality bounds the conditional difference quantity below by $`\Delta_1-\tau(u_j-u_{j-1})`$. The sign matters. Subtracting the two chain rules and summing gives $`\Delta_j\le \Delta_1+\tau u_j`$. When $j=1$ or $j$ is even, the difference of two independent copies has the law of the alternating sum of length $2j$. Hence
```math
u_{2j}\le(1+4\tau)u_j+4k,\qquad
u_j\le100k\log D\quad(1\le j\le D^8).
```
The small entropy increment gives pairwise overlap at least $1/2$ of the selected translates. In the Fourier estimate the independent uniform variable on $A$ supplies the factor $`1/|A|`$ in the integral outside the large spectrum. This prevents a loss depending on $`|A|`$.

The phase representatives on the large spectrum take their values in $`[-1/2,1/2)`$. At radius $`\delta=D^{-2}`$ the representatives form a finite set $E$. The difference between two of the proposed translates, taken at the last differing index $j$, has distance at least $`3h_j`$ from the preceding span. Every element of $`E-E`$ has distance at most $`2h_j`$. The radius of all the translates is less than $1/8$, so the packing is valid for actual representatives. The spectrum contains an interval around zero, ensuring discreteness of the integer span and uniqueness of the underlying integer near the origin. For successive minima $`\lambda_i`$ of that lattice, splitting occupied classes modulo $`2^j`$ gives $`|E|\le\prod_i4\delta/\lambda_i`$. This count does not require the chosen independent shortest vectors to form a lattice basis.

For `wlift:lift` the input consists of the integrated bounds $`W_e\le C/H_e`$ and total weight at most $C$ for a fixed pair of slots and rows. Every used pair must have $`L\ge N^{1+\eta}`$. The coefficient decomposition $`h_v=D_v f_v`$ uses a common $`D_v`$ across positions with $`|f_v|\le e^J`$, where $`J\to\infty`$ and $`J\le J_0=(\log N)^{33/100}`$. The original height bound is $`H_e\le e^{J_0}`$. No polynomial bound on the speeds is needed for this representation. The following multiplicities were checked.

1. In a multiplier interval of logarithmic length $`\ell=10J(\log J)^8`$ and maximum $B$, a value $`D_v v`$ has at most $B$ original rows. Selecting a coefficient tuple on a dense graph of row pairs and passing to pairs of values costs at most $`B^2`$. The elementary four-step argument `boxes:graph` gives at least $`\rho^7 M^3/2^{18}`$ walks per chosen difference at density $`\rho`$ on sides of size at most $M$.
2. Within a retained part the initial selection omits values with fewer than $`Be^{-4\ell}`$ preimages there. There are at most $`(N/B)e^{2\ell}`$ values. This omits at most $`Ne^{-2\ell}`$ rows. Restoring the full part before extending the expressions makes the crossing estimate available at every step.
3. A fixed third row in the extension supplies at least $`(\log J)^{-8}\min(|S|,|P\setminus S|)/(12C)`$ new rows for the expressed set $S$ in a part $P$. Each extension introduces one generator. The constraints are cleared separately on each triple. Their common coordinate bound satisfies $`\log U=O_C(J^2(\log J)^{17})`$ and the dimension is $`O_C(J(\log J)^{17})`$.
4. In `wlift:quotient` orthogonal projection onto the complement of the real span of the scaled constraints preserves the required linear functional. The saturated kernel allows lattice basis extension. After size reduction, consecutive Gram–Schmidt lengths satisfy $`\ell_{i+1}\ge\sqrt3\,\ell_i/2`$. The coordinate recurrence costs at most $`4^{q-i}\sqrt d\,U/\ell_i`$ in coordinate $i$ of the rank-$`q`$ quotient of a $`d`$-dimensional box.

Writing the vectors as $`w_v/d_v`$, the maximum multiplicity $F$ of any numerator is at most $BU$. For the numerator box $`\mathcal B`$,
```math
F|\mathcal B|/N \le \exp(O_C(J^3(\log J)^{34})).
```
Only one $B$ appears on each side of a ratio of parallel vectors. Thus parallelism would imply $`L\le N^{1+o(1)}`$, since $`3\cdot33/100\lt 1`$. In the small-prime sieve a nonzero coordinate divisible by a prescribed $Q$ occupies at most $`1/Q`$ of its full symmetric interval. A nonzero minor linear in a longer coordinate has a coefficient given by a shorter one. After excluding primes dividing that coefficient, a divisor $Q$ no larger than the longer half-width costs at most $`2/Q`$. The exceptional proportions have factor $`\exp(-J^{11}+O(J))`$, absorbing even the square of $`F|\mathcal B|/N`$ for row pairs. This establishes the prime support estimates for each retained row and used pair without assuming distinct values $`D_vv`$.

## Large logarithms and labelled alternating walks

Here $`B=\log N`$, $`B^{33/100}\le J=o(B)`$, $`T=e^J`$, $`\delta=67/100`$, $`c=\delta/(1+\delta)=67/167`$. The short notation $i,j,k$ refers also to the speeds in those positions. Write
```math
g=\gcd(i,j,k),\quad d_i=\gcd(j,k)/g,\quad
r_i=h_i/d_i,\quad X_i=i/(g d_jd_k).
```
A prime dividing two different $`d_i`$ would divide all three speeds after division by $g$. Hence the $`d_i`$ are pairwise coprime and the speed relation gives $`d_i\mid h_i`$. For the actual nearest integers,
```math
r_k\mid\frac{j m_i-i m_j}{\gcd(i,j)},\qquad
\gcd(h_i,h_j)\mid\gcd(k,m_k).
```
The cross product of the primitive speed triple with its nearest integer vector is an integer multiple of the primitive relation. Its $k$ coordinate gives the first identity. The second uses primitivity in both equations. A fixed pair carrying either divisibility test has total constrained weight at most $4K/q$ for a tested divisor $q$, using distinct centres. In the second test include $k$ in the fixed pair.

### Choice of scale

In `wwalk:clean` the joint classes for $`\log H`$ and the three pairs of divisor exponents cost $`(\log B)^{O(1)}=J^{o(1)}`$. The moment estimate at exponent $`1/\sqrt J`$ controls the product of prime powers through $`e^{\sqrt J}`$ in the first divisibility. The exponent $`1/\log B`$ controls $`\gcd(k,m_k)`$ in the second one. Primes of $k$ above $B$ contribute $O(1/B)$ each to the logarithm of this last product, with $`O(B/\log B)`$ such primes by polynomial height.

For any nonzero integer of polynomial size, `wwalk:divisors` bounds its divisors up to $`T^{a+o(1)}`$ by $`T^{\delta a+o(1)}`$. Taking a fixed $`\delta\lt \lambda\lt 1`$ first gives a logarithmic Euler cost $`O_\lambda(B^{1-\lambda})=o(J)`$. For a divisor of size $`T^{O(1)}`$ whose small-prime part is $`T^{o(1)}`$, the number of choices drops to $`T^{o(1)}`$. Thus fixing two rows and their two coefficients leaves $`T^{o(1)}`$ choices of the remaining $`r_k`$. Its signed values divide a nonzero integer of polynomial size.

The smallest speed requires a separate deletion. For $`u\gt v\gt w`$ and $`H\le U=T^{1+1/\log B}`$, the condition $`w\lt u/(4U^3)`$ confines $`-h_u/h_v`$ to a $`1/(4U^2)`$ neighbourhood of $v/u$. Spacing of rationals makes this ratio unique. The coefficient gcd bound and the two divisor estimates allow at most $`T^{\delta+o(1)}`$ completions. With $`W_e\le4K/H`$ the total cost is $`O(N^2T^{-1+\delta+o(1)})`$, negligible compared with the selected weight of at least $`N^2J^{-o(1)}`$. On the survivors all $`X_i\ge N^{D-o(1)}`$.

### Which divisors can be read from two rows

Use the fixed probability $`W_e/\sum W_e`$ on the selected family. For $`R_p`$ the probability of unequal valuations, `wlarge:large` uses
```math
\sum_pR_p\log p\le 3AB,\qquad \sum_pR_p^2\log p\ll J
```
when the speeds are bounded by $`N^A`$. A unique minimum contributes a prime dividing the corresponding $`d_i`$. For a unique maximum at $k$ with the other two valuations equal, take two independent completions conditional on the actual pair $i,j$. A shared prime divides the determinant of their coefficient pairs. A zero determinant must be treated separately. For a fixed ratio $`s=h_i/h_j`$, the gcd bound allows $`T^{o(1)}`$ choices of the signed pair and the divisor bounds allow $`T^{\delta+o(1)}`$ completions. This bounds their total weight by $`T^{-1+\delta+o(1)}`$. Writing $`W_{ij,s}`$ for that weight and $`W_{ij}=\sum_sW_{ij,s}`$ gives the collision probability
```math
\frac{1}{\sum W_e}\sum_{i,j:\ W_{ij}\gt 0}
          \frac{\sum_s W_{ij,s}^2}{W_{ij}}\le T^{-33/100+o(1)} .
```
This uses no lower bound on individual $`W_{ij}`$. Even the crude $3AB$ prime cost on a collision is negligible.

Splitting at $`P=B^2/J`$ yields $`\sum_p R_p p^{-\lambda}\ll B^{1-2\lambda}J^\lambda`$ for $`\lambda`$ near $c$. The identity $1-2c=(33/100)(1-c)$ gives $O(J)$ at $c$, and replacing $c$ by $`c+1/\sqrt{\log J}`$ gives $o(J)$. The exceptional pairs removed by Markov's inequality for this latter estimate work simultaneously for every bounded divisor size exponent $a$ in `wlarge:direction`.

In `wlarge:modes` split a block along a cut with low crossing mass, charging the smaller side. Each vertex is charged at most $`1+\log_2(r\Lambda)`$ times for $r$ parts at scale $`\Lambda`$. The discarded small blocks cost at most $`r\Lambda^{-1+o(1)}`$ by the fixed-pair probability bound. In retained blocks each nonmodal class has size at most half the block. Summing its crossing mass counts an edge with unequal labels at most $r$ times. The same partition therefore works for all primes, including when only two slots are projected. No independent choice of block for each prime is allowed.

For valuation mode $`m_p`$, separate the full prime powers of $`d_i`$ according as $`\nu_p(i)\lt m_p`$ or $`\nu_p(i)\ge m_p`$, giving $`d_i^-,d_i^+`$. For fixed $i,j$, the possible supports of $`d_i^-`$ and $`d_k^+`$ have total prime logarithm $`J^{1+o(1)}`$ after the stated deletions. Every prime in the first support has $`\nu_p(i)\lt m_p`$ and $`\nu_p(j)\gt \nu_p(i)`$. If $i$ is not the unique minimum, then both $i,k$ are below the mode. A prime in the second support requires both $i,j$ above the mode. These two supersets are determined by the given pair. Each permits $`T^{o(1)}`$ products of size at most $`T^2`$ by an Euler bound at arbitrarily small fixed positive exponent.

Write $`d_i=T^{t_i+o(1)}`$, $`d_i^-=T^{l_i+o(1)}`$, $`|r_i|=T^{\rho_i+o(1)}`$. Given $i,j$ the exponents bounding the counts of $`d_i`$ and $`d_k`$ are $`A_i=c(t_i-l_i)`$ and $`B_k=\delta l_k`$. The second estimate uses $`d_k^-\mid\gcd(i,j)`$.

### The stopping rule

For a slowly decreasing $`\epsilon\gt 0`$, take $`\mathcal P`$ to be the primes $`J\le p\le e^{\sqrt J}`$ with $`0\lt R_p\le J^{-4\epsilon}`$. After the exceptional deletions described below, classify the edges by which of the three $`d_i^+`$ have at least $`J^{1-\epsilon/2}`$ distinct prime divisors in $`\mathcal P`$. Keep a heaviest class among these at most eight classes. If each $`d_i^+`$ has fewer than $`J^{1-\epsilon/2}`$ distinct factors from $`\mathcal P`$, these factors and their multiplicities can be chosen in $`\exp(O(J^{1-\epsilon/2}\log J))=T^{o(1)}`$ ways from the primes of $j$. Smaller primes and primes with larger $`R_p`$ have total logarithm at most $`J\log J+J^{8\epsilon}\sum_p R_p^2\log p=J^{1+o(1)}`$. Larger primes appear at most $`O(\sqrt J)`$ times. Consequently $`d_i`$ has $`T^{o(1)}`$ choices given $i,j$. This is case II of `wwalk:exclusion`.

Otherwise $`d_x^+`$ reaches that threshold in the chosen class for some slot $x$. Each counted prime puts both other slots $u,v$ above the mode. Write $`F_u`$ for the primes of $`\mathcal P`$ where $u$ is above the mode and $`\mathcal E_1`$ for the family before this last classification and the exceptional deletions. The bound on the number of vertices off the mode gives
```math
\mathbb E\!\left[\mathbf1_{\mathcal E_1}\mathbf1_{\sum_{p\in F_u}R_p\le J^{1-\epsilon}}
             |F_u\cap F_v|\right]\le J^{1-\epsilon+o(\epsilon)}
```
under the original probability measure. For $`|F_u\cap F_v|\ge J^{1-\epsilon/2}`$, the loss from discarding cases with $`\sum_{p\in F_u}R_p\le J^{1-\epsilon}`$ is at most $`J^{-\epsilon/2+o(\epsilon)}`$ in each order of $(u,v)$. Choose $`\epsilon`$ so slowly that this is negligible relative to the preceding class of probability $`J^{-o(1)}`$. The primes with two deviations from the mode contribute at most $`J^{1-3\epsilon}`$ to the remaining weighted sum. Thus for each of $u,v$ the primes where that slot is uniquely maximal and the other two valuations agree have total $`R_p`$-weight at least $`J^{1-\epsilon}/2`$.

Fix $k=u$ or $v$, the other two speeds $i,j$ and both $`d_i,d_j`$. At a shared prime for the event above, two candidate slopes $`r_i/r_j`$ satisfy the same linear congruence. For different slopes their determinant is nonzero of absolute value less than $`U=1+2\max|r_i|\max|r_j|`$. Use one realizing edge per slope. A stopped word of distinct primes all of which support a slope, with product exceeding $U$, can support only that slope.

The original draws have law $`R_p p^{-c}/Z`$, where $`Z=\sum R_p p^{-c}\ll J`$. The comparison draws choose without replacement in the selected edge's prime set with probabilities proportional to $`R_p`$. The weight available before step $s$ is $`b_s\ge J^{1-\epsilon}/3`$ throughout, since at most $`O(J/\log J)`$ draws each remove at most $`J^{-4\epsilon}`$. The ratio of word probabilities is
```math
  \prod_s(b_s/Z)\left(\prod_s p_s\right)^{-c}
  \ \ge\ \exp(-O(\epsilon J+J/\log J))(Ue^{\sqrt J})^{-c}.
```
The final prime is included in the overshoot, and no stopped word is a proper prefix of another. The resulting slope count is $`T^{c(\rho_i+\rho_j)+o(1)}`$. Weight comparison gives $`1\le c(2-l_i-l_j)+\delta l_k`$ for each of $k=u,v$. Ordering $`l_u\le l_v`$ yields
```math
l_v\ge l_u\ge (1-2c)/(\delta-c)=3300/4489\gt \delta.
```
These are precisely the two large lower-part exponents required in case I of `wwalk:exclusion`.

### Alternation, reversal and conditional histories

For anchor $x$ keep the label $`(x,\gcd(x,y),\gcd(x,z))`$ at every vertex. This fixes $`g,d_y,d_z`$ and $`X=X_x`$ while $`d_x`$ can vary with the edge. The degree cuts in all three graphs must remove the same triples. Given $x,u$ and the two values $`d_u,d_v`$, the label is determined. A vertex on side $u$ therefore has surviving degree at least $`T^{-A_u-B_v-o(1)}`$. In case II use $`A_i=0`$, $`B_i=\delta t_i`$.

Put $`U_j=j/\gcd(x,j)`$, so $`\gcd(U_j,X)=1`$. An edge from $u$ to $v$ obeys
```math
h_xX+r_uU_u+r_vU_v=0 .
```
For fixed label, departure vertex and signed $`r_u,r_v`$ the possible $`h_x`$ lie in one class modulo $`C=|r_v|/\gcd(X,r_v)=T^{\rho_v+o(1)}`$, since $`\gcd(X,r_v)\mid r_u`$. Set $`a=1-\rho_v`$ and $`m=\min(t_x,t_v)`$. The successor bound is $`T^{a-S_x(v)+o(1)}`$ where $`S_x(v)=m-c(m-l_x)_+`$ in case I and $`S_x(v)=m`$ in case II.

The delicate possibility is $`t_x\gt a`$ in case I. Distinct candidates $h,h'$ obey
```math
\gcd(h,h')\le\gcd(h,C)|h-h'|/C\le T^{a+o(1)} .
```
Thus a divisor strictly above this bound can identify only one candidate. Start with $`d_x^-`$ and multiply in the small prime factors of $`d_x^+`$ until crossing a common slightly larger cutoff, using the remaining large factors if necessary. The small-prime product used has size at most $`T^{(a-l_x)_++o(1)}`$ and divides $`U_u`$. The other two factors each have $`T^{o(1)}`$ choices. This gives the claimed bound by monotonicity of $`b-c(b-l_x)_+`$ and $`m\le a`$. When $`t_x\le a`$ ordinary counting modulo $`\mathrm{lcm}(C,d_x)`$ suffices. In case II there are only $`T^{o(1)}`$ possibilities for $`d_x`$.

Use starting probabilities proportional to degree and transition probabilities proportional to edge weight. Each oriented edge then has probability $`W_e/(2W_*)`$ at every step for remaining total weight $`W_*`$. Write $`\alpha_i,\gamma_i`$ for the signed $r$ values at departure and arrival in step $i$. Products of the ratios $`-\alpha_i/\gamma_i`$ reduce to $p/q$, where $`q\gt 0`$. If $`P,Q`$ are the two absolute products and $`s=\gcd(P,Q)`$, substitution gives
```math
X\mid s(pU_0-qU_\ell),\qquad
\gcd(X,s)\le\prod_i\gcd(\alpha_i,\gamma_i)\le N^{o(1)} .
```
For example, take $N=8$, speeds $(12,33,35)$ and $t=20/47$. The nearest integers are $(5,14,15)$, all three errors are strictly below $1/8$ in magnitude, and $(5,-5,3)$ annihilates both vectors. Anchor at $35$ and traverse from $12$ to $33$. Then $X=35$, $s=5$ and $p=q=1$. The modulus divides $5(12-33)$ and fails to divide $12-33$. This illustrates the need to track the cancelled factor in the modular identity.

For two reduced fractions at fixed labelled endpoints, the determinant is divisible by $`X/\mathrm{lcm}(\gcd(X,s),\gcd(X,s'))`$. In the dyadic height range $`[R,2R)`$, inverting fractions larger than one in absolute value in a separate class leaves $`O(1+R^2N^{-D+o(1)})`$ candidates.

For length at most $`\lceil C_0 B/J\rceil`$ at fixed $`C_0`$, assigning the signed factors of $`s|p|,sq`$ to their steps costs $`N^{o(1)}`$. The small-prime parts of these products are $`N^{o(1)}`$, and at most $`O(B/\sqrt J)`$ other prime factors need assignment. Multiplying the successor bounds and inverse departure degrees gives a probability upper bound at fixed endpoints and $p,q,s$ of $`N^{-2+o(1)}T^{\ell\mu_x}/(sq)`$ with
```math
2\mu_x=\sum_{j\ne x}(A_j+B_j-S_x(j)).
```
Alternation leaves at most one unmatched step. Reversal preserves the probability and replaces $sq$ by $`s|p|`$. The sum over $s$ is harmonic. There are $`N^{2+o(1)}`$ or fewer initial vertices and at most $N$ possible final rows per initial vertex, since the label is unchanged. These facts recover `wwalk:distribution`,
```math
\Pr(R\le\max(|p|,q)\lt 2R)\le N^{1+o(1)}T^{\ell\mu_x}
    \big(1/R+R/N^D\big).
```

For $`\mu_x\le0`$ the first crossing of $`N^{1+\eta}`$ has height at most $`N^{1+\eta+o(1)}`$, so its probability is $o(1)$ for $`0\lt \eta\lt (D-2)/2`$. A negative $`\mu_x`$ also excludes a terminal height below this threshold for sufficiently large fixed $`C_0`$. Thus every $`\mu_x\ge0`$. Case I contradicts this by taking $`l_x\gt \delta`$ and using $`S_x(j)\ge l_x t_j`$ with another $`t_j\gt \delta`$. In case II a maximal $`t_x`$ forces $`t_y=t_z=0`$, $`\mu_x=0`$. The expected terminal log height is at most $`(1+o(1))B`$, by the crossing estimate and then $`\eta\downarrow0`$.

The last step in case II needs the dependence on past denominators. Write $`P_i,Q_i`$ for the running products. Given the past, possible divisors of $`\gcd(\gamma_i,P_{i-1})`$ above $`T^\xi`$ number at most $`T^{o(1)}`$ for fixed $`\xi\gt 0`$ by the small-prime restriction. Each costs at most $`4K/T^\xi`$ in weight on the actual pair, and the current degree is at least $`T^{-o(1)}`$. This gives expected log loss $o(J)$. The reduced numerator obeys
```math
|p_i|\gcd(P_{i-1},\gamma_i)\gcd(\alpha_i,\gamma_i)
\ \ge\ |p_{i-1}|
         \frac{|\alpha_i|}{\gcd(\alpha_i,Q_{i-1})}.
```
The expectation of the log of the quotient on the right decreases weakly with $i$ by stationarity and deletion of the first factor in the history. Summing bounds its terminal value by $`(1/C_0+o(1))J`$, doubled after specifying the final orientation.

One may draw a reversed history independently at every possible labelled departure vertex, then a last edge with law $`W_e/W_*`$. Detailed balance gives the required conditional distribution for the history used. This construction works for two anchors on the same last triple because the surviving measures agree. Given all histories and the two known rows, there are only $`T^{o(1)}`$ labels for each anchor used. An error cutoff $`T^\theta`$ then leaves $`T^{\theta+o(1)}`$ possible signed predicted coefficients. For $`t_x\gt 0`$ take $`\theta=t_x/2`$ and $`C_0\gt 8/\theta`$. For all $`t_i=0`$ use both anchors with $`\theta=1/4`$ and $`C_0=100`$. Markov's inequality gives success probability at least $1/2$ in each case. After the histories are fixed, counting completions bounds this probability by $`T^{\theta-t_x+o(1)}`$ in the first case and $`T^{2\theta-1+o(1)}`$ in the second, a contradiction. No common time along the walk is assumed.

## Contraction below the logarithmic cutoff

The theorem `weak:tight` starts with one large pair in each triple. Expressing the third speed ratio through the other two coefficients shows that each pair has height at least the largest height divided by $2H$. Thus all used heights exceed $`N^{1+\eta}`$ for some fixed $`\eta\gt 0`$. At simultaneous hits $`\sum h_i m_i=0`$ since $`3H/N\lt 1`$. A coincident pair then makes the third centre coincide as well. Per fixed first pair the loss in $`W_e`$ summed over coincidences is at most $2KN/L=o(1)$. The previous large-logarithm estimate now applies.

For smaller $H$, write $`h_i=D_i f_i`$, one multiplier per actual row, and maintain $`|f_i|\le e^J`$. In the rational representation $`X_v=g_vY_v`$ put $`s_v=\nu_p(g_v)`$ at each prime. The factors
```math
b_k=\prod_{p\le e^J}p^{(\min(s_i,s_j)-s_k)_+},\qquad r_k=f_k/b_k
```
are defined anew on each triple. The vector equation and primitivity of each $`Y_v`$ give $`b_k\mid f_k`$. If $`p^\nu\mid r_k`$, divide the vector equation by $`p^{\min(s_i,s_j)}`$ and reduce modulo $`p^\nu`$. One of the two remaining vectors has a unit coordinate. The other coefficient must be a unit since $`p\mid f_k`$ and the original relation is primitive. This forces one primitive unit class for $`(f_i,f_j)`$ and the Chinese remainder theorem gives one class modulo any $`q\mid r_k`$. If $`s_i=s_j`$, the wedge $`Y_i\wedge Y_j`$ is divisible by $`p^\nu`$.

A nonunit $`D_i`$ or $`D_j`$ does not invalidate this argument. Diagonal multiplication by the fixed factors preserves simultaneous multiplication by a unit, and any actual completion has $`\gcd(h_i,h_j,q)=1`$. Thus `weak:class` costs $`O_K(1/q)`$ for the entire class. All congruences are applied to the original speeds and original nearest integers.

The prime support bound gives at most $`O(J^{20})`$ possible primes of $`r_k`$ for fixed $i,j$. The sum of the small-prime logarithms weighted by $`W_e`$ is $`O_K(N^2\sqrt J)`$. Discarding logarithms above $`J^{7/10}`$ costs $`O_K(N^2J^{-1/5})`$. The number of possible remainders per fixed pair is then at most $`\exp(J^{7/10}+O(\sqrt J\log J))`$ up to sign. Applying the class bound with $`q=|r_k|`$ permits the cutoff $`\log|r_k|\le J^{3/4}`$.

Define $`u_p`$ as the number of used rows with $`s_v(p)\ne0`$ divided by $N$. The exceptional prime set $`\mathcal S`$ where $`u_p\ge J^{-40}`$ has prime logarithm sum at most $`J^{60}`$. Outside it the mass meeting two nonzero valuations is $`O_K(N^2\sum_{p\notin\mathcal S}u_p^2)=O_K(N^2J^{-20})`$ in the range $`p\le e^J`$. For each remaining triple at most one of its valuations is nonzero there. Consequently the part of $`b_i`$ outside $`\mathcal S`$ is
```math
E_i=\prod_{p\le e^J,\ p\notin\mathcal S}p^{(-s_i(p))_+} .
```
This is independent of the position of the row. That independence is essential to the next application of `wlift:lift`.

### Excluding large residual factors

Write $`B_i=b_i/E_i`$. A failure of the contraction with mass $`\gg N^2(\log J)^{-8}`$ would give a common scale $`J^{9/10}/3\le R\le J`$, $`B_i=\exp((t_i+o(1))R)`$ with $`\max t_i=1`$, and weight at least $`N^2R^{-o(1)}`$. Here the exponents are local to this argument. The removed factors $`E_i`$ are units on $`\mathcal S`$. The remaining determinant after removing them has log size at most $`(2+o(1))R`$ when nonzero. The total weight of completions with a fixed rational slope and missing position $k$ is at most $`\exp((-(1-\delta')t_k+o(1))R)`$ per given pair, where $`\delta'=1-1/200`$. This follows from the Euler count of $`B_k`$ on a support of prime logarithm sum at most $`R^{100}`$, then the class bound at $`q=B_k`$. It requires no count of the missing $`E_k`$.

For every active position $k$ with $`t_k\gt 0`$, drawing two completions conditionally on the fixed pair therefore gives
```math
\sum_{p\in\mathcal S}\Pr(s_i=s_j\lt s_k)^2\log p\ll R.
```
The logarithmic cost of primes with a unique minimum is at most $`\sum_i\log B_i=O(R)`$ on each edge. For three active positions the second moment of nonconstant labels follows. For two active positions apply the estimate to those two slots alone. A difference between them without a unique minimum forces one of them to be the unique maximum.

In the modal partition let $`a_i`$ be the exponent of the part of $`B_i`$ with $`s_i\ge m_p`$, the upper part. Given a fixed pair, a known lower part and the missing upper part each have $`\exp(o(R))`$ choices after the indicated Markov deletions. The checks split by the number of active positions.

* For three, the bound at $c'=1/2-1/800$ for the sum of weighted prime probabilities follows by splitting at $`P=R^{199}`$. Both terms have exponent $`599/800\lt 3/4`$. Each known upper part consequently costs $`\exp((c'a_i+o(1))R)`$ choices. The three weight comparisons yield $`t_k\le c'(a_i+a_j)+\delta'(t_k-a_k)`$. On summation the coefficients $`1-\delta'=1/200`$ and $1-2c'=1/400$ are positive.
* For two, let $i,j$ be active and $k$ inactive. The known pair $i,k$ reads the projected block mode from $i$ alone. In the possible support of the unknown upper part of $`B_j`$, both $`s_i,s_k`$ exceed this mode. Then $`s_j`$ equals the mode and is uniquely minimal, or $i,j$ both differ from it. Both events have the required aggregate bound. This gives $`t_j\le\delta'a_i+\delta'(t_j-a_j)`$ and its reverse, contradicting $`t_i+t_j\gt 0`$.
* For one, the two known inactive positions admit only $`\exp(o(R))`$ slopes. The weight estimate for a fixed slope already gives exponential decay.

The iteration replaces $`D_v`$ by $`D_vE_v`$ and $J$ by $`J^{9/10}`$. The multiplier continues to divide every incident coefficient. Starting with a contradicting family of heights at least $`H_{\min}\to\infty`$, stop at the first $`J\le J_*=\sqrt{\log\log H_{\min}}`$. Every applied step has $`J\gt J_*\to\infty`$. A failing sequence of steps would itself satisfy the uniform single-step hypotheses. The sum of the costs is bounded by
```math
O\left(\frac{N^2(\log J_*)^{-8}}{1-(9/10)^8}\right)=o(N^2).
```
The final product of any two cofactors is at most $`\exp(2J_*)\le(\log H)^{0.04}`$ eventually. This is inside `wterminal:end`. It proves tightness with the order of limits stated above.

For `weak:energy` fix the two slots in $X$ and fixed nonzero coefficients $a,b,c$. If $r(s)$ counts $ax+by=s$, then $`\sum_s r(s)^2\le E_+(X)`$ by Cauchy–Schwarz on the two dilated difference counts. The distinct values $-cz$ give at most $`\sqrt{NE_+(X)}=o(N^2)`$ triples. Use $`W_e=O_K(1)`$ for each, take $`N\to\infty`$ for a finite set of coefficients, and only then increase the cutoff.

## Passing to the large-coefficient problem

The separate decomposition `boxes:decomposition` supplies $`W=X\sqcup Y`$ with $`E_+(X)=o(N^3)`$ and limiting $`|X|/N\ge1/2`$. At deterministic changed widths, the retained $X$ count has covariance $o(1)$ with the $Y$ union indicator. The expected number of common active centres at original width is $o(1)$. The $Y$ union probability is at most $`b-b^2/4+o(1)`$ for total raw mean $b$. The choice of representatives in $X$ precedes the radius change. The polynomial height bound in `fold:pair` applies in these same units.

For `entry:survival` set $`D(s)=\sum_{v\in W}\min(vs,2/N)`$ and choose $D(T)=d=2/5$. At contracted times $`\theta t_i`$ with $`D(t_i)=id/r`$ and one uniform $`\theta\in[1-\eta,1]`$, let $`\lambda_i=D(\theta t_i)`$. If every grid point is covered but no initial arc survives, the last departing initial arc and a receiving arc absent at the start have different real centres. This also permits the two arcs to use the same row. A receiving row need not be a new speed.

For $`Q=vw/\gcd(v,w)`$ the nonzero differences are $`j/Q`$ with multiplicity $`\gcd(v,w)`$ per period. If $`L\lt N/4`$, a contributing difference forces $`Qt_i\ge1/2`$ and leaves $`O(Qt_i)`$ possibilities. Integrating the enlarged overlap in $`\theta`$ gives a bound of order $`1/(\eta N^2)`$ per pair, including diagonal pairs. For $`N/4\le L\lt N^{2.856}`$ the ordinary variation estimate gives $`O(1/N^2)`$ per pair. At $`L\ge N^{2.856}`$ its error sums to $o(1)$. Relaxing coverage at the $r+1$ grid points costs at most $`(r+1)G_N(W)`$ and the contraction costs at most $`\eta d`$. The main sum is
```math
\sum_i(\lambda_i-\lambda_{i-1})\lambda_i
=\tfrac12\big(\lambda_r^2+\sum_i(\lambda_i-\lambda_{i-1})^2\big)
\le \tfrac12 d^2(1+1/r+\eta).
```
Sending $N$ to infinity first, then $`\eta`$ to zero and $r$ to infinity, gives the upper bound $`d^2/2`$ for failure to survive.

At the midpoint set $`s_v=(1-NvT/2)_+`$, so $`s_v/v`$ is nonincreasing. The surviving arcs of each rational centre in $X$ are covered by that of its retained slowest row. Let $U$ count surviving retained rows in $X$ and $J$ indicate survival in $Y$. If their limiting means are $y,w$, `fold:select` gives $`\mathbb E(U)_2\to y^2`$ and the decomposition gives $`\mathbb E(UJ)\to yw`$. The limiting unfiltered means $m,b$ of $`X,Y`$ satisfy $`0\le b\le1`$ and $`m+b\le8/5`$.

The weighted count $S$ in `entry:lower` uses multipliers $1$ on $XXX$ and $`h=k-\ell`$ on $XXY$. For the first two fixed slots the two contributions sum to at most $k$ after multiplication. For another fixed slot pair the third slot specifies which rule applies. In the mixed case $`U\le k+1`$, so at most $k$ choices remain. Thus the unmultiplied pointwise capacity is at most nine in every direction. The multiplied capacity is at most $7k$. A shared-centre exception can cost only a bounded amount where $`U\le k+1`$, and for $`U\ge k+2`$ the truncated count already equals $`k(U)_2`$.

The six quartics in `entry:scalar` give a minimum Bernstein coefficient of $`333/112000\gt 1/400`$. With the preceding moments this gives $`\liminf\mathbb E S\gt m^3+hbm^2+1/400`$. Removing pairs strictly below the height threshold costs $o(1)$ by the distinct-centre bound $`4/N^2`$ and the multiplied capacity. Equality at the threshold remains in the family.

Choose a shortest Euclidean integer relation $a$ once for each remaining ordered triple. Write $`R=\|a\|_2`$ and $`V_*`$ for the Euclidean norm of the primitive speed triple. Projection perpendicular to that triple gives covolume $`1/V_*`$ and the dual relation lattice gives $`R^2\le2V_*/\sqrt3`$. The level $`j=a\cdot m`$ has transverse spacing $`R/V_*`$. For $`j\ne0`$ the sum of section integrals costs at most the volume $`8s_1s_2s_3/N^3`$, with a chord error at most $`12R/(N^2V_*)`$. Since $`V_*\ge N^{2.856}`$, all chord errors together cost $`O(N^{1-2.856/2})`$. The volume terms sum to at most the raw cubic expression in the limit, because each ordered triple pays once. The division of the three speeds by their common factor is local to this integral estimate. The actual weights stay on one clock.

At $j=0$, after omitting the central projected point, a right-endpoint sum bounds the remaining measure by $`4\sqrt3/(N^2R)`$. A zero coordinate of $a$ would force equality of two centres. Discarding $`\|a\|_\infty\gt 10^5N`$ and removing the multipliers leaves total integral with lower limit at least
```math
\frac{1}{7}\left(\frac{1}{400}-\frac{28\sqrt3}{10^5}\right)\gt \frac1{4000}.
```
If every fixed $`\kappa\gt 0`$ eventually left less than $1/8000$ on $`\|a\|_\infty\ge N^\kappa`$, choose increasing indices at cutoffs $1/j$. The lower range would be uniformly subpower with positive limiting lower mass, contrary to `weak:energy`. Thus the claimed subsequence exists, with both the speed and nearest-integer relations at every positive weight. These are the hypotheses of `graph:input` with a stronger pair condition and fixed capacities.

## Independent finite checks

The finite checks in `check_extraction.py` use only the Python standard library. Run with Python 3.10 or later and assertions enabled.

~~~sh
python -B -X utf8 check_extraction.py
~~~

* Four tables with $N=n$ are listed in `TABLES`. The program partitions a period at the exact hit endpoints, considers increasing triples with three distinct centres, and chooses one normal per triple before forming the capped weights. The 1,236 open time cells yield 99 chosen triples, including nine with several candidate normals. The 809 joint congruence bounds include 305 at modulus above one.
* In all three anchor choices and both orientations the program enumerates walks through length four. The 13,862 nonempty prefixes include 238 with $`\gcd(X,s)\gt 1`$. The congruence would fail in 140 prefixes if $s$ were cancelled outright. All 3,008 distinct fraction comparisons obey the determinant divisibility. It checks reversal with rational transition probabilities and the reduced-numerator inequality at every prefix.
* With $i=127$, $j=179$, $k=ai+bj$ and coprime $`1\le a,b\le5`$, the 19 slopes give 58 distinct stopped words at $U=51$, including 44 requiring multiple draws. The program cancels $Z$ and raises the likelihood identity to the power 167 for exact arithmetic. It bounds the original weights by rational enclosures of $`p^{-67/167}`$.
* Sixteen explicit rational vectors give 213 primitive triples passing the multiplier conditions. Of 1,592 class checks, 467 include a nonunit row multiplier. There are 250 checks of prime-power wedge divisibility. The entropy inequality is tested on 27 finite laws by integer products of counts. All 30 Bernstein coefficients are checked by evaluating the corresponding quartic at five rational points.

These calculations test local identities. The tables are finite and are not asserted to satisfy the hypotheses of an asymptotic contradiction sequence. This audit covers the six specified sections and their interfaces. It relies on the stated structural decomposition, leaves the full height reduction and the later algebraic exclusions to separate proofs, and gives no effective starting value of $N$. At $N=n+1$ an isolated time of equality can satisfy the lonely runner conjecture even though it contributes no strict avoidance measure.
