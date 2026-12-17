# R018 · Mirror records, actual blockers and random partitions

[Guide](../../THEOREM_INDEX.md) · [Directory](README.md#r018-supplement) · [Previous](r018.md) · [Next](r019.md)

[R018.right](r018-supplement.md#r018right) · [R018.fast](r018-supplement.md#r018fast) · [R018.labels](r018-supplement.md#r018labels) · [R018.flip](r018-supplement.md#r018flip) · [R018.background](r018-supplement.md#r018background) · [R018.union](r018-supplement.md#r018union) · [R018.monotone](r018-supplement.md#r018monotone) · [R018.mirror](r018-supplement.md#r018mirror) · [R018.colour](r018-supplement.md#r018colour) · [R018.joint](r018-supplement.md#r018joint) · [R018.rectangle](r018-supplement.md#r018rectangle) · [R018.thin](r018-supplement.md#r018thin) · [R018.small](r018-supplement.md#r018small) · [R018.random](r018-supplement.md#r018random) · [R018.reversal](r018-supplement.md#r018reversal) · [R018.node](r018-supplement.md#r018node) · [R018.question](r018-supplement.md#r018question)

See the [notation and scope](../../THEOREM_INDEX.md#conventions) and [classification key](../../THEOREM_INDEX.md#classification). Source identifiers refer to historical records. File fingerprints and decision references appear in the [locator table](../historical-locators.csv).

## R018.right

**A single observation at each exposed right endpoint**

D · written, internal-review

On a minimal subsequence from a failure of H, sum −j b Pᵧ(u)/(Ny) over the eligible fast pairs x,y and all their exit indices m. The result exceeds a fixed c&gt;0. Here j assigns a gap in the fast complement to its exiting row and tests slow avoidance at that very instant, b retains the slowest probe at its centre and Pᵧ is the odd difference of two clipped linear functions.

**Hypotheses** Use the cut in L-464 and the endpoint conventions in the index. Require x∤my and L(x,y)&gt;D\_N N for D\_N tending sufficiently slowly to infinity. With a vanishing slow fraction one may omit its test and shrink a fixed inner band of probes.

**Scope** The sign favours probes approaching their centre. The shrinkage needs sparse low pairs from the full candidate probe set into the minimal table. Representatives are chosen in the original probe set.

**Argument** Compare narrow and wide occupation counts. Integrate their compact odd primitive over actual gaps and pair the two orientations by reflection.

**Evidence** The review checks the endpoint sign, the order of truncations, the slow fraction and the two shrinkage cases. The companion test verifies 566 finite integral identities.

**Prerequisites** [L-416](r015.md#l-416) · [L-460](r018.md#l-460) · [L-464](r018.md#l-464)

**Used in** [R018.fast](r018-supplement.md#r018fast) · [R018.flip](r018-supplement.md#r018flip) · [R018.background](r018-supplement.md#r018background) · [R018.union](r018-supplement.md#r018union)

**Related results** [L-462](r018.md#l-462) · [L-463](r018.md#l-463) · [R018.fast](r018-supplement.md#r018fast)

**Further use** To count actual blockers, retain the unshifted right endpoint and separate all integer lifts.

**Historical sources**

- `research/advisor/rounds/R018-right.md#§§1–5, (1)–(4)`
- `rounds/R018-supplement/review-right.md#§§1–3`
- `rounds/R018-supplement/Leader.md#§2`

Decision record `rounds/R018-supplement/Leader.md`

## R018.fast

**Fast-complement tests and the cost of removing the probe mask**

D · written, internal-review

With retained probes a positive normalized discrepancy persists for a mark using the fast complement alone, formed from its gap ownership and finitely many rational shifts all to one side. With all probe indices one may instead weight the ends of the gap by truncated geometric sums of exponential averages. The wide-window comparison for unmasked probes holds exactly when the proportion of centre weight above multiplicity B vanishes as B→∞ after the upper limit in N.

**Hypotheses** The minimal subsequence and cut of R018.right. For the tail criterion only, use a fixed real band, probe radii in \[3/4,1\] and weight 1/(Ny) per index of y.

**Scope** The shifted test need not identify a blocker at the original endpoint. Failure of the multiplicity criterion by itself says nothing about the sign of the unmasked discrepancy.

**Argument** Use the derivative of the one-sided exponential average on each gap. Split high-multiplicity centres from the bounded part for the separate tail criterion.

**Evidence** The review distinguishes the one-sided shifted conclusion from the two-ended average and checks the separate limiting orders.

**Prerequisites** [L-412](r015.md#l-412) · [L-416](r015.md#l-416) · [L-460](r018.md#l-460) · [L-463](r018.md#l-463) · [R004.centres](r004-g.md#r004centres) · [R018.right](r018-supplement.md#r018right)

**Further use** The unshifted test suffices for the actual third-row witnesses.

**Historical sources**

- `research/advisor/rounds/R018-fast.md#§§1–5`
- `research/advisor/rounds/R018-right.md#§6`
- `rounds/R018-supplement/review-right.md#§§1 and 4–5`

Decision record `rounds/R018-supplement/Leader.md`

## R018.labels

**Joint distribution of two denominator and residue labels**

D · J · written, internal-review, correction

For fast x,y put t=(m+1/N)/x, h the nearest integer to yt and u=N(yt−h). Count 0≤m&lt;x with x∤my and u∈I by the label (gcd(m,x), gcd(h,y), m mod A, h mod B), dividing by x. Compare with \|I\|/N times the label law of independent uniform indices modulo x,y. The sum over high pairs of the supremum over A,B,I of the ℓ¹ error is o(N).

**Hypotheses** At most N rows in a fixed positive ratio band. L(x,y)&gt;D\_N N with D\_N→∞. I⊆\[−M,M\] is an interval, M fixed. Put H₀=x/(N gcd(x,y)). A divides x, B divides y and lcm(A,B)≤H₀ exp(−(log log H₀)³).

**Scope** The estimate averages the error over pairs. It is unavailable with unrestricted moduli or arbitrary numerator colours.

**Correction or obstruction** In the short-interval estimate of the original §2 use 2δ/N+O(1/q) for the full ℓ¹ error, q=x/gcd(x,y). The single δ/N term misses one mass.

**Argument** Keep every lift of the coprime difference label. Retain its local unit after division by the full prime power and use two consecutive Bonferroni bounds.

**Evidence** The review verifies the unit digits, the aggregate errors and 3,364 finite modulus choices. The factor of two leaves the limiting estimate unchanged.

**Prerequisites** [R004.centres](r004-g.md#r004centres)

**Used in** [R018.flip](r018-supplement.md#r018flip) · [R018.background](r018-supplement.md#r018background) · [R018.union](r018-supplement.md#r018union)

**Further use** Subtract any bounded function of these labels when comparing two mirror intervals.

**Historical sources**

- `research/advisor/rounds/R018-fibre.md#§§1–2, (1)–(2)`
- `rounds/R018-supplement/review-fibre.md#§§1–2 and 6`
- `rounds/R018-supplement/Leader.md#§2`
- `rounds/R004/AntiCover/folded-pairs.md#§2, (3)`

Decision record `rounds/R018-supplement/Leader.md`

## R018.flip

**Matching opposite signs for the same two rows**

D · written, internal-review

A fixed positive fraction of the N² scale of ordered pairs has at least c x/N disjoint matches of actual indices with identical labels, opposite signs of u and \|u₊+u₋\|=o(1). A real third row v prevents x from opening the positive-side gap and leaves the negative-side endpoint exposed. At the positive endpoint the three centres differ, L(y,v)&gt;D\_N N and L(x,v)≥N/2.

**Hypotheses** The original retained test R018.right and preselected moduli of R018.labels. Use \|u\| bounded away from 0 and M, with M fixed. Assign weight 1/(Nx) per match and choose one blocker.

**Scope** One can retain positive total weight and O(N⁻²) completion weight for each fixed pair of rows in any two slots. The probe may lie outside the original radius and the observation times differ.

**Argument** Match within symmetric bins and delete a single threshold bin for each denominator. Thicken the endpoint in time and bound the multiplicity of distinct centres.

**Evidence** The audit checks both the two-slot capacity and the additional window argument for the alternative. The matching need not persist if the endpoint is moved.

**Prerequisites** [L-312](r010.md#l-312) · [L-412](r015.md#l-412) · [L-459](r018.md#l-459) · [R004.centres](r004-g.md#r004centres) · [R018.right](r018-supplement.md#r018right) · [R018.labels](r018-supplement.md#r018labels)

**Related results** [R018.union](r018-supplement.md#r018union)

**Further use** Either many probe and exit pairs have L≤N² exp(3(log log N)³), or one can choose the moduli so that the third pair also exceeds a slowly growing multiple of N.

**Historical sources**

- `research/advisor/rounds/R018-fibre.md#§§3–4`
- `rounds/R018-supplement/review-fibre.md#§§3–5`

Decision record `rounds/R018-supplement/Leader.md`

## R018.background

**Cancellation after summing over structured exits**

D · written, internal-review

Let B be the structured part of the complement C. For the retained high pairs with x∈B, the normalized signed sum of jᴮ b Pᵧ(u)/(Ny) restricted to \|u\|&gt;θ\_d is o(1). Here d is the reduced probe denominator, θ\_d is y divided by the least multiple of d in C, and θ\_d=0 if there is no such multiple. One may further restrict \|u\| to a fixed bounded interval.

**Hypotheses** The cut and fixed truncations of R018.right. jᴮ counts the exit within B alone. Use the original representatives from all probes in Y.

**Scope** The sum combines structured exits before cancellation. Neither a pairwise bound nor a replacement of jᴮ by ownership in all of C follows.

**Argument** Apply the retained first moment separately to subfamilies of the dispersed remainder. Express fixed Boolean tests on the represented denominators using unions and intersections.

**Evidence** The check retains the bounded mirror intervals and the fixed probe mask. It verifies the use of the first moment for subfamilies separately from the whole-table mean.

**Prerequisites** [L-417](r015.md#l-417) · [L-428](r016.md#l-428) · [L-429](r016.md#l-429) · [R018.right](r018-supplement.md#r018right) · [R018.labels](r018-supplement.md#r018labels) · [R016.peel](r016-supplements.md#r016peel)

**Used in** [R018.union](r018-supplement.md#r018union)

**Further use** The structured sum and the residual label law supply the two reference terms for the blocker union.

**Historical sources**

- `rounds/R018-supplement/background.md#§§1–5`
- `rounds/R018-supplement/review-background.md#§§1–4`
- `rounds/R016/P/height.md#§§2–3, (4)–(7)`

Decision record `rounds/R018-supplement/Leader.md`

## R018.union

**A positive discrepancy for the union of actual blockers**

D · written, internal-review

At an eligible exit take as reference its gap ownership inside the structured part B if x∈B, otherwise its slowest-centre status in C. Subtract ownership in C. This difference is zero or one and its signed sum with weight b Pᵧ(u)/(Ny) exceeds a fixed c&gt;0. A positive total weight survives with three different centres, a blocker v satisfying N‖vt‖≤1−δ, and all three pair heights &gt;D\_N N.

**Hypotheses** Use the original cut of R018.right, exclude x∣my, and restrict θ\_d+δ≤\|u\|≤M−δ for small fixed δ&gt;0. D\_N tends to infinity sufficiently slowly. Count a blocked record once.

**Scope** The probe is only within M/N. This lower bound on three witness heights does not improve the upper bound for many pairs of the full table. It does not give a complete three-row section.

**Argument** Add the two cancelling reference sums. Remove common centres, low pairs and boundary contacts by integrating the multiplicities of thickened records.

**Evidence** The review checks the deletion cost and the two-slot bound. A finite test covers 1,683 tables. In the structured case the opposite record may change rows.

**Prerequisites** [L-312](r010.md#l-312) · [L-412](r015.md#l-412) · [L-429](r016.md#l-429) · [L-459](r018.md#l-459) · [R018.right](r018-supplement.md#r018right) · [R018.labels](r018-supplement.md#r018labels) · [R018.background](r018-supplement.md#r018background) · [R016.peel](r016-supplements.md#r016peel)

**Used in** [L-483](r019.md#l-483) · [R018.mirror](r018-supplement.md#r018mirror) · [R018.joint](r018-supplement.md#r018joint) · [R018.thin](r018-supplement.md#r018thin) · [R018.small](r018-supplement.md#r018small)

**Related results** [R018.flip](r018-supplement.md#r018flip)

**Further use** Select one blocker per retained positive record. With weights 1/(Nx), each fixed pair in two prescribed slots has total completion weight O(N⁻²).

**Historical sources**

- `rounds/R018-supplement/union.md#§§1–5, (1)–(2)`
- `rounds/R018-supplement/review-union.md`
- `rounds/R018-supplement/Leader.md#§§1–2`
- `rounds/R016/P/height.md#(5)`

Decision record `rounds/R018-supplement/Leader.md`

## R018.monotone

**Upward-closed filters on the probe denominators**

D · J · written, internal-review, counterexample

Let Y contain at most N rows far from the fixed boxes of L-428. For each y retain an upward-closed subset of its divisors as reduced denominators, with each denominator assigned to at most one row. For a box test F and retained count Uᵧ,ᵣ of width r/N, the sum over y of sup₀≤ᵣ≤B \|E\[F Uᵧ,ᵣ\]−E\[F\]E\[Uᵧ,ᵣ\]\| is o(1) for fixed B.

**Hypotheses** Use the full separation, lattice and marking hypotheses of L-428. Each Boolean combination has fixed complexity and is restricted first to the same mutually exclusive upward-closed parent filters.

**Scope** Disjointness alone permits parity filters with positive absolute replacement cost. That example refutes a step of the argument, leaving other possible proofs of a broader conclusion open.

**Correction or obstruction** The absolute replacement estimate preceding (4) cannot be used for arbitrary disjoint denominator filters.

**Argument** Compare the retained counts under prime multiplication and transfer the first moment using the one-sided inclusion of divisor sets.

**Evidence** The separate check covers the order of limits and supplies the parity obstruction at the level of the disputed estimate.

**Prerequisites** [L-428](r016.md#l-428)

**Used in** [R018.mirror](r018-supplement.md#r018mirror) · [R018.colour](r018-supplement.md#r018colour)

**Further use** Use this extension to keep a probe fixed while matching records on the two sides.

**Historical sources**

- `rounds/R018-supplement/monotone.md#§§1–3, (1)–(5)`
- `rounds/R018-supplement/review-monotone.md#§§1–4`

Decision record `rounds/R018-supplement/Leader.md`

## R018.mirror

**Keeping one probe and one divisibility direction**

D · written, internal-review

If the structured exits supply positive mass in R018.union, an opposite record can retain y with \|x₋−x₊\|/T+\|u₋+u₊\|=o(1). For the reduced probe denominators choose in advance d₋∣d₊ or d₊∣d₋. The larger divided by the smaller is ≤(log N)^{o(1)} and its least prime factor tends to infinity whenever it exceeds one.

**Hypotheses** T is the fast speed scale in the cut. Keep the original slowest-probe rule. At most a fixed number of upward-closed filters per probe can be prescribed before matching.

**Scope** The two directions may require different matches. Neither equality of denominators nor equality of exit rows follows.

**Argument** Replace one endpoint jump by a short translated test, then use the first moment for upward-closed filters and match on the divisor order.

**Evidence** The review preserves the conditional role of the structured contribution and the order of the finite filters.

**Prerequisites** [R018.union](r018-supplement.md#r018union) · [R018.monotone](r018-supplement.md#r018monotone)

**Used in** [R018.colour](r018-supplement.md#r018colour) · [R018.joint](r018-supplement.md#r018joint)

**Further use** To retain a residue on a fixed exit as well, a separate counting argument is needed.

**Historical sources**

- `rounds/R018-supplement/mirror.md#§§1–5, (1)`
- `rounds/R018-supplement/review-mirror.md`
- `rounds/R018-supplement/Leader.md#§2`

Decision record `rounds/R018-supplement/Leader.md`

## R018.colour

**Rectangular tests with an exit residue mark**

D · written, internal-review

Fix K≥1. At each structured fast exit x allow any subset of residues of m modulo gcd(x,K). In a bounded symmetric pair of probe intervals the signed difference of the retained opposite counts, divided by NT, is o(1), uniformly over these marks, over bounded probe weights of modulus ≤1 and over the permitted upward-closed filters.

**Hypotheses** The original cut and structural gap ownership. Use \|u\|&gt;θ\_d with fixed bounded \|u\| interval in (0,M). The choice of residues for x is independent of the current y. T is the fast speed scale.

**Scope** The estimate sums over x and y before taking absolute value. It does not imply cancellation inside each pair.

**Argument** Read the full last lattice coordinate modulo the product of the box denominator and gcd(x,K). Separate close common centres before passing to short translated intervals.

**Evidence** The audit checks that the congruence enforces the box denominator and that the original slowest-probe rule survives the colour restriction.

**Prerequisites** [L-428](r016.md#l-428) · [L-429](r016.md#l-429) · [R018.monotone](r018-supplement.md#r018monotone) · [R018.mirror](r018-supplement.md#r018mirror)

**Used in** [R018.joint](r018-supplement.md#r018joint)

**Further use** Apply the bound on the unmatched records after taking a maximal matching.

**Historical sources**

- `rounds/R018-supplement/colour.md#§§1–4, (1)`
- `rounds/R018-supplement/review-colour.md`
- `rounds/R018-supplement/Leader.md#§2`

Decision record `rounds/R018-supplement/Leader.md`

## R018.joint

**Three opposite records for a single blocked exit**

D · written, internal-review

At least cNT distinct positive records have one designated blocker v and opposite unblocked records. In the dispersed case one match keeps x,y and the allowed labels. In the structured case one match keeps x and m modulo gcd(x,K), and two more keep y with d₂∣d∣d₃. At the positive time N‖vt‖≤1−δ. At every matched negative time N‖vt′‖≥1+δ.

**Hypotheses** Use the minimal subsequence, normalization and fixed margin of R018.union. T is the fast scale, d the reduced probe denominator and K fixed. The case can depend on N. A preselected modulus must include gcd(x,K) to enforce that congruence in the dispersed case.

**Scope** The three structured comparisons use different records. One cannot infer a comparison keeping both rows from these marginal matches.

**Argument** Take a maximal matching of records in narrow bins and bound the remainder by rectangular tests with residue and divisibility constraints.

**Evidence** The proof review checks both orientations of each bin, including an empty side, and the uniform margin for the same designated blocker.

**Prerequisites** [R018.union](r018-supplement.md#r018union) · [R018.mirror](r018-supplement.md#r018mirror) · [R018.colour](r018-supplement.md#r018colour)

**Related results** [R018.rectangle](r018-supplement.md#r018rectangle)

**Further use** Use complete integer labels if a shared comparison of both slots is needed.

**Historical sources**

- `rounds/R018-supplement/joint.md#§§1–3, (1)–(4)`
- `rounds/R018-supplement/review-joint.md`
- `rounds/R018-supplement/Leader.md#§§1–2`

Decision record `rounds/R018-supplement/Leader.md`

## R018.rectangle

**Small rectangle sums without a single same-pair match**

D · J · written, counterexample

For ℓ=2ᵃ use signs Hᵢⱼ=(−1)^{i·j} on two copies of the a-dimensional binary vector space. Every rectangle D×U has absolute sum at most √(ℓ\|D\|\|U\|). Mark the positive entries blocked and the negative entries exposed. The signed blocked fraction tends to 1/2 yet no cell contains eligible entries of opposite signs.

**Hypotheses** Abstract two-slot data with a single bin, one residue colour and fixed denominators in each column. Zero reference marks can supply the other sign before filtering.

**Scope** This model has no required realization by common-time integer speeds.

**Correction or obstruction** Small rectangular errors and balanced margins alone do not imply a match with both slots fixed.

**Argument** Orthogonality gives HHᵀ=ℓI. Apply Cauchy–Schwarz to the two indicator vectors.

**Evidence** The supplementary decision records this limitation of the abstract information. No separate proof audit is credited.

**Related results** [R018.joint](r018-supplement.md#r018joint)

**Further use** An argument combining all three comparisons in R018.joint would need additional information.

**Historical sources**

- `rounds/R018-supplement/limits.md`
- `rounds/R018-supplement/Leader.md#§3`

Decision record `rounds/R018-supplement/Leader.md`

## R018.thin

**Fixed-fraction sampling of interior blockers**

D · written, internal-review

For every fixed ε&gt;0 there are fixed integers L&gt;max(2,2/ε) and J=O(L) such that one class of exits and one j∈\[L,J\] can be selected for each table. Independently assign each potential blocker to one of j colours uniformly. With probability tending to one every colour has ≤εN rows and its signed sum for having at least one interior blocker has magnitude ≥δ\_L&gt;0, with the same sign across colours.

**Hypotheses** The cut and the full reference mark of R018.union remain fixed. For structured exits sample the residual part of C, and for residual exits sample all C. Interior means distance strictly below 1/N.

**Scope** The common sign need not agree with the full sum. Computing the fixed reference may still read the whole structured part.

**Argument** Use interpolation at reciprocal sampling rates and a covariance bound for absence indicators, controlling single-row influence by distinct-centre moments.

**Evidence** The review checks endpoint contacts, the covariance estimate and the abstract example against preserving the original sign.

**Prerequisites** [L-412](r015.md#l-412) · [R018.union](r018-supplement.md#r018union)

**Used in** [R018.small](r018-supplement.md#r018small)

**Further use** R018.small moves structural exclusions into a second dynamic test.

**Historical sources**

- `rounds/R018-supplement/thin.md#§§1–5`
- `rounds/R018-supplement/review-thin.md#§§1–4`

Decision record `rounds/R018-supplement/Leader.md`

## R018.small

**Two tests on a logarithmically smaller blocker set**

C · D · written, internal-review

Each record a has signed weight wₐ and disjoint sets Rₐ,Qₐ of exclusions and qualifying blockers. Write Ξ(E)=∑ wₐ 1{E∩Rₐ=∅}1{E∩Qₐ≠∅}. Then Ξ(C)≥c&gt;0. For every fixed 0&lt;κ&lt;1/6 one can choose j comparable to log N so that independent uniform j-colouring gives, with probability tending to one, \|E\|=O(N/log N) and \|Ξ(E)\|≫N^(−κ) in every colour. All these sums share a sign.

**Hypotheses** The original masks, cut, margins and high-pair conditions of R018.union stay fixed. The integer j may depend on the table. Use the full family of moments of order p&lt;3 for the range κ&lt;1/6.

**Scope** The endpoint κ=1/6 is excluded. The groups need not preserve the full sign, a fixed mass or a common witness. Only the blockers are sampled.

**Argument** Interpolate f(z)=∑ wₐ(z^{\|Rₐ\|}−z^{\|Rₐ\|+\|Qₐ\|}) at z=1−1/j. Bound the covariance of the two omission sums using the influence of a set of rows.

**Evidence** The original proof gives 0&lt;κ&lt;1/10. The review extends this to every κ&lt;1/6 with its explicit moment choice, as retained by the supplementary decision.

**Prerequisites** [L-412](r015.md#l-412) · [R018.union](r018-supplement.md#r018union) · [R018.thin](r018-supplement.md#r018thin)

**Used in** [L-475](r019.md#l-475) · [L-476](r019.md#l-476) · [R018.random](r018-supplement.md#r018random)

**Further use** Use a small random perturbation of the proportions to eliminate the table-dependent choice of j.

**Historical sources**

- `rounds/R018-supplement/small.md#§§1–4, (1)–(6)`
- `rounds/R018-supplement/review-small.md#§§1–4`
- `rounds/R018-supplement/Leader.md#§1`

Decision record `rounds/R018-supplement/Leader.md`

## R018.random

**A single random partition for every admissible cut**

D · written, internal-review

Put r=2⌊log N/(2(log log N)²)⌋. Independently choose a uniform integer s∈\[−r⁴,r⁴\] and a uniform permutation of C. Split it at the floors of the cumulative proportions alternating 1/r+s/r⁶ and 1/r−s/r⁶, starting with plus. With probability 1−O(r⁻³), every block E has \|Ξ(E)\|≥exp(−Ar log r)=N^{−o(1)} and at least N^{2−o(1)} participating ordered pairs.

**Hypotheses** Use R018.small with fixed cut and Ξ(C)≥c. A is fixed after these choices. Each block size is \|C\|/r+O(N/r²+1). More generally r may tend to infinity through even integers with r log r=o(log N).

**Scope** The blocks need not have the same sign. A query set is not a smaller near-cover. The tests use the original probes and representatives.

**Argument** At most O(r) grid points can have very small generating value by disk interpolation. Couple a fixed-size prefix to a binomial prefix and apply the influence estimate to their difference.

**Evidence** The audit checks both perturbed probabilities, conditioning on s, the simultaneous union bound and the pair count. No independence of the blocks is used.

**Prerequisites** [R018.small](r018-supplement.md#r018small)

**Used in** [L-476](r019.md#l-476)

**Related results** [L-475](r019.md#l-475) · [L-476](r019.md#l-476) · [R018.reversal](r018-supplement.md#r018reversal) · [R018.node](r018-supplement.md#r018node) · [R018.question](r018-supplement.md#r018question)

**Further use** A positive upper limit for the probability of a fixed power saving on the first block would contradict this necessary condition.

**Historical sources**

- `rounds/R018-supplement/random.md#§§1–3, (1)–(2)`
- `rounds/R018-supplement/review-random.md#§§1–4`
- `rounds/R018-supplement/Leader.md#§§1–3`

Decision record `rounds/R018-supplement/Leader.md`

## R018.reversal

**Sign reversal on four actual speeds**

D · G · J · written, finite, counterexample

Use N=8, structured speeds 11,25, residual speed 13 and probe 41. With independent retention of each blocker at rate p, E\[Ξ(E)\]=p(1/732875−9(1−p)/18040). The full value is positive while p=1/10 gives −5249/117260000.

**Hypotheses** All three non-probe speeds are eligible exits. In R018.small set the pair cutoff L&gt;8, M=5/2, probe radius coefficient 1 and δ=1/32.

**Scope** This is a finite test without the failure-sequence assumptions. All four speeds are odd and t=1/2 is feasible.

**Correction or obstruction** A positive full sum does not ensure a nonnegative expectation after independent thinning.

**Argument** Enumerate the seven nonzero candidate weights and the eight possible blocker subfamilies.

**Evidence** The finite computation checks the actual integer labels. The supplementary decision uses it only against the unqualified sign implication.

**Related results** [R018.small](r018-supplement.md#r018small) · [R018.random](r018-supplement.md#r018random)

**Further use** Keep absolute values in the perturbed partition statement.

**Historical sources**

- `rounds/R018-supplement/reversal.md`
- `rounds/R018-supplement/check_sparse.py#reversal`
- `rounds/R018-supplement/Leader.md#§§3–4`

Decision record `rounds/R018-supplement/Leader.md`

## R018.node

**Why a fixed unperturbed sample may miss the discrepancy**

D · J · written, counterexample

For h=⌊N/3⌋ disjoint triples (a,b,c), use two records per triple with (R,Q)=(∅,{a}) and ({b},{c}) and weights 1/h and −1/(hz₀), z₀=1−1/r. Then f(z)=(1−z)(1−z/z₀), f(0)=1 and f(z₀)=0. At the fixed unperturbed sample size the probability that \|Ξ\|≥N^(−1/20) tends to zero.

**Hypotheses** An abstract set system with r as in R018.random, bounded total absolute weight and group influence O(\|D\|/N) on every subset D.

**Scope** No realization by integer-speed endpoints is asserted. It does not contradict the random choice of s.

**Correction or obstruction** The abstract mass and influence bounds alone cannot justify setting s=0 in the partition rule.

**Argument** Factor the omission polynomial exactly and compare fixed and binomial sample sizes by their shared permutation.

**Evidence** The obstruction appears in the independent review of the sampling argument. It is separate from that argument's proof.

**Related results** [R018.random](r018-supplement.md#r018random)

**Further use** Preserve the random perturbation unless stronger arithmetic input is available.

**Historical sources**

- `rounds/R018-supplement/review-random.md#§4`
- `rounds/R018-supplement/Leader.md#§3`

Decision record `rounds/R018-supplement/Leader.md`

## R018.question

**A power saving for the first random block**

I · open

For every hypothetical sequence witnessing failure of H, can one select one admissible cut and a fixed α&gt;0 such that limsup Pr(\|Ξ(E₁)\|≤N^(−α))&gt;0 under the perturbed first-block rule? A positive answer would contradict R018.random.

**Hypotheses** Use the same cut and subsequence in the probability and its upper limit. The probability includes both the perturbation and the permutation.

**Scope** The bound o(1) already follows from group influence at this scale and is compatible with the necessary lower bound. No power saving is established.

**Argument** The proposed contradiction compares a fixed power with exp(−Ar log r).

**Evidence** The implication is recorded at the close of the supplement. The proposed estimate remains open after R019.

**Related results** [L-327](r010.md#l-327) · [L-475](r019.md#l-475) · [L-477](r019.md#l-477) · [L-483](r019.md#l-483) · [R018.random](r018-supplement.md#r018random)

**Further use** L-475 gives equivalent tests on a fixed subsequence and L-477 rules out dispensing with near-coverage.

**Historical sources**

- `rounds/R018-supplement/random.md#§1, (2)`
- `rounds/R018-supplement/Leader.md#§3`
- `rounds/R019/Leader.md#§§1–2`

Decision record `rounds/R018-supplement/Leader.md`

[Guide](../../THEOREM_INDEX.md) · [Directory](README.md#r018-supplement) · [Previous](r018.md) · [Next](r019.md)
