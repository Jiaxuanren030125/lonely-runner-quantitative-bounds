# R016 · Resultants, return times and the single-axis endpoint

[Guide](../../THEOREM_INDEX.md) · [Directory](README.md#r016-supplements) · [Previous](r016.md) · [Next](r017.md)

[R016.axis](r016-supplements.md#r016axis) · [R016.resultant](r016-supplements.md#r016resultant) · [R016.endpoint](r016-supplements.md#r016endpoint) · [R016.D1](r016-supplements.md#r016d1) · [R016.shadow](r016-supplements.md#r016shadow) · [R016.near](r016-supplements.md#r016near) · [R016.window](r016-supplements.md#r016window) · [R016.projection](r016-supplements.md#r016projection) · [R016.proposals](r016-supplements.md#r016proposals) · [R016.peel](r016-supplements.md#r016peel)

See the [notation and scope](../../THEOREM_INDEX.md#conventions) and [classification key](../../THEOREM_INDEX.md#classification). Source identifiers refer to historical records. File fingerprints and decision references appear in the [locator table](../historical-locators.csv).

## R016.axis

**Two product counts in a single-axis lattice**

C · D · written, internal-review, finite

At saturation, after fixing a genuine lattice generator and one tag, the unit set has size at most N^(2/3+o(1)). Keeping original row multiplicities forces at least N^(2−o(1)) long-product collisions, while the upper bound is N^(11/6+o(1)). This excludes the endpoint for the truncated single-axis argument.

**Hypotheses** Use the low-energy, fixed polynomial-height single-axis setup of L-437 with its harmonic truncation, genuine generator and row labels. The scarcity scale in the endpoint argument is N^(5/2−o(1)).

**Scope** No assertion is made for arbitrarily chosen vectors on each line or for the unrestricted three-row application below exponent 5/2.

**Argument** Extend the generator to an oriented basis. Use an eighth moment on the reduced unit group for short products, then count collisions by primitive height for the longer products.

**Evidence** The supplement checks reduction at composite moduli and generator multiplicities. The finite reconstruction also covers 187,304 modular cases.

**Prerequisites** [L-437](r016.md#l-437)

- [L-437](r016.md#l-437) This use concerns a single axis and is independent of D1.

**Used in** [R016.D1](r016-supplements.md#r016d1) · [R016.near](r016-supplements.md#r016near)

**Further use** Retain the original row multiplicity when transferring the argument to a prescribed group.

**Historical sources**

- `research/advisor/rounds/R016-axis.md#§§2–5`
- `research/advisor/rounds/R016-critical.md#§6`
- `rounds/R016-supplement/Leader.md#§§2 and 6`

Decision record `rounds/R016-supplement/Leader.md`

## R016.resultant

**Two common points in the biquadratic resultant**

C · D · J · written, internal-review, correction

For sufficiently large N there is an absolute c&gt;0 such that G\_N&lt;c forces at least cN² ordered distinct pairs in V with L&lt;N^2.90718. The same exponent applies to the structured-complement and extracted-remainder variants of L-435 with their own constants.

**Hypotheses** n≤N. No restriction on gcd or original height for the whole table. Use full congruence-lattice bases for both projections if the two resultant bounds are interchanged.

**Scope** The later whole-table exponent 2.856 is stronger. Neither conclusion gives the linear threshold for every half-table.

**Correction or obstruction** One full lattice basis suffices in one orientation only. Swapping the bounds requires the other lattice basis as well.

**Argument** A resultant through zero and infinity bounds q by O(N^(4ζ)R³). With ζ=0.38 the two-curve obstruction has exponent 2.66&lt;2.814. Reset the four-row section parameter to k=500.

**Evidence** The supplement checks the new resultant, both surface interfaces and the revised parameters, retaining earlier prerequisites.

**Prerequisites** [L-432](r016.md#l-432) · [L-433](r016.md#l-433) · [L-434](r016.md#l-434) · [L-435](r016.md#l-435)

**Used in** [R016.endpoint](r016-supplements.md#r016endpoint)

**Related results** [L-452](r017.md#l-452)

**Further use** Keep the integral basis condition on whichever axis gives the determinant lower bound.

**Historical sources**

- `research/advisor/rounds/R016-resultant.md#§§2–5`
- `rounds/R016-supplement/Leader.md#§§1 and 3`
- `rounds/R016/P/height.md#A, C and (8)`

Decision record `rounds/R016-supplement/Leader.md`

## R016.endpoint

**Endpoint exclusion using a designated pair**

C · D · written, internal-review

Put b₀=3−(3/5)(2/√3−1). For some b&lt;b₀ and c&gt;0, all sufficiently large tables with n≤N and G\_N&lt;c have at least cN² ordered distinct pairs of height L&lt;N^b. No numerical gap below b₀ is specified.

**Hypotheses** The endpoint proof uses actual triple weights, a fixed completion capacity per time for a designated pair and the original coefficient truncations. No D1 input is required at b₀.

**Scope** Allowing only N^o(1) capacity for the designated pair loses the deletion argument. The proof yields a vanishing integral without a rate.

**Argument** Delete narrow divisor ranges on actual difference labels before extracting a saturated scale. At equality the remaining label exponent would be one of the deleted values.

**Evidence** The supplement identifies the fixed capacities for each class of actual weights and gives the limiting contradiction.

**Prerequisites** [R016.resultant](r016-supplements.md#r016resultant)

**Related results** [L-452](r017.md#l-452)

**Further use** For this route distinguish the constants for one designated pair from the subpower capacities for other pairs.

**Historical sources**

- `research/advisor/rounds/R016-critical.md#§§1–5`
- `rounds/R016-supplement/Leader.md#§4`
- `rounds/R016/qrecover/bridge.md#§3`

Decision record `rounds/R016-supplement/Leader.md`

## R016.D1

**Conditional whole-table exponent below five halves**

C · D · F · written, internal-review

Assuming D1 there is some b&lt;5/2 for which every sufficiently large near-cover with G\_N&lt;c has ≥cN² ordered distinct pairs of height L&lt;N^b, for some c&gt;0. The exponent may depend on k in the structured-complement version and on the sequence for an extracted remainder.

**Hypotheses** n≤N. D1 is the zero-boundary rational-point height inequality h\_K≤εh\_A+O(1) off a proper closed set on the stipulated varieties, using a big divisor A.

**Scope** The single-axis argument alone does not yield this whole-table improvement. No explicit b&lt;5/2 is supplied.

**Argument** Use the fixed-capacity deletions at exponents 1/2, 3/4 and 1, along with the conditional small-diagonal estimate and the truncated single-axis exclusion.

**Evidence** The supplement checks the implication with D1 retained as an input. It does not verify D1.

**Prerequisites** [L-436](r016.md#l-436) · [R016.axis](r016-supplements.md#r016axis)

**Related results** [L-452](r017.md#l-452) · [R016.endpoint](r016-supplements.md#r016endpoint) · [R016.near](r016-supplements.md#r016near)

**External inputs and comparisons**

- Conditional D1, Waterloo statement 24, bounded-degree Vojta inequality specialized to rational points and zero boundary

**Further use** The two-structure version below can be used only if its own assumptions are met.

**Historical sources**

- `rounds/R016-supplement/Leader.md#§§1, 2 and 4`
- `rounds/R016/tensor/diagonal.md#§2, (D1)`
- `research/advisor/rounds/R016-critical.md#§§1–6`

Decision record `rounds/R016-supplement/Leader.md`

## R016.shadow

**Avoidance time from a speed-band estimate**

C · D · G · written, internal-review, finite

For n≥exp(exp(100)), the fraction of times with all distances strictly greater than 0.5000005/n is &gt;0.0014. At the auxiliary radius s₀/(2n) of the proof, the avoidance fraction g and integrated excess overlap O cannot simultaneously satisfy g≤0.002037 and O≤0.00000831.

**Hypotheses** No gcd or original height restriction. The second inequality uses the auxiliary width in the reviewed speed-band argument, separately from the first radius.

**Scope** This improves the time fraction 0.001156 at the same radius in L-240. It does not change the statement at radius 0.505/n in L-201.

**Argument** Allocate overlapping outer intervals by their right endpoints, apply a one-sided maximal-function estimate and transfer the cost to the existing row certificate.

**Evidence** The review checks the transfer and the partition of 17,235 accepted and 76 empty cells. It reprices 24 rows and reuses the rest of the underlying optimization.

**Prerequisites** [L-201](r004-h.md#l-201) · [L-240](r006.md#l-240)

**Used in** [R016.near](r016-supplements.md#r016near) · [R016.window](r016-supplements.md#r016window)

**Further use** Use the two auxiliary cutoffs as a pair in the return-time argument.

**Historical sources**

- `research/advisor/rounds/R016-shadow.md#§§2–4`
- `rounds/R016-supplement2/Leader.md#§§1–2 and 6`
- `rounds/R004/RowCharge/proof.md`

Decision record `rounds/R016-supplement2/Leader.md`

## R016.near

**An unconditional sub-5/2 exponent with two structures**

C · D · written, internal-review

Fix k. There exist bₖ&lt;5/2, η&gt;0 and N₀ such that, for N≥N₀ and G\_N&lt;η, at least ηN² ordered distinct pairs inside A satisfy L&lt;N^bₖ under the two structural conditions.

**Hypotheses** V=A⊔B, n≤N, \|B\|≤N/2, \|V∖U\|≤0.501016N and \|B∖U′\|≤ηN. Each of U,U′ is a union of at most k translated integer progressions of rank ≤k and volume ≤kN. They may differ.

**Scope** The exponent gap is unspecified. The extracted-remainder statement requires limsup \|X\|/N≤0.501016 and gives an exponent for that sequence only.

**Argument** Use the single-axis endpoint on a two-time return. The resulting index m≥491 forces the avoidance and overlap bounds forbidden by the speed-band estimate.

**Evidence** The second supplement checks the earlier 0.50057669 variant and the relaxed 0.501016 threshold. No D1 assumption enters this implication.

**Prerequisites** [L-444](r016.md#l-444) · [R016.axis](r016-supplements.md#r016axis) · [R016.shadow](r016-supplements.md#r016shadow)

**Related results** [R016.D1](r016-supplements.md#r016d1) · [R016.window](r016-supplements.md#r016window)

**Further use** Distinguish the second structure on the complement from the smaller uncovered fraction in the single-window claim.

**Historical sources**

- `research/advisor/rounds/R016-return.md#§§2–4`
- `rounds/R016-supplement/Leader.md#§5`
- `rounds/R016-supplement2/Leader.md#§§1 and 3`

Decision record `rounds/R016-supplement2/Leader.md`

## R016.window

**One common near-covering window**

C · D · written, internal-review

For fixed k and τ&gt;0 there exist η,C&gt;0 and N₀ such that for N≥N₀ and G\_N&lt;η a single W=V∩d\[CN\] satisfies \|W\|&gt;0.508N and G\_N(W)&lt;τ. Every Z⊆V missing at most N/2 rows then contains &gt;0.008N members of this same W.

**Hypotheses** n≤N, d is a positive integer and \|V∖U\|≤0.5000006N for a union U of ≤k translated integer progressions of rank ≤k and volume ≤kN.

**Scope** The weaker uncovered fraction 0.501016 in the two-structure statement is unavailable here. The same window is obtained without a hypothesis about pair scarcity.

**Argument** Use the band estimate at background mass at most one half and a half-scale overlap deduction in the two-time first-moment calculation.

**Evidence** The second supplement checks the separate window argument. It needs the more restrictive 0.5000006 bound.

**Prerequisites** [L-430](r016.md#l-430) · [R016.shadow](r016-supplements.md#r016shadow) · [R009.residue](r009.md#r009residue)

- [R009.residue](r009.md#r009residue) The proof uses the half-scale overlap deduction from the earlier comparison.

**Related results** [R016.near](r016-supplements.md#r016near)

**Further use** The intersection bound yields at least 0.00006N² ordered distinct pairs of height at most CN in each eligible Z for sufficiently large N.

**Historical sources**

- `research/advisor/rounds/R016-return.md#§6`
- `rounds/R016-supplement2/Leader.md#§§1 and 3`
- `rounds/R015/qall/half.md`

Decision record `rounds/R016-supplement2/Leader.md`

## R016.projection

**A multiplicity obstruction on the abstract ratio array**

D · J · written, internal-review, counterexample

In the first projection of the screened S1 array, the normalized determinant between parameters (u,v) and (u′,v′) is (uv′−u′v)(vv′−uu′). For each fixed column at most 4⌊√K⌋ other columns have absolute normalized determinant at most K.

**Hypotheses** The screened primitive parameters, fixed projection and fixed linear functional of the ratio model are essential.

**Scope** This tests a model. It does not realize a common-time integer-speed table or refute the designated-pair theorem.

**Correction or obstruction** A true lattice generator in S1 does not by itself supply enough short multipliers or repeated large tags.

**Argument** Bound the first determinant factor by the square root of the product and count at most two partners per fixed signed value.

**Evidence** The second supplement accepts the single-projection obstruction. Its three-projection aggregate extension is separately marked pending.

**Related results** [R016.axis](r016-supplements.md#r016axis)

**Further use** A transfer must account for changing tags across lattices and the multiplicities of original row indices.

**Historical sources**

- `research/advisor/rounds/R016-sharp-test.md`
- `rounds/R016-supplement2/Leader.md#§§1 and 5`
- `rounds/R016/tensor/sharp.md#S1`

Decision record `rounds/R016-supplement2/Leader.md`

## R016.proposals

**Further parameter changes awaiting review**

H · written, finite

Proposed refinements replace the avoidance fraction by &gt;0.001435 at radius 0.5000005/n, the single-window cap by 0.50000063N and the two-structure cap by 0.5010287N. A separate proposed count over all three projections of S1 is O(K(1+log T)).

**Hypotheses** Use the respective large-n, one-structure, two-structure or screened-ratio hypotheses, with T the parameter scale and K the bound on normalized determinants in the last estimate.

**Scope** These are proposals outside the accepted scope of the second supplement.

**Argument** Change the first removal fraction for the numerical tests and sum explicit factorized determinants for the model.

**Evidence** The arithmetic checks are finite. The supplement expressly reserves these further claims for a separate review.

**Related results** [R016.shadow](r016-supplements.md#r016shadow) · [R016.near](r016-supplements.md#r016near) · [R016.window](r016-supplements.md#r016window) · [R016.projection](r016-supplements.md#r016projection)

**Further use** The reviewed thresholds remain 0.0014, 0.5000006 and 0.501016 in their respective statements.

**Historical sources**

- `rounds/R016-supplement2/Leader.md#§§4–6`

Decision record `rounds/R016-supplement2/Leader.md`

## R016.peel

**Separating the structured background from the full remainder**

D · written, internal-review

On the dispersed branch of a minimal near-cover write W=R⊔B after passing to a subsequence. Increasing fixed finite unions of translated boxes approximate B up to a vanishing fraction. Then E₊(R)=o(N³), lim \|R\|/N≥0.500000334084 and R meets each set S with \|S+S\|=O(N) in o(N) rows. For the retained R count Z and admissible fixed-grid hit tests F of B, E\[FZ\]=E\[F\]E\[Z\]+o(1).

**Hypotheses** Use the extracted actual table of L-133, L-310 and the dispersed alternative of L-136. Divide out the common factor before the argument if necessary. Preserve N and choose the slowest representative in all R before restrictions.

**Scope** The remainder comes from this extraction. It is not a prescribed subset. The comparison is a first moment and does not imply joint independence.

**Argument** Remove boxes successively. A positive remaining density of additive quadruples forces another fixed-complexity box. Apply fixed-rank transfer on each prefix, then the stopping estimate.

**Evidence** The height and centre audit checks the prefix limits, normalization and the mass of the actual remainder. It relies on the earlier transfer arguments.

**Prerequisites** [L-96](r004-c.md#l-96) · [L-133](r004-e.md#l-133) · [L-136](r004-e.md#l-136) · [L-240](r006.md#l-240) · [L-266](r008-a.md#l-266) · [L-310](r010.md#l-310) · [L-397](r014.md#l-397) · [L-416](r015.md#l-416) · [L-417](r015.md#l-417) · [L-428](r016.md#l-428) · [L-429](r016.md#l-429) · [R004.centres](r004-g.md#r004centres)

- [L-397](r014.md#l-397) The removal argument supplies the remainder. The numerical exponent in the earlier alternative is unnecessary.

**Used in** [L-430](r016.md#l-430) · [L-435](r016.md#l-435) · [L-444](r016.md#l-444) · [L-445](r016.md#l-445) · [L-452](r017.md#l-452) · [L-464](r018.md#l-464) · [L-479](r019.md#l-479) · [R018.background](r018-supplement.md#r018background) · [R018.union](r018-supplement.md#r018union)

**Related results** [L-422](r015.md#l-422) · [L-430](r016.md#l-430) · [L-435](r016.md#l-435)

**Other ingredients**

- R015 normalization of a fixed family of translated boxes
- R015 strengthened comparison at the L-266 radius

**External inputs and comparisons**

- Balog–Szemerédi–Gowers theorem
- Freiman inverse theorem in the integers

**Further use** The very same R is used when computing the common-time statistics of L-479 and L-483.

**Historical sources**

- `rounds/R016/P/height.md#§§2–3, (4)–(8)`
- `rounds/R016/qstrip/centers-height.md#§§3–4`
- `rounds/R016/Leader.md#§1`
- `rounds/R014/energy/onebox-v2.md#§2`
- `rounds/R015/P/progression.md#§§3–4`

Decision record `rounds/R016/Leader.md`

[Guide](../../THEOREM_INDEX.md) · [Directory](README.md#r016-supplements) · [Previous](r016.md) · [Next](r017.md)
