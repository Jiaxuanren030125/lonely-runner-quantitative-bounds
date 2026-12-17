# From near coverage to an actual subfamily of polynomial height

## Referee assessment

**The reduction passes this internal review with the stated inputs.** I found no unresolved implication in the four sections listed below. The conclusion concerns a sequence of avoidance measures. It leaves open the existence of a time satisfying the lonely runner inequality for each individual input.

Use the same integer $N$ throughout a deletion. The $`n\le N`$ runners with distinct positive integer relative speeds in $V$ start together. Write $`\|x\|`$ for the distance to the nearest integer. A hit means $`\|vt\|\le1/N`$. For normalized Haar measure on the circle write

```math
G_N(V)=\Pr_t\bigl(\|vt\|\gt 1/N\text{ for all }v\in V\bigr),
\qquad H(V)=\frac{\max V}{\gcd V}\quad(V\ne\varnothing).
```

Call a sequence with $`N\to\infty`$ and $`G_N(V)\to0`$ a near cover. The reviewed theorem gives absolute $`C,\eta\gt 0`$. If $`N\to\infty`$ and $`G_N(V)\to0`$, actual subsets $`W\subseteq V`$ can be chosen with $`G_N(W)\to0`$, $`H(W)\le N^C`$ and $`|W|\ge(1/2+\eta)N`$ eventually. The minimality corollary allows a subsequence on which $`|W|/N`$ converges and removing at least $`\delta N`$ speeds forces avoidance bounded below by a positive constant for each fixed $`\delta\gt 0`$. That constant can depend on the sequence.

The following identifiers are LaTeX labels. The hashes identify the reviewed source sections before typesetting. Section numbers and page numbers can vary in a combined edition.

| Section and principal label | SHA-256 |
|---|---|
| Polynomial height from weighted integer relations, `bdecode:thm` | `105f0ae80d6398b10bd6ddcf1955c081b1a8ac40bc5a5a2b810b50cc8c553b43` |
| Avoidance on a sparse set of speeds, `bsparse:poisson` | `af796f21af82af3de4c41a75f45b52deba9358fc6044f767be1e981c0360def3` |
| Transfer at polynomial separation, `bfree:transfer` | `f014cace8c7594dad1d93efc5923e01020cc7459a1860855a6c2e268b271139a` |
| An actual subfamily of polynomial height, `base:power` and `base:minimal` | `bd00dcad2b664d773a802cfe0d34c5a303834af091031ecd6c7d1830bdadde1c` |

### Inputs and logical order

1. **The additive lemma.** The argument uses growth of sumsets and an injectively parametrized symmetric progression inside $`2S-2S`$. I checked the statement and argument of J. Ren, [*Quantitative Bounds and Local Spectra for the Lonely Runner Problem*, v1.1](https://github.com/Jiaxuanren030125/lonely-runner-quantitative-bounds/releases/tag/v1.1), study S5, [Appendix A, Lemma A.1](https://github.com/Jiaxuanren030125/lonely-runner-quantitative-bounds/blob/1e0dd558a77ad718ff046ba786ff756b3c0e71a8/papers/central-triples.tex#L598-L659), printed S5-15 through S5-17, combined PDF pages 261–263. With $`\ell=\log(2|S-S|/|S|)`$ the rank is $`O(\ell^3)`$ and the size is at least $`|S|\exp(-O(\ell^4))`$. The rational vector space hypothesis accommodates the finite real sets here. The cyclic model preserves eight-term equalities, enough to lift differences of sums and the additive steps inside the box.
2. **The strict measure input.** X. Hu and Y. Jing state the needed result just after Theorem 1.1 in [*Near optimal gap in the Lonely Runner Conjecture*, arXiv:2610.23790v1, p. 3](https://arxiv.org/pdf/2610.23790v1#page=3). Their [§8, pp. 23–24](https://arxiv.org/pdf/2610.23790v1#page=23) gives at least $`\kappa_0\gt 0`$ mass of strict avoidance at radius $1/(2m)$ for $`m\ge2`$ distinct positive integer speeds. I checked this use and the final combination in §8. The preceding estimates in that preprint remain external inputs. The union of hits gains at most $`(2m/N-1)_+`$ on passage to radius $`1/N`$. Hence $`\liminf m/N\ge(1+\kappa_0)/2`$ for a near cover and $`\eta=\kappa_0/4`$ suffices for the eventual size bound.
3. **Comparison with a single direction.** The imported theorem `direction:comparison` bounds free avoidance below by an absolute positive constant times the smallest avoidance in a direction. I checked the interface and the deduction from the small-direction proposition and the area bound. The geometric argument behind that proposition belongs to the separate direction analysis. Its constant must be uniform in the dimension. In both applications the number $n'$ of free rows grows by the union bound and $`1/N\le1/n'`$.
4. **Order of dependence.** The weighted relation theorem supplies the unweighted tail lemma. The first transfer uses the signed sparse integral. The second transfer uses the tail lemma and its own mixed moments. Both transfers use `base:spectral`, whose proof is independent of the extraction. Thus the forward reference from `bfree:transfer` back to a lemma in the final section creates no logical cycle.

## Weighted relations and the sparse tail

**Positions and coefficients.** For fixed $`k\ge3`$, each of the $k$ lists has $O(N)$ nonzero real values, distinct within a list. On each tuple of positive weight there is a homogeneous integer relation with all coefficients nonzero, of height $`h\le N^B`$. The requirements are total weight $`\gg N^{k-1}`$, weight $O(1/h)$ on the tuple and an $O(1)$ sum over any one varying position. The conclusion gives a common bounded list $`z_1,\ldots,z_s`$ of actual values representing $`\gg N`$ entries of each list. A representation of $v$ has the form $`qv=\sum_i a_i z_i`$ with integer coefficients and $`1\le q\le N^D`$, $`|a_i|\le N^D`$, for a fixed $D$. The denominator may depend on the entry. All bounds depend on the fixed parameters. Changing the values by rational rescaling later in the proof can create repetitions. The line sums and all choices of witnesses still count positions.

**Compression.** In `bdecode:normal` the six directed multiplicity comparisons discard at most one quarter of the input lower bound. After choosing a multiplicity range, the same value may appear several times among the common neighbors. Dividing the number of positions by the multiplicity bound at each of the two difference counts supplies the required counts of distinct values. A prescribed set remains available in full.

In `bdecode:compression` the center graph uses separate variables for a target and an input of the same name. A spanning tree of logarithmic depth expresses the inputs in terms of a root, the targets and the auxiliary columns. Comparing two paths, then eliminating the root if necessary, costs only a fixed multiple of the tree depth in the logarithm of the height. The selected targets exclude small relations even in the presence of the auxiliary columns at their respective scales. After giving the targets independent unit vectors and the auxiliaries zero, passing to the quotient by one target either sends a previously nonzero endpoint to zero or merges two distinct nonzero proportionality classes. In the latter case the smaller class at least doubles its mass. The score bound thus pays for each color with the actual degree cap.

The subsequent rank bound uses the original position columns. Positive degree $`\gg N`$ and the fixed-pair weight cap yield a normalized Gram matrix at squared Frobenius distance $O(1)$ from the identity. A minor of the smaller matrix of representations pays for each column scale once. In the notation $`R=\log(2N)`$, $`T=R^{1/14}`$, the two logarithmic height bounds are $`O(R^3)`$ and $`O(R+T^9)=O(R)`$.

**Entropy and distinct sums.** The rational projection preserves the chosen relations and distinctness within lists. The cost of discarding edges sharing a residual denominator prime is $`O(N^{k-1}/R^5)`$. On every surviving edge the minimum valuation at each remaining denominator prime occurs at a single position. Its residual denominator $`r_i`$ must divide the corresponding coefficient, giving primitive coefficients $`b_i`$ after division.

The entropy lower bound in `bdecode:entlower` uses the original height $`h=\max_i r_i|b_i|`$. Using only $`\max_i|b_i|`$ would lose the allowance for recording the individual denominators. For `bdecode:budget` let $`g_i=\gcd_{j\ne i}|b_j|`$ and take $`D_i`$ to be the part of $`|b_i|`$ supported outside the primes of the vector $`(b_j/g_i)_{j\ne i}`$. The stronger divisibility

```math
\prod_i g_i^{\,k-1}D_i\ \mid\ \prod_i |b_i|
```

holds prime by prime. A prime in $`g_i`$ misses $`b_i`$ and divides every other coefficient. When any other position is omitted, the remaining list contains both $`b_i`$ and a multiple of the prime, including when $k=3$. Such a prime is charged by no $`D_j`$. For the remaining primes the assertion follows from $`D_i\mid |b_i|`$. Also $`R^{13(1-\sigma)}=R^{1/30}=o(T)`$ at $`\sigma=1-1/390`$, so the divisor entropy error is small enough.

The ratio bound in `bdecode:mult` applies for **every fixed pair of positions** $x,y$. Both uses have this hypothesis. When one interval carries a positive fraction of the weight, two paths first diverge on an odd step. The ratio of the corresponding anchor coefficient to the initial one cancels all later multipliers. This gives a separation independent of the path length, which is essential before choosing that length. When the weight is spread across intervals, the dilation estimate must hold for the entire set from the lowest scale. In the branch with varying $x$, the weight bound includes $`1/r_x`$, whose sum contributes only $`O(\log N)`$. The constants from the lowest scale must be fixed before the interval spacing. Only then is the number of blocks chosen. Clearing the digit denominators and the power of the base denominator still costs a fixed power of $N$.

**Use in `bsparse:tails`.** The set $Y$ is sparse when any fixed number of integer generators represents only $o(N)$ of its speeds at any fixed polynomial height, uniformly over the generators. In a fixed order on $Y$, retain a hit unless an earlier hit has reduced pair height $`\max(v,y)/\gcd(v,y)\lt N/4`$. Write $`M_Y`$ for the count of retained hits. Put $`m=\lfloor N/8\rfloor`$. A regular prefix of length $r$ excludes nonzero homogeneous relations of height at most $`2m^2`$. Eliminating the added slot between two relations of height at most $m$ thus forces proportionality. Two-term support would give a pair of reduced height below $N/4$, impossible among simultaneously retained hits. For a primitive relation of height $h$, at most $1+2m/h$ Fourier vectors contribute to the majorant integral. The weight of each extension is consequently $`O_r(N^{-r}/h)`$.

Deleting any supported slot leaves $r$ positions with no short relation. At a common time the number of retained completions is at most $`M_Y-r`$ on the contributing event. The divisor $`\max(1,M_Y-r)`$ in the weight cancels that multiplicity even for a deleted prefix slot. If short extensions had positive limiting weight, freeze only the zero-coefficient positions and multiply the remaining weights by $`N^r`$. The resulting $k$ lists meet all three weight hypotheses above. The contradiction uses polynomial sparsity uniformly in the generators. Freezing a nonzero coefficient here would have introduced an external term outside the weighted theorem.

## Comparing avoidance probabilities

**The sparse integral.** For an earlier neighbor with ratio $a/d$ in lowest terms and $`a,d\lt N/4`$, write $`Qyt=k+u/N`$ on a hit. The neighbor hits exactly when $`d\mid k`$ and $`|au|\le d`$. Indeed the integer $`d\ell-ak`$ has absolute value at most $`(a+d)/N\lt 1`$. This test uses the earlier raw hit even when that earlier hit was discarded.

The square of a polynomial whose normalized frequencies have numerator bound $`W^C`$ and denominator bound $`N^D`$ has bounds $`2W^{C+D}`$ and $`N^{2D}`$ for $`W\ge N`$. Thus the regularity margin $`R-2\max(C,D)\to\infty`$ in `bsparse:regular` allows polynomial smoothing at every fixed order. The four weights $`1,F^2,(1+F)^2,(1-F)^2`$ are nonnegative. Exact annihilation of each nonconstant character avoids a loss proportional to the number of frequencies.

For `bsparse:sieve`, conditional on the base event, the comparison model uses an independent time for each retained position and its own original neighbors. The absence probability of all block tests multiplies the relative error. This factor permits summation over disjoint exact tuples of gcd values. The product bound for expanded divisors is $`N^{A_0+2B+6}`$, since $`\sum_{j\ge0}(B+2j+1)2^{-j}=2B+6`$. Repeating the calculation with full offset intervals bounds the missing large-divisor mass under the actual nonnegative weight. The unweighted tail estimate and the moment with weight $`F^2`$ then justify the inversion with **signed** $F$. The limits are taken first in $N$, then in the count cutoff, finally in the degree of the alternating sum.

**The spectral lemma.** For a represented speed $`v_i=\langle a_i,z\rangle/q_i`$ and common multiple $R$ of the denominators, set $`w_i=Ra_i/q_i`$. The free model uses phases $`\langle w_i,\theta\rangle`$ with $`\theta`$ uniform on the torus. The actual model uses $`\theta=zt`$, so it reads $`Rv_i t`$ at uniform $t$. In `base:spectral` the prime-power layers outside the denominator of a row are constant on frequency cosets modulo $`(R/q_i)\mathbb Z^s`$. Distinct such cosets are orthogonal even under a translated row indicator because its spectrum is contained in $`(R/q_i)\mathbb Z^s`$. Within a coset the finite difference bound contributes $`(2/K)^l l!`$ times the product of the layer weights. The sum of these products at order $l$ is at most $1/l!$. The cost of the $l$ operators is at most $`2^l`$, giving a summable geometric error. The subsequent spectral truncation uses the bound $2$ on the weighted Fourier energy in `base:influence`. This allows the final denominator exponent to be chosen before the denominator gap in `bfree:gap`. The agreement of second moments on the actual orbit requires separation also for the **squared** spectrum. For the pairing with a row, each fixed frequency has at most one matching harmonic on the actual circle. The large matching harmonics are covered by the reciprocal harmonic bound.

**Polynomial separation.** After eliminating coordinates, each fraction must be reduced before counting frequent denominator factors. In `bfree:star` an extra divisor $e$ of the integral row changes its denominator $`q_i`$ to $`q_i^*=q_i e/g`$, with $`g=\gcd(e,a_{i1},\ldots,a_{is})`$. The reduced denominator divides the full period $R$ even when $e$ itself does not. For example $R=10$, $`a_i=6`$, $`q_i=5`$ give row $12$. Dividing by $4$ gives row $3$ with $`q_i^*=10`$.

For the conditional projection the relevant gcd is $`d=\gcd(q_i^*,L)`$. Conflict exclusions use $`d_0=\gcd(q_i,L)`$. These may carry different information. With $L=2$ and $`q_i^*/q_i=2`$, denominators $3,6$ both give $d=2$ while $`d_0`$ differs. Both restrictions occur in the proof. After fixing $`d_0`$ the admissible indices form a suffix in increasing order of $`q_i`$. Two applications of Möbius inversion recover the exact restrictions, with at most $`\tau(L)^4`$ terms. This explains the uniformity over tuples and conditioning moduli in `bfree:conditional`.

For the conditional mean square estimate, nonparallel rows are orthogonal after centering. In a parallel class the larger matching frequency is a multiple of the reduced height of the two multipliers. Repeated numerator values cost at most $`x^{1/2}`$ in a range $`[x,2x)`$ because their denominators divide one nonzero scalar bounded using the intermediate height. Summing over the projections and taking a maximum over residues costs $`x^{(s+2)\sigma}`$. The constant in the exponent of the divisor estimate is independent of the choice of the small-denominator exponent $M$, so the initial value $`M_0`$ can be chosen before the spectral numerator bound.

**Return to one common time.** The indicator $S$ excludes an exceptional set of base coordinates of small measure and is a union of polynomially many boxes at each fixed stage. The cutoff $`N^K`$ used for individual tuple comparison applies to **both** sets of retained rows. It controls the signed expansions in absolute value using the scalar height bound. After smoothing, divide the frequency by $`Q=Q_0R`$. The comparison needs only coefficients of polynomial height, since the box frequency contributes $Rk$ before division and a divided row contributes $`Rk_i a_i/(q_i e_i)`$. Regularity eliminates nonzero harmonics on the sparse rows. Separation eliminates the remaining vector. In `bfree:compare-formula` the error $`N^{-4j-10}`$ is small enough for summation over at most $`N^{r+1+l}`$ terms for $`r,l\le j`$.

Allowing arbitrary tuples on the large-denominator side is essential in this comparison. The square of the extension count includes conflicting pairs. Its diagonal uses $`C_i^2=C_i`$. The resulting bound on $`W_r^C`$ under $`S I_l^Y\,dt`$ controls the tails by Cauchy–Schwarz. The first moment and the sparse tail lemma control the exceptional event where the sum of the two counts is large. For the final inversion the absolute integrated remainder is at most $`(\sqrt8)^a/a!+o(1)`$ for order $a$, with a further $`2^a/a!`$ for the exponential series. The spectral leakage, the omitted gap and Cauchy–Schwarz give

```math
 e^{-2}\beta_0\le j^{-1}+\sqrt{G_N(V)+2/j}+o(1).
```

The small exceptional sets in the sparse table are assumed only at fixed orders along the sequence. The argument does not require a uniform rate in those assumptions.

## Actual rows, a fixed exponent and minimality

**Subsequences.** At level $j$ maximize the fraction of representable positions. Write $`m_j`$ for that maximum and $`\alpha_j`$ for the limit at fixed $j$ after diagonal extraction. The selected basis may depend on the term of the sequence. Unimodular elimination followed by reducing all fractions still has bounded exponents at any fixed stage. Choose a larger level $`h_j`$ accommodating all the finitely many thresholds at this stage. Taking the term far enough out gives

```math
 0\le m_{h_j}-m_j\le \alpha_{h_j}-\alpha_j+2/j=o(1).
```

The last step follows because the $`\alpha_j`$ are bounded and nondecreasing. One can append any fixed list of generators. A forbidden relation on an $`r`$-tuple is solved for one nonzero slot using the other $r-1$ entries and the current basis. The same enlarged basis covers every completion of the fixed entries. There are only $o(N)$ such completions, hence $`o(N^r)`$ exceptional tuples for fixed $r$. This proves both the sparsity and regularity needed in the two transfers.

**A single line and a common denominator.** On a free line orient its primitive integer vector $u$ so that $`\langle u,z\rangle\gt 0`$. Each integral numerator on this line is $`c_i u`$, with $`c_i`$ bounded by the numerator height. Uniformity of $`\langle u,\theta\rangle`$ and a common rational rescaling identify free avoidance on this line with avoidance of the original selected speeds. No assertion about unselected speeds is needed.

I checked the inequality in `base:columns` with prime powers that overlap the frequent part of the period. Let $Q$ be the least common multiple of the reduced $`q_i`$ on the line. For each prime include in $`Q_0`$ its highest power dividing at least $`\zeta N`$ of the $`q_i`$, or no power if none qualifies. Then $`\zeta N\log Q_0\le\sum_i\log q_i`$. Remove $`Q_0`$ by setting $`r_i=q_i/\gcd(q_i,Q_0)`$ and $`u_i=c_iQ_0/\gcd(q_i,Q_0)`$. Then $`r_i`$ divides $`R=Q/Q_0`$ and $`\gcd(u_i,r_i)=1`$. For $t$ uniform on $`[0,1)`$ and $L$ independent uniform modulo $R$, the phase is $`u_i(t+L)/r_i`$. For fixed $t$, each candidate $`m_i`$ satisfies

```math
 |u_i t-m_i|\le r_i/N,\qquad u_i L\equiv -m_i\pmod{r_i}.
```

Conditioning on a candidate replaces low digits of a shared prime component. A compatible true congruence remains true. Consequently the **increase** in avoidance when making this reading private is bounded by products of probabilities for conflicting candidate pairs. To bound their integral, let $D$ contain the complete prime-power components read separately by the pair, including any previous replacement at another prime. Write $`B=R/D`$, $`L_i=K+BZ_i`$, and $`h_i=\gcd(r_i,B)`$. The shared congruences make $`(m_i+u_iK)/h_i`$ integral. With $`\tau=(t+K)/B`$, the two remaining independent probabilities contribute the factor $`1/((r_i/h_i)(r_j/h_j))`$.

Conflict rules out equal centers since the numerators are units at the prime being split. For coprime positive integers $u,v$ and widths $a,b$, the number of possible nonzero determinants $vk-ul$ is at most $2(va+ub)$. For each determinant the sum of lengths in one period is at most $`2\min(a/u,b/v)`$. Their product is at most $8ab$. Dividing a common gcd out of $u,v$ uses whole periods and preserves this bound. This calculation counts multiple candidates even for widths larger than one. The independent probabilities above reduce the integrated cost to $`8/N^2`$ per pair. There are fewer than $`\zeta N`$ readers of each remaining prime. The conditional individual probabilities after replacement are at most $3/4$ when $`N\ge8`$. Jensen's inequality and $`\log(1-w)\ge-2w`$ on that interval yield

```math
 G_N(A_0)e^{-4/G_N(A_0)}\le G_N(A)+8\zeta
```

with continuous extension at zero. Using $`\zeta=1/j`$ preserves vanishing avoidance and costs at most $`N^{j^2}`$ in this part of the height.

**Absolute exponents.** For each fixed stage, $`\mathcal W^{B_j}N^{j^2}\le\mathcal U`$ eventually, where $`\log\mathcal W=\log(2N)\log(2+\log(2N))`$ and $`\log\mathcal U=\log(2N)(\log\log(3N))^2`$. A subsequence on which the minimum avoidance over subsets with height at most $`\mathcal U`$ stays positive would contradict the first transfer. Divide such a near-covering subset by its gcd before using the second transfer. If no absolute majority exponent worked, one could choose inputs with $`G_N\lt 1/k`$ failing the majority at exponent $`k\to\infty`$. At stage $j$ take $`k\ge B_j+j^2`$. The single-line extraction then contradicts that failure by the strict mass bound. This gives a fixed $`C_0`$ for the majority. At this point that majority alone need not be a near cover.

**Two cuts.** Keep the same set $Z$ of at least $`(1/2+\eta)N`$ multiples of $D$ up to $`DN^{C_0}`$. Thus $`1-2|B|/N\ge2\eta`$ for either discarded upper group. Among $j$ disjoint intervals of ratio $`N^{1/j}`$ above $`DN^{C_0}`$, one contains at most $N/j$ speeds. Removing it increases avoidance by at most $2/j$. The Fejér order at the lower maximum $M$ is $`\lceil MN^{1+1/(2j)}\rceil`$. Each retained nonzero frequency has only $`N^{o(1)}`$ contributing short harmonics because $`\max V\le\mathcal U`$. This intermediate normalization is essential.

In the denominator cut let $`q_D(v)=D/\gcd(D,v)`$. Among the $j$ gaps $`(m,m^{100j}]`$ with $`m=N^{(100j)^{i-j}}`$ for $`0\le i\lt j`$, choose one containing at most $N/j$ denominators, counting multiplicity. Thus $`m=N^a`$ with $`0\lt a\le1/(100j)`$ for each of the finitely many choices at fixed $j$. Put $`r=m^j`$. The projection $P$ of the lower-group avoidance indicator $f$ onto $`d_D(h)\le r`$ has $`\|P-f\|_2^2\le2/j`$ by the layer estimate. The bounded nonnegative function $`g=|P|^2`$ has $`\|g\|_2\le r^2`$ and spectrum in $`d_D(h)\le r^2`$. Its $`L^1`$ error is used against a **bounded union indicator** before passing to the hit count.

For each upper-group speed, $`d_D(kv)=q_D(v)/\gcd(q_D(v),k)`$ forces a divisor $`s\gt m^{98j}`$ of $k$ in the projected spectrum. The sum of $`\min(N^{-2},k^{-2})`$ over nonzero multiples of $s$ is $O(1/(Ns))$, including $`s\gt N`$. The cost of harmonics above $`N^6`$ is $`O(N^{-2})`$ in total $`L^2`$ norm. Hence the projected error after pairing with $g$ is at most a constant times

```math
 r^2\bigl(N^{-2}+N^{o(1)}m^{-49j}\bigr)=o(1).
```

A last application of `base:columns` leaves $Z$ intact and bounds the height by $`N^{C_0+1}m^{j+1}\le N^{C_0+2}`$. Minimize avoidance over all such subsets containing $Z$ at the **same** exponent $`C_0+2`$. Its upper bound after applying $`x\mapsto xe^{-4/x}`$ tends to zero by taking the sequence limit first and $`j\to\infty`$ second. Scaling back restores a subset of the original table.

**Minimality and scope.** Take the infimum of limiting size ratios over further near-covering subsets on subsequences. A diagonal choice with size error and avoidance at most $1/j$ attains this infimum. Failure of the deletion bound at any one fixed $`\delta\gt 0`$ would give a further near cover whose limiting ratio drops by at least $`\delta`$. Every nonempty subset preserves the height upper bound. Each surviving ratio $`\max(v,w)/\gcd(v,w)`$ is unchanged by common division, so the count of ordered distinct pairs below any fixed cutoff $`N^b`$ cannot increase. A prescribed half of the original table need not survive this procedure.

For example $`V=\{1,\ldots,N-1\}`$ has $`G_N(V)=0`$ and attains equality at $`t=1/N`$. The upper bound $`1/N`$ follows by placing the $N$ points $`0,t,\ldots,(N-1)t`$ on the circle and taking a smallest circular gap. Removing the largest speed leaves avoidance at most $`2/N`$ by the union bound, while $t=1/(N-1)$ then gives strict avoidance for $`N\ge3`$. This illustrates the distinction between a near cover and a pointwise counterexample. This audit does not certify the later algebraic pair-height argument, any effective value for $C$, a linear height bound or the general conjecture.

## Exact finite checks

Run `python -B check_foundations.py` in the directory containing the script. The program uses Python 3.10 or later and the standard library. Its SHA-256 is `a7bda91b8d202a74d25b203b29079457348d65ab91c4c2dc9f22406ea3954538`. All checks passed with integer and rational arithmetic.

| Test | Domain | Result |
|---|---|---|
| Prime budget | Primitive positive tuples with length and maximum allowed entry $(3,19),(4,11),(5,7)$. Signs do not affect divisibility. | 36,355 tuples |
| Retention and Möbius expansion | $N=13,20,29$, $`1\le y\le60`$, all earlier neighbors chosen as $`y\lt v\le100`$ with reduced height below $N/4$. Every residue modulo $y$, every interval endpoint and one interior point per cell. | 84,426 cases |
| Conditional residue projection | $`2\le R\le24`$, $`q\gt 1`$ dividing $R$, reduced two-coordinate numerators from $`[-3,3]^2`$, all divisors of the integral row and all conditioning moduli $`L\mid R`$. | 28,224 laws, including 3,472 where the row divisor does not divide $R$ |
| Scalar frequency projection | $`1\le D\le50`$, all integer cutoffs through $D$ and all frequency residues. Also all pairs of residues in the harmonic and difference identities. | 42,925 individual symbols |
| Prime resampling | Distinct reduced ratios with numerators 1 through 4 and denominators 2 through 18, each common prime, with no previous split or one other prime of the second row, $N=8,11,17$. Exact time integration of candidate overlaps. | 2,082 cases, 642 with a previous split. Largest observed conflict cost times $`N^2`$ was $64/17$. |

These finite checks target the stated identities and the two-row resampling cost. They give no asymptotic error rate, no conclusion about optimal constants and no formal proof of the reduction.
