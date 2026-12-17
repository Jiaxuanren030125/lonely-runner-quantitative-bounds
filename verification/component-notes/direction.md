# Proof audit of the comparison with a single direction

**Finding.** The comparison in the revised six sections follows from two results in the version 1.1 report and the arguments specified below. The subtable lemma and the proof of centering are essential. They are included in the revised text. This is an internal mathematical review. The reconstruction of those two arguments was part of the review, so they still merit an independent reading. The constants obtained by subsequence contradiction are qualitative.

## Claim under review

Let $`a_i`$ be a list of $n$ nonzero integer rows in dimension $d$, let $z$ be Haar on the $`d`$-torus and let $`0\le r_i\le1/n`$. A hit is the **closed** event $`\|a_i z\|\le r_i`$. Write $p$ for the probability of avoiding all hits and $`p_D`$ for the same probability restricted to one represented unoriented direction. For absolute $`c\gt 0`$ and sufficiently large $n$, uniformly in $d$, the claim is

```math
c\min_D p_D\le p\le\min_D p_D .
```

The comparison allows repeats, opposite signs, arbitrary common factors and unrestricted sizes. The strips have a common origin. For a single direction the comparison is immediate and yields no positive scalar avoidance bound. In particular, it does not imply the lonely runner conjecture.

## The two earlier inputs

The source is J. Ren, [*Quantitative Bounds and Local Spectra for the Lonely Runner Problem*, version 1.1](https://github.com/Jiaxuanren030125/lonely-runner-quantitative-bounds/releases/tag/v1.1), commit `1e0dd558a77ad718ff046ba786ff756b3c0e71a8`. The [tagged checksums](https://raw.githubusercontent.com/Jiaxuanren030125/lonely-runner-quantitative-bounds/v1.1/SHA256SUMS.txt) agree with the combined TeX and PDF examined. The page numbers below count PDF pages from one and include the printed study numbers.

| Input | Source and assumptions | Application |
| --- | --- | --- |
| S4, *Overlap of homogeneous Bohr sets at small scales*, Theorem 1.1 | S4-1, PDF 238. The lower bound occupies §§2–5, PDF 239–245. There are $`k\ge2`$ distinct positive integer dilations. The full width is $x/k$ with $`0\lt x\le1`$. | In a class with at least $`\alpha n`$ rows, either repeated absolute multipliers already cost at least $`\alpha`$ at full radius, or $`k\ge\alpha n/2`$ distinct multipliers remain. Take $`x=\alpha\in(0,1)`$, giving radius $`\alpha/(2k)\le1/n`$. The resulting deficit has a fixed positive lower bound. |
| S5, *Large coefficients in central triples of integer characters*, Theorem 1.3 | S5-1–2, PDF 247–248. The proof in §6 is on PDF 259–261. The list has $`n\ge5`$ distinct nonzero integral rows, at most $`10^{-5}n`$ on any line, with avoidance at most $`10^{-5}`$ at radius $1/n$. | For a sequence of distinct planar rows with $`m_*/n,p\to0`$, both smallness conditions eventually hold. Use the allowed deletion size zero. The output counts **ordered** solutions of $a+b=c+d$ among the original rows, including repetitions, and gives a lower bound $`\gamma n^3`$. |

The S4 deficit is the expected excess above one hit. It is monotone under adding rows or enlarging radii. For the comparison, apply it at full radius first. Shrinking to the requested radii then decreases the sum of direction union widths. The proof needs neither the S4 upper bound nor its sharp dependence on $x$. In the S4 lower bound the comparison of congruence classes keeps each modulus fixed. At a prime power the classes in a fiber are nested or disjoint. Multiplying prescribed residues preserves inclusions, so the union cannot grow. This step includes common centers. The later matching uses disjoint **pairs of vertices**, so at multiplicity $k$ the intersections charged are at most $`\lfloor k/2\rfloor\le(k-1)_+`$.

S5 uses its Theorem 1.1 and Corollary 1.2 on the same probability space as the original rows. For the inverse step choose one hit per direction. If $`X\ge3`$ directions hit, give each central triple of selected rows weight $1/(X-2)$, otherwise give weight zero. Each pair then carries weight at most one at each point. Writing $W$ for the sum, $r$ for two minus total direction width and $`\kappa=\sum_D(m_D/n)^2`$, the estimate is

```math
\tfrac14\le18p+8r-6r^2+24\kappa+36\mathbb E W .
```

Here $`r\le2\sqrt p`$ and $`\kappa\le10^{-5}`$ imply $`\mathbb E W\gt 1/200`$. The constant $1/4$ uses a translation under which the number of directions that change hit status has mean $1/2$ and second factorial moment at most $1/4$. With probability at least $1/4$ just one changes. At least one of the before and after counts then lies outside $`\{1,4\}`$. The large-coefficient tail in S5 can therefore be removed at a fixed cutoff while keeping positive expected weight. For each remaining signed coefficient triple, Hölder with exponents $2,4,4$ bounds the number of solutions by $`n^{1/2}E_+(V)^{1/2}`$. Since each original pair hits with probability $`4/n^2`$ in distinct directions, this forces the stated energy. The large-coefficient estimate itself is an earlier proof dependency, including S5 §§2–5 and Appendix A. No numerical value for $`\gamma`$ is assumed.

The area argument from S5 Lemma 6.1, S5-14, PDF 260, is proved again in the comparison section. Its minimization method adapts Alon, Bucić and Davies, [*Hadwiger–Nelson Problem for Typical Norms*, v1, §2.3, pp. 7–9](https://arxiv.org/pdf/2609.36220v1). The area estimate uses a penalty depending on the base point and proves injectivity of the minimizing map modulo the integer lattice.

### Checks inside the earlier proofs

For S4 the alternative to the sieve is at least $`n^2/32`$ unordered pairs of reduced height below $`A_0sn`$, where $`s=\lceil2/x\rceil`$. Removing the endpoints of fewer than $n/256$ matched pairs loses fewer than $`n^2/128`$ pairs, leaving more than $`n^2/64`$. For a maximal matching at height $`T=\exp(C_3s)`$ the remaining vertices have all pair heights greater than $T$. In the graph inequality (G) the selected size is comparable to $n$. In the branch $`\log n\ge1/x`$, the two extra factors tend to zero for fixed $`C_3`$ as $`x\downarrow0`$. Thus the upper bound on $`\log T`$ is a fixed multiple of $`A_0s`$ independent of $`C_3`$. This is the order of choices needed to force a large matching. The smaller-$`n`$ branch already has the pair-intersection estimate $`x^2/(4n)`$.

Three features of the proof of the S5 large-coefficient bound matter when using it with many parallel rows.

1. In §2 the substitutions keep each original position. The rational coordinates encode $`d_i a_i`$, so repeated values at different positions need a multiplicity allowance. In a block with $`D=\max d_i`$ the bound is $D$ since for each fixed multiplier the original rows are distinct. The coordinate volume contains the reciprocal factor $`n/D`$. The additive input of Appendix A supplies a progression with rank polynomial in the logarithm of the doubling bound.
2. The pair probability space in §§3–4 is the original one. For example, fix the two independent rows $`a_j,a_k`$ and the direction of the third. A common divisor $f$ of the possible original third coefficients imposes one congruence on the pair's nearest integers. The ratio of the other coefficients is fixed in lowest terms and the common multiplier is coprime to $f$. The congruence defines a surjective character on the finite pair fiber. Its probability $1/f$ bounds the total normalized weight by the pointwise pair constraint. Summing $1/f$ separately for each row on that line would lose the required uniformity. In the enumeration of §4 the three-large-role exponent sums are $`2\rho+\tau=1-7\gamma/4`$ and $`2\sigma+\rho=1-15\gamma/8`$. The two-large-role sum is $`\rho+\tau=1-15\gamma/8`$. These all leave the stated slack.
3. At the end of §5 the two known rows and the signed residual coefficients are fixed. The least common multiple of possible third multipliers divides the known combination of row vectors componentwise. It is coprime to the gcd of the two known original coefficients by primitivity, prime by prime. Consequently one uniform integer modulo this least common multiple tests the whole family of divisibilities. The dyadic interval cost in the paper is $`O((1+\log S)S^{-1/400})`$. The remaining $`O(S^{3\delta})`$ choices, with $`\delta=10^{-4}`$, still leave a negative power. The bands $`S_j=(\log H)^{2^j}`$ make the final inverse powers of $`\log S_j`$ summable.

## Logical order

The names in backticks are source labels in the main paper. Some proofs refer to later sections. The dependency order below has no use of the comparison in its own proof.

| Step | Prerequisites | Output and check |
| --- | --- | --- |
| Geometry in the plane | The direct area inequality and the common-origin condition | `direction:area`, `direction:retained`, `direction:projection`, `direction:adjust`, `direction:potential`, `direction:real` give tight real lengths and no limiting angular atom of mass $1/2$ or greater. Only local displacements use a real matrix. |
| Extraction | S5 and the plane hypotheses | `direction:box` gives a fixed-rank translated box with diverging side lengths, volume comparable to $n$ and injectivity on every fixed enlargement. A fixed positive fraction in such a window also controls each rescaled step by counting one-coordinate fibers. |
| Sampling | Box injectivity and $`m_*=o(n)`$ | `dcenter:weights`, `dcenter:one`, `dcenter:two`, `dcenter:sampling` yield a probability bound on each centrally sparse subtable. The deviation bound also needs sparsity of bounded two-row combinations and vanishing excess on lines. |
| Centering | The preceding rows of this table | `dcenter:remainder` first treats a centrally sparse subtable of size at most $`(1-\alpha_1)n`$ under the weighted law. The full table must contain a positive fraction in one translated window. Applying the lemma to the complement of that window proves `dcenter:centered`. |
| Rank two | Centered block, subtable lemma and common-origin estimates | `dtwo:main` excludes a sequence with two independent steps. The sieve uses multiples of a fixed modulus. |
| Higher rank | $`r\ge3`$, the same centered block, tightness, angular bound and small overlap | `dlift:lift` compares hit counts to residue averages. `dprofiles:exclusion` obtains a contradiction from `dinversion:exclusion` for one common measure. The latter is proved independently. |
| Final comparison | The preceding exclusion for distinct rows, then S4 for a large direction | `direction:diffuse` permits repetitions by removing exact duplicates and increasing radii. It extends to each fixed finite dimension by integer projections and a weak limit with the same constants. `direction:comparison` then follows from the two area cases. |

## Tests of potentially fragile inferences

### Controlling overlaps and the real normalization

With common radius $1/n$ and $`m_*=o(n)`$, the sum of the direction union widths tends to two if the avoidance tends to zero. Write $`\mathcal L_1`$ for the resulting $o(1)$ deficit. Assign each center on each primitive direction circle to a row with the smallest absolute multiplier there. Under enlargement by a fixed $C$, deleted lengths sum to at most $`C\mathcal L_1`$. For distinct centers the convolution of interval indicators is even and nonincreasing on the positive half-line. Summing on the nonzero difference grid gives the bound $`4C^2/n^2`$ for each retained pair. The same bound survives averaging a relative displacement with a triangular density. This gives the variance estimate used for projections. An unrestricted second moment for the original hit count is unnecessary.

At a putative limiting projection atom of mass $`\sigma`$ at zero, the slow rows are nearly invariant under bounded translations on the chosen scale. The fast count on the event of no slow hit has asymptotic conditional mean $`2(1-\sigma)`$. This excludes $`1/2\lt \sigma\lt 1`$. Equality forces exactly one fast hit there with probability tending to one. Two randomized times straddling this row's exit give either parallel overlap at radius $2/n$, of vanishing probability, or a nonparallel change. Conditional on the exiting row, the nonparallel phase is uniform. The change bound tends to zero with the time gap after removal of mass at infinity. Thus the strict atom bound covers the equality case as well.

For the displacement argument the derivative drops by $`4/L_i`$ at a transverse crossing in the normal direction. If the final distance is at most $1/n$, a segment of length $`2/(nL_i)`$ contributes an increment at most $`-4\eta/(nL_i^2)`$. This strict sign also excludes a hit exactly on the boundary. The reverse map is used only where the displacement is within the weighted comparison radius. Its area factor is at most $`(1+1/\eta)^2`$.

### Frequency counts and centering

The rank of the frequency span is determined separately at each denominator, using the full count before any sieve. In the one-dimensional case a given pair may have different directions at different denominators. For two independent directions in one dyadic band, solving their equations gives representations on a larger common quotient. For each occurring direction $`(r_1,r_2)`$ the denominator $t$ divides both $`m r_1\Delta`$ and $`m r_2\Delta`$ for the **same** fixed nonzero numerator minor $`\Delta`$. Since $`\gcd(t,m)=\gcd(r_1,r_2)=1`$, it divides $`\Delta`$. The divisor cost is thus paid once per actual pair in this band. A combination on a single axis instead has at most one primitive direction for the specified axis and pair.

In rank two the projected solution lattice $H$ has quotient $`(H+\mathbb Z^2)/\mathbb Z^2`$ with invariant factors $`s\mid t`$. The inclusion $`s^{-1}\mathbb Z^2\subset H+\mathbb Z^2`$ follows by counting $`s`$-torsion. Integrality on $H$ implies $s$ divides both numerator rows and $t$ divides their minors. Feasibility of two actual hits adds an integral column with the same divisibility. In the exceptional two-column case the common gcd $h$ of the two right-hand values and $q$ matters. The adjugate proves $`q/h\mid\det X`$. Neither value needs to be a unit modulo $q$. The sieve case with $`r\ge3`$ uses a third column only after fixing the sieve bound and letting the side lengths grow.

In the subtable argument, removing a most populated translated window at each successive size gives a remainder sparse in **all** bounded translates. Fixing one row and two bounded coefficients therefore leaves $o(n)$ partners uniformly. A positive proportion in the full list's initial translated window supplies the step bounds even when that window lies outside the subtable. The angular limit of the remainder has mass below one. After a fixed change of coordinates and omission of the two length tails, test the finitely many displaced arcs under the smaller sampling box. The shifts are bounded in units of $1/n$. A weight comparison and the local area bound give a positive lower bound independent of the fixed modulus. The omitted rows are charged using the union estimate on the entire centrally sparse subtable.

For a window of size $H$ and translate $v$, a hit implies $`\|qvz\|\le2cH+\sqrt r\,H\delta`$. A bounded central representation of $v$ would give one for every row of the window. This is impossible for a window capturing positive limiting mass. The arc majorant then leaves only the constant Fourier term and costs at most $`4cH+2\sqrt r\,H\delta+o(1)`$. Use finitely many windows, choose $`\delta`$ small, then $c$ small, and only then fix the modulus. No convergence rate uniform in the modulus is used.

### Separate rank arguments

For two steps, write a row as $(k/b)P(w)$ with $w$ primitive and $`\gcd(k,b)=1`$. Lifting to the period-$`b`$ torus makes the two numerator coordinates uniform modulo $bq$. The homogeneous congruence has probability $`\gcd(k,q)/(bq)`$. For each sieve prime dividing $q$ and not $k$, one coordinate already vanishes after a unimodular change of basis. Excluding the zero vector then costs a factor $1-1/p$ in this joint probability. The event excluded without imposing the congruence costs at most $`1/p^2`$. The inverse-length estimate is used only after retaining one central row per direction. The count tail is chosen before the real box width, the inverse-length tail after it, and the finite sieve product last.

For $`r\ge3`$, averaging a row over the $q$ equally spaced residues keeps exactly the frequencies divisible by $q$. A row divisible by $q$ illustrates why this is a comparison operator. Its actual phase on a fixed fiber $qz=w$ can be constant. The exceptional axes are restored only in probability. On the other rows the short-denominator estimate and the two independent label directions bound the weighted first moment lost on large values of $W$. With $`B=1+\log L`$, $`H=B^8`$ and $`u=B^{-20}`$, the factors $`H^{-1/2}`$ and $`H^2u`$ both equal $`B^{-4}`$. This offsets the possible factor $`O(B^3)`$ from the reciprocal sieve density.

In the limiting argument all rational scales are fixed on one diagonal subsequence. Only central layers enter the density bound on integer dilates. Equality of two multiplied labels then implies equality of the corresponding multiplied rows. This implication would fail in a general translated layer. Finite sets of layers and multipliers are used first, and their limits increase only after the table limit. The factor $`s_D(\zeta)`$ in the bound $`1+1/(s_D(\zeta)|x|)`$ comes from averaging **all** compatible character extensions. For a rank-one physical image, the characters on translations mapping into that line are sampled first. Characters outside that rational subspace retain their individual conditional Haar law. No joint independence among all remaining characters is required.

For periodic inversion, the character sum contributes $`h^r`$, exactly canceling the changed normalization at scale $hD$. Positivity of Fourier pairings is tested away from zero by differences of nested radial cutoffs. This gives continuous representatives with a maximum at zero. In the factorial dilation argument $j$ tends to infinity first with $i$ fixed in $`F_{i!D}((i!/j!)x)\le F_{j!D}(x)`$. Finite Möbius inversion then recovers integrable constant densities, all zero. For the probabilistic comparison the order is table size, sieve cutoff, denominator scale, then shrinking real smoothing parameter. The same nonzero central measure would have to pass every fixed rational character test, giving the contradiction.

## Scope in the main paper

The reductions using this result have $`n'\le N`$ nonzero rows and $`n'\to\infty`$, so $`1/N\le1/n'`$. In `base:line`, the union bound gives $`n'\ge(1-o(1))N/2`$ and the free model may vary in dimension. In `boxes:direction`, one first fixes a prefix of size comparable to $N$. A primitive generator on the selected line induces a uniform scalar phase, giving exactly the directional avoidance law. No comparison between candidate counts and reduced pair heights is used here.

## Finite checks

Run `python -B -X utf8 check_direction.py` in the directory containing the script, with Python 3.10 or newer and assertions enabled. The tests use exact integers and fractions. An interval sweep ignores isolated endpoints, which do not affect its integrals.

| Check | Domain | Successful cases |
| --- | --- | ---: |
| Retained centers, union and pair bounds | All multisets of 3 or 4 multipliers from 1 through 7, alternating signs and radius factors $1/2,1,5/4$ | 882 |
| S4 comparison in a prescribed order | All sets of 3 or 4 speeds from 1 through 8, in both increasing and decreasing order, $`y\in\{1/2,1,2\}`$ and $`q\in\{2,3,4,6,8,9,10,12\}`$ | 6,048 |
| S4 prime-power equality | Same sets and widths, ordered by decreasing valuation at the prime dividing $`q\in\{2,3,4,8,9\}`$ | 1,890 |
| S5 integer inequality | Both extreme central counts for each $`0\le X\le1024`$, counting the coincident extremes once | 2,047 |
| Quotient invariant factors | All independent label pairs from the 12 numerator vectors in the script, reduced denominators 1 through 4, and $`2\le q\le12`$ | 4,466 |
| Extended numerator minors | The same pairs and moduli with three choices of the offset vector | 13,398 |
| Character extensions and character sums | All vectors modulo $m$ in ranks $1,2,3$ with $m$ at most $12,7,4$ respectively. The character tests have $`h\in\{1,2,3,4,6\}`$ and $`-2m\le\ell\le2m`$. | 318 extensions and 11,070 eligible sums |

In the invariant-factor test, 452 cases have $`s\gt 1`$ and 1,306 have $`t\gt 1`$ with at least one denominator sharing a prime with $q$. These are checks of local identities. They do not estimate a limiting probability, exhaust the possible lattices, or verify a universal constant.
