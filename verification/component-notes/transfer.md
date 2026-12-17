# Audit of the common-time comparison

**Scope.** This is an internal proof and interface review of the eleven
analytic sections from *Affine lattices at a common time* through
*Arbitrary colours at a common time*. The reviewed section block has
SHA-256
<code>e65cc79fdfd8ee2e7bd5e815735acbc8b2043764724d72a89b2d66096d4445b3</code>
in UTF-8 with LF line endings. Section and theorem names below locate
the arguments in the main paper. The short identifiers are the equation
and theorem labels in the source. Some steps were reconstructed during
this review. These findings are subject to independent mathematical
scrutiny. The review gives no external certification or formal verification.

## Result and restrictions

For a fixed finite family of boxes let each integer column be
$`W_i=(M_i,D_i)^{\mathsf T}`$, where the first $`s_i`$ entries are free
coordinates and the last $`d_i\ge1`$ are long directions. Put
$`J_i=\mathrm{diag}(I_{s_i},L_i)`$, with $`L_i`$ positive diagonal,
$`\det L_i=N`$ and every long length tending to infinity. Require

```math
\min_{z\in\mathbb Z^{s_i+d_i}\setminus\{0\},\ zW_i=0}
                  \|zJ_i^{-1}\|_\infty\longrightarrow\infty .
```

An empty minimum is infinite. For equal long dimensions, rule out bounded
embeddings in both directions at every fixed bound. An embedding of $j$
into $i$ means $`aD_j=PD_i`$ with positive integer $a$, integral $P$ and
both $a$ and $`\|L_jPL_i^{-1}\|_\infty`$ bounded. Only the long directions
are compared in this condition.

The **Common-time comparison** theorem, labelled
<code>transfer:main</code>, has two outputs.

1. For a fixed finite product of bounded functions of single integer
   horizontal rows, together with fixed almost everywhere continuous
   real and complete-frame tests on bounded injective charts, one common
   time gives the same mean up to $o(1)$ as independent uniform generator
   phases. Each row function may vary with the sequence. A full frame
   modulo $b$ requires averaging over an integer multiple of $b$.
2. Given at most $N$ distinct positive speeds in $X$, select the least
   speed at each rational centre in $X$ before restricting to $`Y\subseteq X`$.
   For each fixed $C$, eventually every $`x\in Y`$ must avoid all
   representations $`ax=zW_i`$ with $`1\le a\le C`$ and
   $`\|zJ_i^{-1}\|_\infty\le C`$. Let $`U_{x,u}`$ count these retained
   arcs at phase radius $`u/N`$, including equality. At the original
   common time, for fixed $B$ one has

```math
\sum_{x\in Y}\sup_{0\le u\le B}
\left|\mathbb E(F_N U_{x,u})-\mathbb E F_N\,\mathbb E U_{x,u}\right|=o(1).
```

The proof permits arbitrary integer heights and common factors.
Different centres can contribute at once. The second statement supplies
an additive first moment. A product of two retained counts, an indicator
of their union or a rule choosing only some numerators of a fixed
reduced denominator would need another argument.

## Proof order and checks

| Step | Result | Check at the interface |
| --- | --- | --- |
| 1 | Joint uncoloured law, <code>homogeneous:haar</code> | Simultaneous compact representatives are used in the generation argument. A graph between ordinary factors implies two bounded embeddings, or the dual case forces two independent shrinking vectors onto one line. Complete levels and horizontal-only levels use different periods. |
| 2 | Ordinary lattices at grid centres, <code>ordinary:centres</code> | A shared centre is counted once. Multiplication by a prime can increase its multiplicity. The proof uses the resulting inequality and averages over unrestricted numerators before filtering. The zero vector is excluded from the horizontal-point obstruction. |
| 3 | Affine lifting at two primes, <code>free:lift</code> | The ordinary projection including both complete prime markings is required. The entropy calculation uses the entire coarse subgroup of real lower shears, then the horizontal exclusion rules out a proper translation kernel. Invariance under a separate shear in every factor gives product measure. |
| 4 | First moment at distinct centres, <code>remote:first</code> | One assigned row per whole denominator class. Discarding equal centres makes the grid-overlap estimate an upper bound. In the fixed-valuation case the preimage denominator is $`d\Delta/\gcd(j,\Delta)`$ and the radius is multiplied by $`\Delta`$. The prefactor $`1/\Delta`$ occurs outside the sum. |
| 5 | Joint law of polynomial coefficients, <code>nil:haar</code>, and <code>nil:first</code> | The local polynomial is evaluated as $`p_N(hA)^{-1}`$ on a left quotient. Finer levels for distinct primes are independent given the old coefficient and full uncoloured data. The proof obtains concentration before weighting. Monotonicity and the second moment then control the same weighted prefixes. |
| 6 | All row colours, <code>thin:first</code> | This is a conditional implication. Its third input is written explicitly in <code>thin:positive</code>. Only the independent digit lemmas <code>thin:mother</code> and <code>thin:forms</code> enter the proof of that input. |
| 7 | Lists of tests at divided times, <code>array:lists</code> | Time is shared across the boxes for each pair $(p,a)$. An active surviving row is primitive. For a fixed prime and target row, at most one numerator survives. The upper tail of the sign maximum includes the choice of all companion letters. |
| 8 | Gowers norms on a slice, <code>line:bound</code> | Central slices use ordinary dimension $`m\ge3`$. In dimension two only a nonzero free index is used. The central planar case is treated separately by the probability of a single horizontal matrix. All vertices in the directional product use the same two actual rows. |
| 9 | Prime determinant sieve, <code>sieve:bound</code> | The majorant is applied to a nonnegative test before expansion. Its coefficient is $`16c_\chi 2^g`$. The local two-singularity bound is used above the exceptional small primes only. A different set of at most $g$ columns may be chosen for each monomial. |
| 10 | Comparison on a vertical strip, <code>strip:bound</code> | The entropy estimate replaces one random prime frame on selected dyadic scales in a joint limit. Capping the sum at one before replacement pays this cost once. The finite determinant kernel line gives probability $`(p-1)/(p^s(p^m-1))`$. |
| 11 | Common-time comparison, <code>transfer:main</code> | Unweighted induction precedes the use of <code>thin:first</code>. The digit-matrix law enters only after comparison with independent phases and an upper bound for individual matrix probabilities. |

## Vulnerable steps

**Direction count and signed products.** The joint probability on the
signs of a primitive row and its opposite is linear in the two residual
values. Its expansion therefore contains at most one value from that
pair. Assigning independent biases to the opposite signs could create a
parallel pair in one monomial. On a fixed list, a single reduced lattice
basis suffices for all rows. The number of required orthogonal columns
is $`O(P^{2/m})`$ for $`m\ge3`$ and $`O(P^{3/4})`$ in the noncentral planar
case. Both are $o(P)$. Thus the factor $`2^g`$ from the sieve is absorbed
by the tail $`\exp(-cP)`$ even after taking the union of $`\exp(o(P))`$
lists.

**Order of limits.** Fix chart errors, rounding, and the sign threshold,
then one sufficiently large outer prime interval. Fix all row lists,
directions, norm orders and a sufficiently small positive approximation
tolerance. The internal strip argument takes the table limit at fixed
inner scales before choosing arbitrarily large good dyadic intervals.
An arbitrarily prescribed growing sequence of inner primes is outside the
claim. No rate of convergence in $N$ is obtained.

**Induction after projection.** The common translation average only
eliminates active coordinates. The retained polynomial observation can
still involve mixed monomials. In <code>transfer:interpolation</code>
the logarithm of the pointwise quotient of two polynomial maps is
interpolated on the entire grid $`\{0,\ldots,K\}^{r_0}`$. Its coefficient
coordinates are rational linear combinations of the grid values.
Choose the evaluation lattice first and the finer coefficient level
second. The old-level test descends continuously to the compact image
of the finite evaluation map. Products of coordinate functions then
return it to the original class of row tests. This argument makes no
independence assumption at grid points.

**No circular use of the weighted result.** The unweighted comparison
and <code>transfer:atom</code> give <code>transfer:positive</code>.
The latter pays the leading constant only after recombining the whole
nonnegative expansion in the independent phase model. The result is
the displayed third input of the conditional proposition. The other two
inputs have already been obtained in <code>remote:first</code> and
<code>nil:first</code>. The prime-multiplication identity used again
in this proposition, <code>nil:multiply</code>, holds for any bounded
periodic test by the calculation on unrestricted numerators. The proof
of the weighted conclusion returns to the original undivided columns.

## External inputs and scope of the review

The periodic-orbit argument uses [Mozes and Shah, Corollary 1.5,
author manuscript pp. 3–4](https://people.math.osu.edu/shah.595/limitmeasures.pdf#page=4).
Generation on every infinite subsequence supplies regularity, and
averaging lengths can be multiples of the actual periods. The entropy
identity uses [Einsiedler and Lindenstrauss, arXiv:1502.05133v2,
Proposition 6.5, p. 23](https://arxiv.org/pdf/1502.05133v2#page=23)
with the pushforward measure. The class of the diagonal action and the
subordinate partitions are checked against Definition 1.3 and
pp. 15–18 of the same version. The affine lift also uses Ratner's
classification of finite ergodic measures for unipotent flows, stated
in [Mozes and Shah, pp. 2–3](https://people.math.osu.edu/shah.595/limitmeasures.pdf#page=3).

The variance bound in <code>remote:profiles</code> is [Koukoulopoulos,
Maynard and Yang, 21 August 2024, Theorem 2 and remark,
p. 3](https://dms.umontreal.ca/~koukoulo/documents/publications/DS-quantitative.pdf#page=3).
The finite sequence is extended after its cutoff to give divergence.
The bound is used with exponent parameter $1/2$. For the interval
approximation the input is [Green, Tao and Ziegler, arXiv:1009.3998v5,
pp. 2–4, Theorem 1.3 and Conjecture 1.2](https://arxiv.org/pdf/1009.3998v5#page=2),
with $`s=k-1\ge3`$. See the [authors' erratum, especially
§3](https://terrytao.wordpress.com/wp-content/uploads/2024/04/erratum-4.pdf).
The polynomial coordinate changes are supported by [Green and Tao,
arXiv:0709.3562v6, Definition 2.1 and remarks,
p. 11](https://arxiv.org/pdf/0709.3562v6#page=11) and
[Lemmas A.2(i) and A.3, pp. 53–54](https://arxiv.org/pdf/0709.3562v6#page=53).

The entropy summation follows the method in [Tao and Teräväinen,
arXiv:1708.02610v2, proof of Proposition 3.5,
pp. 20–21](https://arxiv.org/pdf/1708.02610v2#page=20).
The determinant majorant follows [Green and Tao, arXiv:math/0606088v2,
Appendix D, pp. 66–67](https://arxiv.org/pdf/math/0606088v2#page=66).
The variable shear speeds and the polynomial determinant are handled by
separate arguments in the main paper. These comparisons check statements
and applications. They do not reprove the external theorems.

## Finite checks

The accompanying centre and digit calculation uses all 255 nonempty
subsets of $`\{1,\ldots,8\}`$ and primes 2, 3 and 5. It checked 3,072
row-prime cases and found 1,747 numerator instances of strict inequality
between the two retention indicators under multiplication. With
$`\Delta=2^a3^b`$, $`0\le a,b\le3`$, it enumerated 73,800 centre preimages
in 48 groups and recovered the weights on all 72,395 retained centres.
The balanced digit calculation checked 34,625 triples, including 16,065
closing faces and a separate wraparound example outside the digit
hypothesis. These exact checks target identities and boundary cases.
They do not establish an asymptotic estimate or a solution of the lonely
runner conjecture.
