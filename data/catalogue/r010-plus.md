# R010 · Exterior heights and prime deletion

[Guide](../../THEOREM_INDEX.md) · [Directory](README.md#r010-plus) · [Previous](r010.md) · [Next](r011.md)

[L-328](r010-plus.md#l-328) · [L-329](r010-plus.md#l-329) · [L-330](r010-plus.md#l-330) · [L-331](r010-plus.md#l-331) · [L-332](r010-plus.md#l-332) · [L-333](r010-plus.md#l-333) · [L-334](r010-plus.md#l-334) · [L-335](r010-plus.md#l-335) · [L-336](r010-plus.md#l-336) · [L-337](r010-plus.md#l-337) · [L-338](r010-plus.md#l-338) · [L-339](r010-plus.md#l-339) · [L-340](r010-plus.md#l-340) · [L-341](r010-plus.md#l-341) · [L-342](r010-plus.md#l-342) · [L-343](r010-plus.md#l-343) · [R010.sieve](r010-plus.md#r010sieve) · [R010.dyadic](r010-plus.md#r010dyadic) · [R010.common](r010-plus.md#r010common)

See the [notation and scope](../../THEOREM_INDEX.md#conventions) and [classification key](../../THEOREM_INDEX.md#classification). Source identifiers refer to historical records. File fingerprints and decision references appear in the [locator table](../historical-locators.csv).

## L-328

**Uniform exterior height for variable integer linear forms**

D · F · J · written, internal-review, external-statement, finite, counterexample

For a k by r integer matrix A and Lᵢ=(Ax)ᵢ, take the projective height of the coordinates det(A\_J)/(∏\_{i∈J} Lᵢ) indexed by row bases J. Outside the zero set of a nonzero homogeneous polynomial of uniformly bounded degree this height is at most C‖x‖∞^α‖A‖∞^η(∏\_{p∈S} p)^β times the product of distinct primes dividing ∏ᵢLᵢ outside S and the prime support of the nonzero entries and maximal minors of A.

**Hypotheses** Fix k≥r≥2 and α,η,β&gt;0. A has rank r, x is primitive integral, all Lᵢ are nonzero and S is any finite prime set. The norms take the largest absolute entry. The exceptional equation may depend on A and S. C and the degree bound do not.

**Scope** For fixed A one may use the lcm of absolute basis products divided by their minimum at an A-dependent cost. Omitting the determinants uniformly fails for u,v,u−hv,u−2hv with h a growing power of two and α+η&lt;1.

**Correction or obstruction** The variable-coefficient version of the unweighted basis-product estimate fails even with a bounded-degree exceptional equation for each matrix.

**Argument** Take logarithmic differentials with one common matrix parameter, truncate each prime once and induct on parameter dimension. Independently, Smith normal form identifies the finite factor with the order of the joint residue image of the dual row lattice.

**Evidence** The two internal reviews check the conditional geometric arguments and the arithmetic identity. A finite check of 3,490 rank-two images found 1,560 discrepancies when the dual lattice was replaced by the ordinary integer lattice.

**Used in** [L-331](r010-plus.md#l-331) · [L-335](r010-plus.md#l-335) · [L-337](r010-plus.md#l-337) · [L-342](r010-plus.md#l-342) · [L-364](r011.md#l-364) · [L-366](r011.md#l-366) · [L-367](r011.md#l-367)

**Related results** [L-318](r010.md#l-318) · [L-342](r010-plus.md#l-342) · [L-364](r011.md#l-364) · [L-366](r011.md#l-366)

**External inputs and comparisons**

- Conditional on Waterloo statement 24, VojtaBothDegrees over the rationals in degree one, with log resolution in characteristic zero

**Further use** Use the actual minors when the shifts vary in L-364 and when two different rows share a prime in L-366.

**Historical sources**

- `rounds/R010/tensor_field/unified.md#§§1–4, (U1)–(U9)`
- `rounds/R010/P/log-forms.md#§§1–4`
- `rounds/R010/anthropic/variable-review.md#§§1–4`
- `rounds/R010/anthropic/log-review.md#§§1–5`
- `rounds/R010/added.log#check_tensor41.py`

Ledger `RESULTS-R010-PLUS.md#L18` · Decision record `rounds/R010/P/plus-review.md`

## L-329

**Mass required for a projection of block frequencies**

D · J · written, internal-review, finite, correction

Partition V into blocks of size mⱼ with v≡aⱼ mod g in block j. Let E be the sum of \|v−aⱼ\| over the rows. Form the rational span of integral b satisfying \|bⱼ\|&lt;2Bⱼ, g dividing b·a and \|b·a\|&lt;2L₀. Every coordinate projection injective on this span must select blocks containing at least (1/2−o(1))N rows in total.

**Hypotheses** n≤N−1, g a positive integer, aⱼ integral, Bⱼ,L₀&gt;0. All blocks are included in the frequency test, max mⱼ=o(N) and G\_N+E/L₀+∑ⱼmⱼ/Bⱼ=o(1). No height bound is needed.

**Scope** The same frequency must pass both the modular and real tests. Admissibility in this span does not certify a zero relation among the original speeds.

**Correction or obstruction** In the single-block estimate (6) the simplified error is a relaxation of the integral and can be strictly larger.

**Argument** Smooth a common time shift and individual block phases with a fourth power of sinc. On complementary coordinates the shifts are jointly uniform. Deduct the failure of each selected block after dropping at most one complementary restriction.

**Evidence** Review covers the weighted projection and forest bounds. The check of 358,336 cuts concerns an auxiliary determinant identity. The additional frequency lifting criterion was outside the adopted claim.

**Related results** [L-343](r010-plus.md#l-343)

**Further use** Equal block size m gives rank at least (1/2−o(1))N/m.

**Historical sources**

- `rounds/R010/hodge/unified.md#§1, (1)–(6) and §2, (7)–(11)`
- `rounds/R010/tensor_rank/adelic-review.md#§§1–4 and 7`
- `rounds/R010/P/plus-review.md#§1, L-329`

Ledger `RESULTS-R010-PLUS.md#L26` · Decision record `rounds/R010/P/plus-review.md`

## L-330

**Additive energy of the endpoints of many short relations**

D · written, internal-review

Suppose at least N^(2+α−o(1)) different ordered triples of distinct speeds have a primitive integral zero relation with three nonzero coefficients of absolute value at most N^(α+o(1)). Each triple has maximum speed divided by its triple gcd at least N^(3+γ−o(1)). Then the set of their actual endpoints has at least N^(max(3−2α,2+α)−o(1))≥N^(7/3−o(1)) ordered additive quadruples a+b=c+d.

**Hypotheses** n≤N, max V/gcd V≤N^C for fixed C, γ&gt;0 and 0≤α≤1 fixed. Error exponents are uniform over the chosen triples. No common speed interval or near-cover is assumed.

**Scope** The proof needs a fixed margin γ above the cubic threshold. A limiting coefficient exponent of one leaves a possible cross-ratio exponent of two at equality.

**Argument** Count collisions for small coefficients. Otherwise anchor at the largest entry, recover large pair heights on the same triples, close two successive families of relations and bound the repetition of endpoint pairs across their clusters.

**Evidence** Internal review checked the version with one large pair and then the recovery of that pair from the triple height. This argument uses the combinatorial part of L-314.

**Prerequisites** [L-314](r010.md#l-314)

**Used in** [L-332](r010-plus.md#l-332) · [L-338](r010-plus.md#l-338)

**Related results** [L-332](r010-plus.md#l-332) · [L-338](r010-plus.md#l-338)

**Further use** L-338 uses the energy exponent 7/3 to exclude a sparse family of square classes from the large-height alternative.

**Historical sources**

- `rounds/R010/compact/population-review.md#§§6–9, (D)`
- `rounds/R010/analytic/compact-review.md#§§1–5`
- `rounds/R010/analytic/max-review.md#§§1–3`
- `rounds/R010/sp_bridge/anchor.md#§1, (A)`
- `rounds/R010/P/inverse.md#§2`

Ledger `RESULTS-R010-PLUS.md#L33` · Decision record `rounds/R010/P/plus-review.md`

## L-331

**Nearly full radicals on a large subset with few differences**

D · F · written, internal-review, external-statement

For fixed 0&lt;ε&lt;1/4 there exist η,ξ&gt;0 such that at least N^(3−η) ordered solutions of a+b=c+d in V yield a subset Y of size ≥N^(1−ε) with \|Y−Y\|≤N^(1+ε). For every set S of at most (log N)^(1+ξ) primes, all but N^(−η)\|Y\|² ordered pairs from Y have L≥N^(1−ε) and the product of primes outside S with unequal valuations is ≥L^(2−ε).

**Hypotheses** n≤N, max V/gcd V≤N^C, C fixed, N sufficiently large. Choose Y and a common integer divisor D before S. For the same good pairs a,b, gcd(a/D,b/D)≤N^ε and each z∈{a/D,b/D} has product of distinct prime factors outside S at least zN^(−ε). No assumption on G\_N is required.

**Scope** Exceptional pairs may vary with S. The distinct triple version requires normalized triple height ≥N^(3+γ) for fixed γ&gt;0, coefficient magnitudes in \[N^(1−η),N^(1+η)\] and pairwise gcds ≤N^η among the coefficients and among the normalized speeds.

**Argument** Apply a Balog–Szemerédi–Gowers argument to frequent differences and remove large common factors. Count additive cubes outside the exceptional hypersurface of L-328. Group primes on the whole cube in the positive-density variant.

**Evidence** The reviews check the fixed subtable and the positive-density argument. For a cube with k vertices the product of deleted primes occurring on it can reach N^(kC). The uses of L-319 here are elementary counting and lattice steps.

**Prerequisites** [L-314](r010.md#l-314) · [L-319](r010.md#l-319) · [L-328](r010-plus.md#l-328)

- [L-319](r010.md#l-319) Only the elementary count of exceptional primes is used.

**Used in** [L-332](r010-plus.md#l-332) · [L-335](r010-plus.md#l-335) · [L-337](r010-plus.md#l-337) · [L-338](r010-plus.md#l-338)

**Related results** [L-332](r010-plus.md#l-332) · [L-335](r010-plus.md#l-335) · [L-337](r010-plus.md#l-337)

**External inputs and comparisons**

- Conditional on Waterloo statement 24, VojtaBothDegrees over the rationals in degree one, with log resolution in characteristic zero

**Further use** When the energy is at least βN³ for fixed β&gt;0, the density argument retains a positive proportion of rows and gives a positive proportion of witnessing pairs.

**Historical sources**

- `rounds/R010/four41/cubes.md#§§1–4, Theorems A and B`
- `rounds/R010/concentrate/cube41-review.md#§§1–4`
- `rounds/R010/concentrate/pencil-density.md#§2`
- `rounds/R010/contrarian/density-review.md#§2`
- `rounds/R010/P/walk-application.md#§3, L53–55`
- `rounds/R010/P/rare-primes.md#§2`

Ledger `RESULTS-R010-PLUS.md#L40` · Decision record `rounds/R010/P/plus-review.md`

## L-332

**Radicals on the original triples after changing anchors**

D · F · written, internal-review, external-statement

Let g be the gcd of a triple and X its maximum divided by g. Among the specified triples with X≥N^(3+γ), three bounds hold simultaneously except on triples of total weight ≤N^(2−η). For each row i, the product of distinct primes outside S dividing i/g is ≥XN^(−ε). Every pair has L≥N^(3+γ−ε) and the product of primes outside S with unequal valuations is ≥L^(2−ε).

**Hypotheses** Fix C,γ,θ,ε&gt;0. For some η,ξ&gt;0 and large N, take n≤N, max V/gcd V≤N^C, ordered additive energy ≤N^(3−θ) and a set S of ≤(log N)^(1+ξ) primes. Each selected ordered triple of distinct rows carries one primitive zero relation with three nonzero coefficients of maximum absolute value H≤N^(1+η) and weight in \[0,1/min(H,N)\].

**Scope** The exception may depend on S. Replacing the energy condition by at most N^(2−δ) pairs of height ≤N^(1+σ) requires a pair of height ≥N^(3+γ) in each triple and H≥N^κ for fixed δ,σ,κ&gt;0.

**Argument** Track a row with a small radical through two successive eliminations. If a row z is shared with x and the gcd changes from g to g′, its ratio of radical to size increases by at most gcd(x,z)/g. Apply the triple form of L-331 within the resulting cluster.

**Evidence** Internal review checks retention of the same marked rows, removal of irregular intermediate triples before the second elimination and the separate congruence argument. No bound on the weight of completions of each fixed pair is required here.

**Prerequisites** [L-330](r010-plus.md#l-330) · [L-331](r010-plus.md#l-331) · [L-333](r010-plus.md#l-333)

**Used in** [L-337](r010-plus.md#l-337)

**Related results** [L-337](r010-plus.md#l-337) · [L-343](r010-plus.md#l-343)

**External inputs and comparisons**

- Conditional on Waterloo statement 24, VojtaBothDegrees over the rationals in degree one, with log resolution in characteristic zero

**Further use** L-337 applies the large-coefficient variant after removing multiples windows.

**Historical sources**

- `rounds/R010/P/marked.md#§§1–3, (M) and (T)`
- `rounds/R010/sp_bridge/marked-review.md#§§2–5`
- `rounds/R010/analytic/max-review.md#§§1–3`
- `rounds/R010/P/walk-application.md#§2`
- `rounds/R010/sp_bridge/walk-application-review.md#§§1–3`
- `rounds/R010/P/plus-review.md#§1, L-332`

Ledger `RESULTS-R010-PLUS.md#L42` · Decision record `rounds/R010/P/plus-review.md`

## L-333

**Common reduced height from walks through congruence classes**

D · J · written, internal-review, counterexample

Suppose at least N^(2−o(1)) pairs (a,b) each admit a divisor f of a with f≤N^(r+o(1)) and at least N^(r−o(1)) rows b′ satisfying a/f dividing b−b′ and \|b−b′\|≤aN^o(1). For every fixed integer k&gt;2/r there are ≥N^(k−o(1)) ordered tuples of k distinct rows whose maximum divided by their joint gcd is ≤N^(1+o(1)). A positive input proportion gives a positive output proportion.

**Hypotheses** Fix 0&lt;r≤1 and C&gt;0. Assume n≤N, max V/gcd V≤N^C and uniform errors in the hypotheses. No condition on G\_N is used.

**Scope** For each 0&lt;r&lt;1 there are N-row examples with almost every pair eligible but only o(N²) pairs of height ≤BN for every fixed B. Their near-coverage was not established.

**Correction or obstruction** The near-linear bound cannot be replaced uniformly by a fixed multiple of N. A construction using distinct products in a growing interval excludes that strengthening.

**Argument** Count directed walks with fixed numbers of choices of labels and successors. Collisions produce short integer relations. Bound the covolume of the saturated relation lattice and count its rational orthogonal complements of dimension at least two.

**Evidence** A second calculation checks pruning, lattice indices, multiplicity and the exponent k(ℓ−1)r−ℓ&gt;0 for ℓ≥2. The optional small-difference-set version was outside the adopted inputs.

**Used in** [L-332](r010-plus.md#l-332) · [L-337](r010-plus.md#l-337)

**Related results** [L-332](r010-plus.md#l-332) · [L-337](r010-plus.md#l-337)

**Further use** Apply the contrapositive to constrain large congruence classes in L-332.

**Historical sources**

- `rounds/R010/analytic/walk.md#§§1–3 and 5, (1)–(4)`
- `rounds/R010/P/plus-review.md#§1, L-333 and walk calculation`

Ledger `RESULTS-R010-PLUS.md#L50` · Decision record `rounds/R010/P/plus-review.md`

## L-334

**Divisors of a linear combination of two hit indices**

D · written, internal-review, finite

Condition on simultaneous hits of speeds a,b and let mₐ,mᵦ be the nearest integers to at,bt. Write D=\|ua+vb\|&gt;0, m=umₐ+vmᵦ and T=max(\|u\|,\|v\|). For every q dividing D, the conditional probability that q divides m is 1/q+O(N^(−δ)). If T→∞ with T=N^o(1), the probability that gcd(m,D) has a divisor in \[cT,T(log T)^B\] is o(1) for fixed c,B&gt;0.

**Hypotheses** Uniform time modulo one, hits at distance ≤1/N, L(a,b)≥N^(1+δ) for fixed δ&gt;0. The signed nonzero integers u,v are coprime and selected independently of time. The absolute error is uniform in q dividing D.

**Scope** A modulus not dividing D lacks this invariance under a change of time representative. The divisor interval estimate needs T growing subpolynomially.

**Argument** A unimodular change of the centre indices gives a monotone sum of interval intersections. Expand a fourth centred moment on small products of distinct primes dividing D, allowing repeated primes in the expansion and m=0. Ford’s interval-divisor problem motivates the question.

**Evidence** Two reviews check the divisibility law and moment expansion. The finite log reports 70,404 exact rational checks. The proposed sharper decay rate was outside the proof used here.

**Used in** [L-335](r010-plus.md#l-335) · [L-337](r010-plus.md#l-337)

**Related results** [L-335](r010-plus.md#l-335) · [L-337](r010-plus.md#l-337)

**External inputs and comparisons**

- Problem setting cited from Ford, arXiv math/0401223. The argument here uses an elementary moment estimate.

**Further use** Sum the conditional probability once per distinct reduced coefficient ratio in L-335 and L-337.

**Historical sources**

- `rounds/R010/P/mult-table.md#§§1–3, (1)–(5)`
- `rounds/R010/sp_bridge/mult-review.md#§1, (A)`
- `rounds/R010/concentrate/pencil-finish.md#§6`
- `rounds/R010/added.log#check_tensor41.py`

Ledger `RESULTS-R010-PLUS.md#L52` · Decision record `rounds/R010/P/plus-review.md`

## L-335

**Positive density of joint radical and valuation witnesses**

C · D · F · written, internal-review, external-statement

For 0&lt;ε&lt;1/6 there are c,ρ,ξ,τ&gt;0 such that G\_N&lt;c gives ≥ρN² ordered distinct pairs for each \|S\|≤(log N)^(1+ξ). Write a′,b′ for a,b divided by their gcd and r(z) for the product of primes outside S dividing z. Both reduced entries satisfy r(z)≥max(N^(1−ε),zN^(−2−ε)). Also r(a′)r(b′)≥L²N^(−4−ε) and ∏p^(3−eₚ)≥N^τ over p outside S with eₚ=\|νₚ(a)−νₚ(b)\| equal to 1 or 2.

**Hypotheses** n≤N, N sufficiently large, arbitrary height and gcd. S is a prime set. All inequalities hold on the same pairs for each S, though those pairs may depend on S.

**Scope** The earlier rational-label proof gave only N^(2−δ) pairs for fixed δ&gt;0. The positive-density argument requires actual simultaneous hits. Abstract bounds on triple weights alone do not justify the union estimate.

**Argument** Use the critical cubic count for large coefficients and additive cubes for bounded coefficients. In the intervening range bound the number of reduced coefficient ratios in two directions and apply L-334 to the union over third rows at each fixed ratio.

**Evidence** The separate reviews check the density improvement conditional on the stated geometric and arithmetic inputs, including the original hit integral before discarding any triples.

**Prerequisites** [L-310](r010.md#l-310) · [L-313](r010.md#l-313) · [L-318](r010.md#l-318) · [L-319](r010.md#l-319) · [L-328](r010-plus.md#l-328) · [L-331](r010-plus.md#l-331) · [L-334](r010-plus.md#l-334)

**Related results** [L-337](r010-plus.md#l-337) · [L-362](r011.md#l-362)

**External inputs and comparisons**

- Conditional on Waterloo statement 24, VojtaBothDegrees over the rationals in degree one, with log resolution in characteristic zero
- Conditional on family 383 SharpHigherABC over the rationals as in L-318
- Dujella, Theorem 1.1, arXiv 2312.03655v1, p. 2, in the critical cubic count

**Further use** Compare L-337 separately. Its high pairs have direction-specific products and need not coincide with these witnesses.

**Historical sources**

- `rounds/R010/P/pencil.md#§2, (4)`
- `rounds/R010/concentrate/pencil-density.md#§§1–3`
- `rounds/R010/concentrate/pencil-finish.md#§§1–5, (A) and (E)–(I)`
- `rounds/R010/contrarian/density-review.md#§§1–3`
- `rounds/R010/contrarian/finish-review.md#§§1–6`
- `rounds/R010/P/third-gap.md#§§2–3`

Ledger `RESULTS-R010-PLUS.md#L56` · Decision record `rounds/R010/P/plus-review.md`

## L-336

**Negligible weight of triples meeting short multiples windows**

D · written, internal-review, finite

Fix γ&gt;0 and ζ=min(γ/10,1/1000). Suppose only o(N²) ordered distinct pairs have L&lt;N^(3+γ). Among weighted triples with all three pair heights ≥N^(3+γ), those meeting any union of at most N^ζ windows Dᵢ\[1,⌊N^(1+ζ)⌋\] have total weight o(N²). Each window consists of the indicated positive integer multiples of Dᵢ.

**Hypotheses** n≤N. Give each ordered triple of distinct rows one primitive zero relation with three nonzero coefficients of maximum absolute value H≤N^(1+o(1)). Its weight lies in \[0,1/min(H,N)\]. For each fixed pair of slots and rows the sum over completions is ≤1. The original proof uses max V/gcd V≤N^C for fixed C after normalization.

**Scope** The windows can contain many rows. The estimate controls incident triple weight and gives no bound on avoidance after removing the rows.

**Argument** With one window and two rows fixed, elimination forces a unique projective coefficient ratio. A divisor count puts the remaining partners into short rational progressions. Two common points constrain the ratio of the window steps, so Cauchy–Schwarz bounds the total weight.

**Evidence** The second proof removes the height restriction for this counting lemma by summing a harmonic series over coefficient multiples. The finite log checks 67,566 divisibility identities.

**Used in** [L-337](r010-plus.md#l-337)

**Related results** [L-337](r010-plus.md#l-337)

**Further use** L-337 uses the estimate on weights already chosen on the full normalized table.

**Historical sources**

- `rounds/R010/P/window-removal.md#§2, (2)–(3)`
- `rounds/R010/contrarian/window-review.md#§§1–2`
- `rounds/R010/P/plus-review.md#§1, window calculation`
- `rounds/R010/added.log#check_tensor41.py`

Ledger `RESULTS-R010-PLUS.md#L64` · Decision record `rounds/R010/P/plus-review.md`

## L-337

**Two directed products of primes on pairs above the cubic scale**

C · D · F · written, internal-review, external-statement

Fix γ&gt;0 and 0&lt;ε&lt;1. There exist c,ρ,ξ&gt;0 such that G\_N&lt;c forces at least one alternative. Either ≥ρN² ordered distinct pairs have L&lt;N^(3+γ), or for every set S of at most (log N)^(1+ξ) primes there are ≥ρN² ordered distinct pairs with L≥N^(3+γ) and min(B(a,b),B(b,a))≥L^(1−ε), where B(a,b) multiplies the primes outside S with νₚ(a)−νₚ(b)=1.

**Hypotheses** n≤N, N sufficiently large, arbitrary height and gcd. One actual subtable may be chosen before S. If max V/gcd V≤N^C for fixed C, any fixed c in (0,1/60) is admissible with adjusted constants.

**Scope** The alternatives may overlap. Witnesses may change with S. Neither a linear height bound nor a statement on every prescribed half-table follows. The later L-452 implies the first branch for some sufficiently small c. This observation does not cover every fixed c&lt;1/60 in the bounded-height version.

**Argument** Take actual hit weights first. Remove windows by L-336 and use congruence walks for the remaining large coefficients. Return to the original hit integrals for small coefficients. For a reduced entry z, the directed product is at least the square of its radical outside S divided by z.

**Evidence** Internal reviews check both coefficient ranges and recovery of the original gcd. The proof uses the constant-label and density arguments separately from the SharpHigherABC step of L-335.

**Prerequisites** [L-310](r010.md#l-310) · [L-313](r010.md#l-313) · [L-328](r010-plus.md#l-328) · [L-331](r010-plus.md#l-331) · [L-332](r010-plus.md#l-332) · [L-333](r010-plus.md#l-333) · [L-334](r010-plus.md#l-334) · [L-336](r010-plus.md#l-336)

**Used in** [R010.common](r010-plus.md#r010common)

**Related results** [L-335](r010-plus.md#l-335) · [L-361](r011.md#l-361) · [L-452](r017.md#l-452) · [R010.common](r010-plus.md#r010common)

**External inputs and comparisons**

- Conditional on Waterloo statement 24, VojtaBothDegrees over the rationals in degree one, with log resolution in characteristic zero

**Further use** The later L-361 gives predetermined sets of primes under a different arithmetic input.

**Historical sources**

- `rounds/R010/P/window-removal.md#§§1–3, (1)`
- `rounds/R010/P/walk-application.md#§§2–4`
- `rounds/R010/contrarian/window-review.md#§3`
- `rounds/R010/sp_bridge/walk-application-review.md#§§1–3`
- `rounds/R010/contrarian/finish-review.md#§7`
- `rounds/R010/P/plus-review.md#§1, L-336 and L-337`

Ledger `RESULTS-R010-PLUS.md#L66` · Decision record `rounds/R010/P/plus-review.md`

## L-338

**Few rational power classes force many pairs below a cubic threshold**

D · F · written, internal-review, external-statement

Fix γ&gt;0 and 0&lt;κ&lt;1. If at most N^(1−κ) classes cover V and each class has an integer k≥2 for which all within-class ratios are rational kth powers, then G\_N&lt;c forces ≥ρN² ordered distinct pairs with L&lt;N^(3+γ) for suitable c,ρ&gt;0. The same implication for at most N^(1/6−κ) rational square classes has a separate elementary proof.

**Hypotheses** n≤N, sufficiently large N, no original height or gcd restriction. The exponent may vary between classes and with N. Only the first assertion uses the external rational-point inequality.

**Scope** For pure squares the conclusion gives height &lt;N^((3+γ)/2) after taking roots. It does not give strict avoidance for all square tables.

**Argument** On one bounded-height representative fix b, gcd(a,b) and a class. Its reduced first entry u=qz^k has a fixed kth-power-free q and z^(k−1) dividing u/rad(u). This bounds the number of pairs with nearly full radicals. For K square classes use energy ≤N^(2+o(1))K² and L-330 instead.

**Evidence** The review covers the class count on the normalized subtable and the separate energy argument. Further class variants in the same manuscript were outside the adopted result.

**Prerequisites** [L-310](r010.md#l-310) · [L-313](r010.md#l-313) · [L-330](r010-plus.md#l-330) · [L-331](r010-plus.md#l-331)

**Related results** [L-337](r010-plus.md#l-337) · [L-359](r011.md#l-359)

**Other ingredients**

- The unmarked triple estimate in the additive-cube argument, using the combinatorial parts of L-330 and L-331

**External inputs and comparisons**

- Conditional on Waterloo statement 24, VojtaBothDegrees over the rationals in degree one, with log resolution in characteristic zero for the general class count only

**Further use** L-359 later treats exponents that may vary even between pairs.

**Historical sources**

- `rounds/R010/compact/classes-review.md#§§1–2, (1)–(4)`
- `rounds/R010/P/bridge-cubes.md#§1`
- `rounds/R010/compact/population-review.md#§§4 and 9`
- `rounds/R010/analytic/compact-review.md#§5`
- `rounds/R010/P/plus-review.md#§1, L-338`

Ledger `RESULTS-R010-PLUS.md#L77` · Decision record `rounds/R010/P/plus-review.md`

## L-339

**An explicit valuation gap for all numbers of runners**

D · F · J · written, internal-review, external-statement, finite, counterexample

For every n≥2 and N=n+1, write vᵢ=Dqᵢuᵢ. Then G\_N&gt;1/80 if every nonzero \|νₚ(uᵢ)−νₚ(uⱼ)\| is at least an integer k≥max(200,4 log₂ Q,(64C)²). Here C=100+(log K+15 log Q)/log 3, K=3^(2^(s³)), s=2^(w^50) and w=2^192000.

**Hypotheses** D,qᵢ,uᵢ are positive rationals with common D and distinct uᵢ. The reduced numerator and denominator of each qᵢ are ≤Q for a real Q≥1. No height or gcd bound is imposed on V. The gap argument uses effective ABC with exponent increment one.

**Scope** This explicit threshold is extremely large. At n=1 the LRC threshold is attained only with equality.

**Correction or obstruction** Dropping distinctness of the uᵢ would make the assertion false. Setting uᵢ=D=1 and qᵢ=i for i=1,…,n gives G\_N=0 with Q=n. All valuation differences vanish.

**Argument** Normalize each pair and triple separately. Count integers with large nonzero valuations and use L-317 to bound triples with a short relation. Combine two times, a Fourier truncation and an integer polynomial inequality.

**Evidence** Review checks both conditional proofs, including their different arithmetic hypotheses. Tests covered 1,013 small subsets and their sevenfold dilates, plus 11,158 primitive triple configurations. They concern intermediate identities.

**Prerequisites** [L-317](r010.md#l-317)

**Related results** [L-340](r010-plus.md#l-340) · [L-363](r011.md#l-363)

**External inputs and comparisons**

- Conditional on family 383 EffectiveABC over the rationals with increment one, lines 17–69 at 0a7d702b
- Waterloo statement 35, FourTermEquation.Bound over the rationals, conditional alternative for common powers only

**Further use** The alternative proof for uᵢ=xᵢ^k with distinct positive rational bases uses its own Ackermann threshold in the common-power theorem.

**Historical sources**

- `rounds/R010/four41/all-gaps.md#§§1–4, (1)–(4)`
- `rounds/R010/four41/all-n.md#§§1–4`
- `rounds/R010/induct/all-n-review.md#§§1–4`
- `rounds/R010/P/radical.md#§2, (2)`

Ledger `RESULTS-R010-PLUS.md#L81` · Decision record `rounds/R010/P/plus-review.md`

## L-340

**Rational multipliers of powers and additive energy of bounded fractions**

C · D · F · written, internal-review, external-statement, finite

If vᵢ=Dqᵢxᵢ^k and α+(2+2s+t)/(k₀−3)&lt;1 under the stated bounds, then G\_N has a uniform positive lower bound for large N, with liminf G\_N≥1/60 if max V/gcd V≤N^C for fixed C. Separately, for the set F of positive reduced fractions with both entries ≤Q, the nontrivial ordered additive energy E\*(F) is of order Q⁴(log Q)⁷. The maximum of E\*(A)/\|A\| over nonempty A⊆F equals Q²exp(Θ((log Q/log log Q)^(3/4))).

**Hypotheses** n≤N, arbitrary gcd and height. D,qᵢ,xᵢ are positive rationals, D common and the bases may repeat. The common integer k≥k₀≥6, with k₀,s,t,α fixed and s,t,α nonnegative. Reduced numerators and denominators of qᵢ are bounded respectively by N^s,N^t and there are ≤N^α different qᵢ. E\* excludes only equal multisets on the two sides of a+b=c+d.

**Scope** The avoidance argument uses rational ABC and needs strict inequality. The two energy estimates as Q→∞ include fractions above one and require no external four-term theorem. Additive energy by itself does not ensure avoidance.

**Argument** Count possible reduced denominators after fixing one speed and use ABC to bound the numerators in genuine relations. For energy, sort prime-power layers by the subset of denominators containing them and count unit residue solutions and their lifts.

**Evidence** The multiplier review covers the original three sections. A separate energy review checks the asymptotics and compares residue counts for 20,736 denominator tuples. Later extensions to other perturbations were outside the adopted range.

**Prerequisites** [L-310](r010.md#l-310) · [L-313](r010.md#l-313)

**Related results** [L-317](r010.md#l-317) · [L-320](r010.md#l-320) · [L-339](r010-plus.md#l-339)

**External inputs and comparisons**

- Conditional on Waterloo statement 4, AbcInequalityRationals, or classical ABC for the avoidance assertion only

**Further use** For k₀=6 the multiplier height can be N^β for any fixed β&lt;1/9, a wider range than in L-317 for those exponents.

**Historical sources**

- `rounds/R010/status41/pair.md#§§1–3, (1)–(4)`
- `rounds/R010/resource_review/pair41-review.md#§1`
- `rounds/R010/resource_review/four41-review.md#§§3–6`
- `rounds/R010/ds_s/farey-review.md#§§1–5 and 7`
- `rounds/R010/P/plus-review.md#§2, L-340`

Ledger `RESULTS-R010-PLUS.md#L83` · Decision record `rounds/R010/P/plus-review.md`

## L-341

**Split primes and a simultaneous obstruction to square-coset sieves**

D · F · J · written, internal-review, external-statement, counterexample, correction

Under the stated ERH hypothesis, either minᵥ‖av/p‖≥2/p&gt;1/N for a prime p in ((2−δ)N,(2−δ/2)N) and an integer a, or ≫\_δ N/(2^r log N) primes there split completely in the indicated field and divide some speed. Separately, for every fixed ε&gt;0 there are primitive tables of N−1 squares xᵢ²≤N^(8/3+ε) with G\_N≥exp(−2)−o(1) in which every candidate denominator divides some xᵢ.

**Hypotheses** n≤N, v=dᵥxᵥ² with dᵥ squarefree. A subset of ≥δN rows, fixed 0&lt;δ≤1, has kernels of square-class rank r. Adjoin their square roots and i to the rationals. Let H be the log radical of their product and H′ the largest log kernel outside, zero if empty. Require 2^r(H+H′+log N)log N=o(√N).

**Scope** Candidates are q=1 and the q≥2 with a coset of unit squares modulo q missing all positive integers ≤q/(4N). This does not exclude tests limited to actual bases. The bound N^(2+ε) for the full pool uses Dirichlet GRH. The average-spacing formula concerns odd squarefree moduli only.

**Correction or obstruction** The parameter claim in the two-prime argument at line 62 needs the stated base-size bound or a compatible pair whose product divides no base. One base equal to the product of all candidate primes defeats the unqualified claim.

**Argument** Count Frobenius classes and choose a quadratic nonresidue avoiding the remaining forbidden values. For the obstruction, cover denominators using a small set of multiples, bound the exceptional moduli by character sums and fill the remaining rows by sampling without replacement.

**Evidence** Review checks the ERH implication and the separate obstruction proof, including the unconditional exponent 8/3. In the two-prime variant a counterexample exposes an omitted condition on zero residues.

**Related results** [L-321](r010.md#l-321)

**External inputs and comparisons**

- Waterloo statement 1, Dedekind zeta ERH, conditional for the splitting argument
- Grenié–Molteni, arXiv 1709.07609v3, Corollary 1.2
- Burgess bound as stated by Heath-Brown, arXiv 1203.5219v2, p. 1, equation (1)
- Lamzouri–Li–Soundararajan, arXiv 1309.3595v3, p. 3, Theorem 1.4, under Dirichlet GRH for the smaller height

**Further use** A successful two-prime test must also exclude a product of candidate primes dividing an actual base.

**Historical sources**

- `rounds/R010/erh41/status.md#§§2–3, (1)`
- `rounds/R010/erh41/pairs.md#L58–66`
- `rounds/R010/lattice_review/erh41-review.md#§§1–4`
- `rounds/R010/local41/square-obstruction.md#§§1–5, (1)–(2) and (9)`
- `rounds/R010/analytic/square41-review.md#§§1–5`
- `rounds/R010/P/plus-review.md#§2, L-341`

Ledger `RESULTS-R010-PLUS.md#L91` · Decision record `rounds/R010/P/plus-review.md`

## L-342

**Local spanning-tree counts and simultaneous bounds on gaps**

D · F · written, internal-review, external-statement

Sort primitive speeds x₁&lt;⋯&lt;xᵣ with x₀=0 and put Δ=∏ᵢ(xᵢ−xᵢ₋₁). For each prime let Dₚ sum, over j≥1, r+1 minus the number of represented residues modulo pʲ. These are the minimum real tree product and the maximum total p-adic tree valuation, respectively. Outside the exceptional set, ∏\_{p∈S} p^Dₚ times ∏\_{p∉S} p^max(Dₚ−1,0) is ≪xᵣ^α(∏\_{p∈S} p)^βΔ.

**Hypotheses** Fix r≥2 and α,β&gt;0. S is a finite prime set. Apply L-328 to all pairwise differences off the zero set of a nonzero homogeneous polynomial of bounded degree depending on the fixed parameters. The polynomial itself may depend on S.

**Scope** A separate elementary bound assumes n≤N, max V/gcd V≤N^C and fixed C&gt;0, ε∈(0,1). For suitable ξ,η&gt;0 and any set S₀ of ≤(log N)^(1+ξ) primes, mark ≤N^(2−η) unordered pairs. Every r-tuple of distinct rows avoiding those pairs, divided by its joint gcd, has Δ≥N^(r(1−ε))∏\_{p∈S₀∪T}p^Dₚ for every extra prime set T of product ≤N^ξ.

**Argument** Difference forms are independent precisely on forests. Use adjacent edges for the smallest real product and connect each residue class first at each prime-power level for the largest valuation. The elementary argument counts exceptional gcds and residue classes.

**Evidence** The tree calculation and the order of choices in the elementary bound were reviewed separately. An effective subspace-theorem specialization for individual points was outside the adopted argument.

**Prerequisites** [L-328](r010-plus.md#l-328)

**Related results** [L-313](r010.md#l-313) · [L-319](r010.md#l-319) · [L-329](r010-plus.md#l-329)

**External inputs and comparisons**

- Conditional on Waterloo statement 24, VojtaBothDegrees over the rationals in degree one, with log resolution in characteristic zero for the exceptional-polynomial bound only

**Further use** When applying the elementary estimate to weighted tuples, bound the sum over all completions and all labels for each fixed pair.

**Historical sources**

- `rounds/R010/P/log-forms.md#§5, (5)`
- `rounds/R010/anthropic/log-review.md#§5`
- `rounds/R010/subspace41/population.md#§§1–4, (1)–(4)`
- `rounds/R010/compact/population-review.md#§§1–2`
- `rounds/R010/P/plus-review.md#§2, L-342`

Ledger `RESULTS-R010-PLUS.md#L95` · Decision record `rounds/R010/P/plus-review.md`

## L-343

**Additive structure and exclusive triple hits without multiplicative concentration**

D · J · written, internal-review, finite, counterexample, correction

There are primitive full and thinned planar tables with n=N−1 and, after excluding any ≤10⁻⁷N primes, a set of ≥0.59N rows each carrying a prime outside the exclusion list dividing only that row within the set. Products of these rows determine their multiplicities uniquely. A chosen half-table inside the set contains ≫N³ ordered triples, each with probability ≫N⁻³ of being exactly the three hits in the original table.

**Hypotheses** Start from iR+j with 1≤i≤ℓ, \|j\|≤ℓ, together with 1,…,ℓ. Choose R≡ℓ+1 modulo (ℓ+1)² of sufficiently large fixed polynomial size. For the full table N=2ℓ(ℓ+1)+1. For thinning take ℓ=⌈√N log N⌉ and sample without replacement. The chosen half has ⌈N/2⌉ rows and may depend on the excluded primes.

**Scope** Their ordered additive energies are of orders N³ and N³/(log N)². The full table has liminf G\_N&gt;0 and the thinned table has G\_N→exp(−2). Thus neither contradicts a near-cover assertion. Exclusive hits are asserted on a chosen half.

**Correction or obstruction** The comparison at line 14 holds after integration on the selected primitive directions. It fails pointwise and fails for arbitrary rows even after integration, as the concentric triple 1,2,3 shows on the full table. The O(N⁻³) upper bound requires the large coefficients of (1).

**Argument** Large prime factors separate primitive planar directions. Couple the orbit to two independent phases and count exact three-row events by determinants or sampling. A separate three-block example with large energy violates the radical claim of L-332 if its energy saving is removed.

**Evidence** Review accepts the two constructions with an integral repair. Finite checks include 84,770 unordered primitive triples. Separate reflection examples show that forgetting the root or permuting each prime independently can lose frequency information.

**Related results** [L-305](r008-b.md#l-305) · [L-315](r010.md#l-315) · [L-329](r010-plus.md#l-329) · [L-332](r010-plus.md#l-332)

**Further use** Any argument forcing multiplicative collisions from these tests still needs a consequence of small G\_N.

**Historical sources**

- `rounds/R010/sp_adversary/README.md#§§1–5`
- `rounds/R010/sp_adversary/arithmetic.md#§§1–2`
- `rounds/R010/sp_adversary/exclusive.md#L3–14`
- `rounds/R010/contrarian/sp41-review.md#§§2–5`
- `rounds/R010/sp_bridge/cube-review.md#L38–56`
- `rounds/R010/hodge/unified.md#§4`

Ledger `RESULTS-R010-PLUS.md#L104` · Decision record `rounds/R010/P/plus-review.md`

## R010.sieve

**Arithmetic recursion for losses at seven scales**

C · D · G · written, internal-review, finite

Under the whole-table sparsity and near-cover hypotheses of R009.sparse, liminf n/N≥(0.855+√(2(1−0.855+0.0930791)))/2&gt;0.77252. Under its dispersed-branch assumptions with background, the total mass τ exceeds 0.76208.

**Hypotheses** The subtable in the second estimate retains its original denominator and the first-moment and grid assumptions. All auxiliary dilation lists are fixed before N tends to infinity.

**Scope** The second estimate concerns all rows in the minimal table. Substituting a new radius in the common-window corollary requires a separate check of its cap.

**Argument** Compute the density of integers avoiding a finite list of divisors by recursion on prime divisibility. Keep the savings at seven additional radii, rounding each down.

**Evidence** Two checks verify the recursion and the downward rounding. One reconstructs the 1,120 multipliers by their factor products.

**Prerequisites** [R009.residue](r009.md#r009residue) · [R009.sparse](r009.md#r009sparse)

**Used in** [R010.dyadic](r010-plus.md#r010dyadic)

**Further use** The same small-mass estimate enters the heavy-layer case of R010.dyadic.

**Historical sources**

- `research/advisor/rounds/R010-sieve.md#§§1–4, (S1)–(S5)`
- `rounds/R011/sieve/review.md#§2`
- `rounds/R011/dilation/sieve-review.md#§5`
- `research/advisor/rounds/check_r010_dyadic.py`

## R010.dyadic

**Integral improvement over the pointwise factor one half**

C · D · written, internal-review

Use S from R009.residue in each row and write T₂=∑ᵥ∫(2\|S\|−\|S∪S\[2\]\|) dx over \|x\|≤ρᵥ. Let L(s) be total length minus union length at scale s. Then liminf(T₂−L(1/2))≥59/43008000&gt;10⁻⁶. If the half-scale length in each 2-adic valuation layer is ≤1/80, the finite-table difference exceeds 10⁻⁵.

**Hypotheses** For the limit require linear pair sparsity, ρᵥ≤1/(Nv) and 0.59≤∑ᵥ2vρᵥ≤1. For the finite bound retain the mass range and 2vρᵥ&lt;1, allowing arbitrary height and pair distribution.

**Scope** The finite bound requires every layer to be light. The asymptotic gain still permits pointwise equality at the old coefficient.

**Argument** Translate lower valuation layers by half a period. Count both orders of the first encounter, then project the centres of a heavy layer and apply a second-moment bound.

**Evidence** Two checks follow the two encounter orders, equality of projected multiplicities, distinct real lifts and both endpoint inequalities.

**Prerequisites** [R009.residue](r009.md#r009residue) · [R010.sieve](r010-plus.md#r010sieve)

- [R010.sieve](r010-plus.md#r010sieve) Only the small-mass inequality (S5) is used when a layer is heavy.

**Further use** This answers the integrated gain question for the two target masses 0.855 and 0.595.

**Historical sources**

- `research/advisor/rounds/R010-dyadic.md#(1)–(9)`
- `rounds/R010/unions/gain.md#(G1)–(G4)`
- `rounds/R011/sieve/review.md#§3`
- `rounds/R011/dilation/sieve-review.md#§5`

## R010.common

**One large subtable before the choice of excluded primes**

C · D · F · written, internal-review

For fixed γ&gt;0 and 0&lt;ε&lt;1 there are c,ρ,λ,ξ&gt;0 such that G\_N&lt;c gives either ≥ρN² ordered distinct pairs of height &lt;N^(3+γ), or a set Y of ≥λN original rows. For each set S of ≤(log N)^(1+ξ) primes, all but o(N²) ordered distinct pairs a,b in Y have L≥N^(3+γ/2) and min(B\_S(a,b),B\_S(b,a))≥L^(1−ε).

**Hypotheses** Assume the rational-point inequality and log resolution of L-337. Take sufficiently large N and arbitrary original height. B\_S(a,b) is the product of primes p outside S with νₚ(a)−νₚ(b)=1. The error bound is uniform in S.

**Scope** The set Y is fixed first. The exceptional pairs can vary with S. The statement does not prescribe Y in advance. This historical argument inherits the conditional input of L-337. The later L-452 supplies the first branch for sufficiently small c.

**Argument** Remove primes with large incidence or valuation cost, choose a common neighbour, and control the remaining gcd losses at both endpoints.

**Evidence** The R011 check covers the original argument and the quantifier order, invoking L-337 and L-310. The further multirow proposal in its second section is outside that check.

**Prerequisites** [L-310](r010.md#l-310) · [L-337](r010-plus.md#l-337)

- [L-337](r010-plus.md#l-337) The near-cover alternative in the historical argument uses the indicated rational-point inequality. This dependence carries over to the common subtable.

**Related results** [L-452](r017.md#l-452)

**External inputs and comparisons**

- Conditional on the Waterloo statement 24 rational-point specialization used in L-337, with log resolution in characteristic zero

**Further use** If the first count is o(N²), one may restore 3+γ in the second branch by discarding those exceptional pairs.

**Historical sources**

- `rounds/R010/P/common-rows.md#§§1–4, (1)–(4)`
- `rounds/R011/common/review.md#§1`

[Guide](../../THEOREM_INDEX.md) · [Directory](README.md#r010-plus) · [Previous](r010.md) · [Next](r011.md)
