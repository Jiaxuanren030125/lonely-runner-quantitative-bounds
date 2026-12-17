# Mathematical audit of the comparison with one direction

**Finding.** I found no gap in the deduction of the comparison theorem in Part I, including the passage from a translated progression to a centered one. I checked the uses of the theorem in the return to actual speeds and in the decomposition by additive energy. The review covers these implications and the inputs from Appendices A and B. The later estimates for weighted triples and rational points require separate verification.

In this part, $n$ counts the rows of a list, including repetitions. Each row $`a_i`$ is a nonzero integer vector, $z$ is Haar on the appropriate torus, and a hit is $`\|a_i z\|\le r_i`$. Rows start at zero. Write $p$ for avoidance by the entire list and $`p_D`$ for avoidance by the rows in an unoriented direction $D$. The claim in `direction:comparison` is

```math
c\min_D p_D \le p\le \min_D p_D
```

for $`0\le r_i\le 1/n`$, all large $n$, and an absolute $`c\gt 0`$ independent of the dimension, the direction multiplicities, the sizes of the entries and common factors. The comparison allows opposite signs. The arguments using common centers require homogeneous hits.

## 1. Two ways the comparison could fail

Write $`\lambda_D=1-p_D`$, $`\lambda=\sum_D\lambda_D`$, $`a=\max_D\lambda_D`$. For $`a\gt \lambda/2`$, conditional on avoiding the largest class, each other direction still has its ordinary hit probability. This gives $`(1-a)(1-\lambda+a)`$ as a lower bound, also valid for $a=1$. For $`a\le\lambda/2`$, `direction:area` gives $`(1-\lambda/2)^2`$. I checked the weighted minimization in the latter case. For $`\rho=\lambda/2\in(0,1)`$ the normalized widths sum to two, with at most one in any direction. Cauchy–Binet applied to the largest logarithmic weight and the largest outside that direction bounds the regularized objective below. The one-sided derivative gives the required lower leverage bounds. Reoptimizing after changing one rounding integer gives strict rounding for each output. Two outputs differing by an integer vector therefore have inputs differing by that vector. The area factor is $`(1-\rho)^2`$, including when a direction has several component intervals.

If some class contains at least $`\alpha n`$ rows, first enlarge all radii to $1/n$. Fewer than $`\alpha n/2`$ distinct absolute multipliers in the class cost at least $`\alpha`$ in excess hit length. Otherwise, for the $`k\ge\alpha n/2`$ distinct multipliers, Appendix A, `appendixA:thm:main`, gives a fixed positive deficit at phase radius $`\alpha/(2k)\le1/n`$. The parameter of that theorem is the **full width** $`\alpha`$. Adding rows and increasing radii preserves the lower bound for the excess. Hence $`\lambda\le2-\delta`$ for a fixed $`\delta\gt 0`$ at the enlarged radii, and this upper bound persists at the requested radii. The two area estimates give respectively $`(\delta/2)\min_D p_D`$ and $`\delta^2/4`$.

For small direction classes the issue is whether a sequence can have both $`p\to0`$ and $`m_*/n\to0`$, where $`m_*`$ is the largest class size. One may enlarge the radii to $1/n$. The area estimate forces the within-direction excess $`\mathcal L_1=2-\lambda`$ to be at most $`2\sqrt p`$ eventually. Thus removing extra identical rows costs only $o(n)$ positions. Enlarging the radii once more to the reciprocal of the new list size preserves vanishing avoidance. For the resulting distinct list, Appendix B, `appendixB:th:inverse`, applies with zero deletions once $`p,m_*/n\le10^{-5}`$. Its energy is on the original integer rows, with ordered quadruples. The proof in Appendix B uses at most one selected hit per direction and weight $1/(X-2)$ per central triple when $`X\ge3`$ directions hit. Each fixed pair has at most $X-2$ completions. This verifies the pointwise capacity needed for the coefficient tail and avoids a multiplicity factor in the energy estimate.

## 2. Real lengths, directions and the displacement estimate

The projection argument in `direction:projection` uses two different kinds of independence. Nonparallel rows have independent phases. For parallel rows the retained arcs have distinct centers. On the primitive circle, the difference of two independent averaging times induces a triangular displacement, or zero displacement. The convolution of the two interval indicators with that law is even and decreases on the positive half-line. Summation away from the origin on the difference grid therefore bounds the integrated product by $`4/n^2`$. This remains valid for long projections.

If a limiting projection law has mass $`\sigma\in[1/2,1)`$ at zero, let $E$ be avoidance of the slow rows and $`X_F`$ the number of fast hits. The area estimate gives $`\Pr(E)\ge(1-\sigma)^2-o(1)`$. The variance estimate for time averages gives $`\mathbb E[\mathbf1_E X_F]=2(1-\sigma)\Pr(E)+o(1)`$. This rules out $`\sigma\gt 1/2`$. At $`\sigma=1/2`$ the precise identity is

```math
\mathbb E[\mathbf1_E(X_F-1)_+]
=\mathbb E[\mathbf1_E X_F]-(\Pr(E)-p)=o(1).
```

Rescaling the projection excludes mass at infinity, first by two separated cutoffs and, for mass exactly one half, by a median of the fast rows. On an event of positive limiting probability a unique fast hit has projection in a fixed compact interval away from zero. Sample once on each side of its exit with independent offsets uniform on $`[\epsilon,2\epsilon]`$. The conditional density bound permits the use of the fixed-time error estimates even though the exit depends on the base point. A new parallel hit forces excess at radius $2/n$. For a nonparallel hit, enlarge the event selecting the first row to just that row's hit before using independence. The resulting upper bound is $`16n^{-1}\sum_j\min(1,\epsilon t_j)`$, tending to zero in the indicated order of limits. This excludes equality.

In `direction:real` balancing the angles and fixing the upper quartile of lengths now exclude escape to infinity and atoms of mass at least one half in the limiting angular law. A positive mass at zero would leave a shorter list whose angular measure can be adjusted to give a strict matrix inequality. The gap between the two length scales makes the slow-row enlargement negligible. The variance of each enlarged matrix entry is bounded by a constant times $`\sum_{i\in F} h_i^{-1}+\sum_Dm_D^2=o(n^2)`$, since $`nh_i\to\infty`$ uniformly on the fast rows. This estimate uses the actual varying half-widths and counts translates with multiplicity.

I checked `direction:potential` also with a weight on the base points. The penalized minimum lies at distance less than $`A\tau`$. Its derivative cannot have a downward jump there. If a hit remains, move toward its assigned center by $`l=2/(nL_i)`$. At distance $`d_i/L_i`$ the derivative drops by $`4/L_i`$. The increment is at most

```math
(1-\eta)nl^2-\frac4{L_i}(l-d_i/L_i)
\le -\frac{4\eta}{nL_i^2}
```

even for $`d_i=1/n`$. The reverse map from safe outputs to base points has determinant bounded above by $`(1+1/\eta)^2`$ on its smooth pieces. Its images cover the base set, and images of the finitely many edges are null. Counting overlaps in the image gives the correct direction of the weighted area inequality. Real matrices here act on local displacements only.

## 3. Which frequency estimates can be used

The additive extraction in `direction:box` starts with a dense graph of popular differences. Common neighbors give a large subset with bounded doubling. The cyclic model preserves equalities of eight-term sums, enough both for a well-defined inverse on the doubled difference set and for the walk inside the parameter box. If a bounded normalized relation persists, projecting off its primitive generator leaves a lattice of covolume $`\gg1/n`$. A bounded-rank basis gives a new parameter box of volume $O(n)$, retaining the original rows. Repeating drops the rank or gives eventual injectivity on every fixed dilate. Bounded half-lengths can be fixed. For a positive proportion window, counting on each coordinate fiber in the real normalization gives $`N_\nu|p_\nu T_n|\ll1`$.

Write $`P(u)=\sum u_\nu p_\nu`$ and $`u^\flat=(u_\nu/N_\nu)_\nu`$. Central sparsity, `dcenter:s1`, excludes a positive proportion with $`m a_i=P(u)`$ at bounded multiplier and normalized length. Pair sparsity, `dcenter:s2`, excludes a positive proportion of ordered pairs with $`m a_i+m'a_j=P(u)`$ at bounded data and both coefficients nonzero. They have different roles.

* The single-frequency estimate `dcenter:one` removes only the lines from the basis axes of a nested chain of relation spaces. There are boundedly many such spaces. In a band with $`J\asymp t/K`$ the reduced numerator coordinates are all divisible by $t$, a divisor of $q$. Outside the axes at least two coordinates are nonzero. The two divisibilities yield a summable $`t^{-2}`$ bound. For small $`q\asymp\gamma n`$, the sharper coordinate bound $`O(JP_\nu)`$ saves $`J^2`$ in two places. Combined with the divisor moment estimate this makes the small-$`\gamma`$ tail summable. This step is needed for the weight tail.
* In the one-dimensional part of `dcenter:two`, two different primitive directions for the same pair can occur at different denominators. Solving their equations in the larger quotient gives one fixed numerator minor $`\Delta_*`$ for that pair and band. For every occurring direction, $t$ divides both $`m r_1\Delta_*`$ and $`m r_2\Delta_*`$. Coprimality gives $`t\mid\Delta_*`$. For a one-coordinate combination, the actual double hit outside the short denominator exception gives the bound on $`\gcd(b,m')`$. The spacing estimate then counts complementary divisors without a second nonzero coordinate.
* In the two-dimensional part write $`H^+=H+\mathbb Z^2`$ and let $`s\mid t`$ be the invariant factors of $`H^+/\mathbb Z^2`$. The inclusion $`s^{-1}\mathbb Z^2\subset H^+`$ gives numerator divisibility by $s$ via a matrix congruent to the identity modulo $s$. The integral graph condition gives $t$ dividing all numerator minors. The same argument applies to the column of actual near-integer constraints. In a two-column plane the final congruence gives $`q/h\mid\det X`$ with $`h=\gcd(q,A(e_1),A(w))`$. This uses both coordinates together, allowing either to be a nonunit. The bound on the complementary divisor is charged once to the original minor.
* For large bands the resulting exceptional fractions and normalized counts sum geometrically. For bounded bands, sparsity handles the first version. In the sieved version there are at least three growing side lengths. Conditioning on a nonzero third column, the two independent full-box choices have probabilities $O(1/u)$ each of a nonzero determinant divisible by $u$. This gives the common-divisor tail after separating the content of the third column. The full box is used for the upper bound even when actual rows form a dependent subset.

In `dcenter:sampling`, central sparsity suffices for a union upper bound $`2|U|/n+o(1)`$. The deviation bound also uses pair sparsity and $`\mathcal L_1=o(1)`$. Its second-moment calculation first removes large weights, repeated centers and exceptional parameters. A surviving pair must admit an actual double hit before the polynomial majorant is integrated on the whole torus. The deletions introduce no new Fourier terms in that integral. Axis rows are restored in probability.

## 4. The remainder and the centering implication

The quantifiers in `dcenter:remainder` are important for the rank-two sieve. Let the input remainder $`B_0`$ satisfy central sparsity and $`|B_0|\le(1-\alpha_1)n`$. At step $j$ remove a window of parameter $j$ capturing a maximum number of its remaining rows. On one subsequence the removed fractions have limits $`\sigma_j`$ with $`\sum_j\sigma_j\le1`$. Taking the number of steps to infinity slowly controls the sum of the absolute errors. For fixed $H$, the upper limiting fraction of the final remainder $B$ in any window of parameter $H$ is at most $`\sigma_j`$ for every $`j\ge H`$, hence zero. Fixing $i,m,m'$ in the pair relation places all possible partner indices in one translated window after a sign change. This supplies pair sparsity on $B$. Finitely many windows with positive limiting mass account for all removals up to an arbitrarily small fraction of the list.

The limiting angular measure of $B$ is dominated by that of the full list and has mass below one. Adjusting the angles gives a fixed $`\eta\gt 0`$ and the bound $`2\sum_{i\in B}E_i/n\preceq(1-4\eta)I`$. Put

```math
P_*=2^{-r-1}(1+1/\eta)^{-2},\qquad 0\lt \xi\lt P_*/16 .
```

Truncate the length tails at a cost of at most $`\xi n`$ rows, then rescale to $`1\le L_i\le C_0`$ on the retained set $F$, keeping $`N_\nu|p_\nu T_n|\le C_0`$. For fixed displacement and angular nets, use $`\tau=S/n`$. The scalar tests have mean at most $`1-3\eta`$ and diagonal bound $`2(1+b)/S`$. Choose $S$ after the nets. Under the sampling weight for the half-size box, all tests pass with probability at least $1/2$ eventually. The norm bound follows from

```math
\frac{1-5\eta/2}{1-\eta/4}\le 1-2\eta .
```

For $`q\in[cn,2cn]`$ the change in sampling phase under any tested displacement is at most $`4cASC_0/N_\nu`$. Choose $`4cASC_0\le\delta/2`$. The half-box weight is then bounded by the full weight at the displaced point. Their mean ratio tends to $`2^{-r}`$. The weighted area inequality proves avoidance of $F$ with lower limit at least $`P_*`$ under the full weight.

Each fixed removed window of positive limiting mass has a translate $v$ with no bounded representation $l v=P(w)$ eventually. Otherwise all its captured rows satisfy $`lm a_i=P(w+lu)`$, contradicting central sparsity on $`B_0`$. A hit in this window forces

```math
\|qvz\|\le 2cH+\sqrt r\,H\delta .
```

The finite Fourier approximation in the Haar variable $qz$ has only the constant term for all large $n$ at each fixed cutoff, by the absence of these representations and eventual injectivity. Dividing by the sampling probability and then increasing the cutoff costs at most $`4cH+2\sqrt r\,H\delta`$ in the upper limit. First retain finitely many removed windows up to $`\xi n`$ rows. Choose $`\delta`$ and then $c$ small enough that their total cost is below $`P_*/4`$. The union bound from central sparsity handles the two discarded groups of combined size at most $`2\xi n`$. Thus $`p_0=P_*/2`$ works.

The entire selection, the positive constant and the permitted ranges of $`\delta,c`$ are independent of the fixed integer $M$ in $`M\mid q`$. In the frequency estimates the substitution $`q=MQ`$ changes the steps to $`Mp_\nu`$ and the denominator parameter to $`c/M`$. Sparsity persists for **each fixed** $M$. The factor $M$ cancels in the displacement estimate. No convergence rate uniform in a growing $M$ follows.

For `dcenter:centered`, failure of the conclusion on every subsequence gives central sparsity on the full list by finiteness of the permitted multipliers at every fixed cutoff. Set aside the original positive proportion window and apply the remainder result to its complement with $M=1$. The translate estimate just proved now applies to the set-aside window itself. Its hit probability can be made less than $`p_0/2`$. Uniform integrability of $W$ and $`\liminf\mathbb EW\gt 0`$ contradict vanishing Haar avoidance. The centered window forces two independent steps because the largest direction class has size $o(n)$.

## 5. The two rank cases

**Rank two.** In `dtwo:main`, lift separately for a row $a=(k/b)P(w)$ to the torus modulo $b$. The numerator vector is uniform modulo $bq$ there. The event excluding the zero vector at primes dividing $M$ is unchanged by the lift. With $`g=\gcd(k,q)`$, the nonzero levels contribute at most $2/n$ by the right-endpoint sum for an even decreasing convolution. At level zero, a prime dividing $M$ and not $k$ forces a nonzero complementary coordinate. The resulting product is an upper bound and can be strict. For example, $q=12$, $M=6$, $b=5$, $k=2$, $w=(1,-1)$ give a joint congruence and sieve probability $1/90$, against the bound $1/45$, before imposing the real interval. The first coordinate in the unimodular basis must be $0$ or $30$ modulo $60$ and the second must be coprime to $6$.

Keeping one row per primitive direction in the slowly growing central set loses $o(n)$ rows by the bounded-ratio estimate. The complement satisfies central sparsity by summing $`O_J(n/s^2)`$ for large multipliers and counting the axes separately. The reciprocal-length tail on this central set is uniformly small by the two-coordinate grid count. The choice order is $`p_0`$, a first cutoff, the box width and denominator parameter, a second cutoff for the reciprocal-length tail, and finally the squarefree $M$. The four error terms cost less than $`p_0/8`$ each in the upper limit.

**Rank at least three.** In `dlift:lift`, the residue average keeps all frequencies divisible by $q$. It need not be the conditional mean on a fiber $qz=w$. For instance a row $(q,0)$ has constant phase on that fiber. The comparison for the mixed moment appends the other row as a step of side parameter one only to count frequencies outside $`q\mathbb Z`$. The uniform short-relation lower bound survives this operation. For the large-weight loss the two independent label directions give two integral pairings on differences of sampled points. In small pieces both pairings vanish, giving the covering bound $`O(H^2 u^{1-r})`$. With $`B=1+\log L`$, $`H=B^8`$ and $`u=B^{-20}`$, the terms $`H^2u`$ and $`H^{-1/2}`$ both equal $`B^{-4}`$. They absorb the cost $`\rho_L^{-1}=O(B^3)`$ of the sieve.

For `dprofiles:exclusion`, the same central measure $`\rho`$ works at every rational scale. First truncate to finitely many layers and multipliers $`l\le K`$. Remove rows with a parallel partner of ratio height at most $K$. The remaining central labels $`lc_i`$ are distinct. The residue condition places them in $`D\mathbb Z^r`$, and the grid count cancels the factor $`D^r`$. Increasing the truncations proves a common density bound. In the phase law a common finite lift gives the same character for all layers. For the sparse remainder the nonzero Fourier modes vanish in mean square because a match fixes the partner in one bounded translated window.

For the slices the average over the $`s_D(\zeta)`$ allowed phases gives an integrable majorant proportional to $`1+1/(s_D(\zeta)|x|)`$. The factor $`s_D`$ matters. For almost every $`\beta`$, $`B(\beta^\perp)=\mathrm{im} B`$ since $`r\ge3`$. If $B$ has rank one, first reveal the character on the rational subspace whose translations lie on that line. Each translation outside it retains an individually uniform phase. This gives positive probability of both total mass below one and every angular atom below one half whenever there is a central projection deficit.

The density contradiction in `dinversion:exclusion` follows by first averaging the Fourier series over the character extensions. Summing over the finite characters gives $`0\le L_{F_D}(\psi)\le L_{F_{hD}}(\psi)`$ for nonnegative even tests away from zero. The cutoff difference tested against $`1\pm\cos`$ gives continuous representatives maximal at zero after symmetrization. Dilation sandwiches $`F_{j!D}(x)`$ between $`F_{i!D}(i!x/j!)`$ and $`F_{j!D}(0)`$ for $`j\ge i`$. This gives a constant pointwise limit and zero pairing on the specified tests. Finite Möbius inversion then recovers integrable constant densities, necessarily zero.

Finally the arc transfer takes $`n\to\infty`$, then the sieve cutoff $`L\to\infty`$, then $`R\to\infty`$, and finally $`\epsilon\downarrow0`$. The diagonal error has the additional bounded factor $`\mathbf1_{\{l\ge1/S\}}/(Sl)`$ with $`S=\epsilon R`$, tending to zero at each $`l\gt 0`$ for fixed $`\epsilon`$. Long lengths are removed at fixed $`\epsilon,R`$ with a first moment bound independent of the upper cutoff. The good event involves only the base point, so uniform integrability at the chosen fixed parameters transfers its positive probability to Haar measure. The displacement estimate then excludes a deficit. This contradicts the finite-character result because the initial central mass is positive.

## 6. Consequences for the original speeds

The plane argument excludes a vanishing sequence and hence gives absolute constants for `direction:diffuse`. For each finite list in higher dimension, integer two-column maps can preserve all nonparallel pairs and avoid successively larger finite sets of dual characters. The induced measures converge weakly to Haar measure. The avoidance boundary is null, so the planar constants carry over without dimension dependence.

In `base:line`, the free model has $`n'\ge(1-o(1))N/2`$ rows by the union bound and $`1/N\le1/n'`$. Hence some represented direction has avoidance tending to zero. Its scalar multipliers are one common positive rational multiple of the corresponding original speeds. Clearing denominators preserves the full joint law. In `boxes:direction`, the identity $`Qy=k_yw_D`$ puts each direction inside the progression of step $`w_D/\gcd(w_D,Q)`$ and length at most $`K_jN`$. For fixed $j$ and $`b\gt 1`$ all ordered distinct pairs in one class eventually have reduced height strictly below $`N^b`$. Thus $`P_b=o(N^2)`$ gives a maximum class size $`o_j(N)`$. The area estimate applies also to the smaller row-dependent widths.

These deductions keep the denominator $N$ fixed on subsets. They concern the measure of strict avoidance. A zero value of that measure is compatible with attaining the closed distance threshold in the Lonely Runner Conjecture.
