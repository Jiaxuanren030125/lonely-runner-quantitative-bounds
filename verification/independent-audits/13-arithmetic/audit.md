# Arithmetic methods and the reduced pair-height bound

## Findings

The determinant calculation in *From Arithmetic Tensor Geometry to the Lonely Runner Conjecture* agrees with the argument in §§30–38 of the main paper. Its inputs include the weighted triples, the extraction of common columns, the deletion of exceptional quadruples, and the bounds for projections and surfaces. The comparison with arithmetic tensor geometry explains the choice of questions. The proof of the determinant inequalities uses integer lattices and polynomial identities.

The conclusion under review concerns $`n\le N`$ distinct positive integer speeds starting together. For sufficiently large $N$, a sufficiently small Haar measure of times with every distance strictly above $`1/N`$ forces a positive multiple of $`N^2`$ **ordered distinct** pairs with $`\max(x,y)/\gcd(x,y)\lt N^{2.856}`$. The polynomial height bound enters on a selected representative. It is absent from the input to the main theorem. This conclusion leaves open the linear scale in prescribed subsets and the exact Lonely Runner Conjecture, which accepts equality at $1/(n+1)$.

This review checks the arithmetic deductions and their interfaces with the main paper. The external height results in §§5–6 are separate hypotheses. The review does not certify the proofs of the seven external manuscripts or the entire reduction from a near cover.

## What the sources supply

The seven linked PDFs agree in length and SHA-256 with the bibliography at [the fixed OpenAI mathematics revision][pin]. The [release history][history] assigns the final four entries of the following table to Family 385. Page numbers refer to those editions.

| Source and location | Scope relevant to the report |
| --- | --- |
| [Euclidean geometry][EG], Theorem 1.1, p. 2 | The width formula prices a shared label. On the triangle with legs 3 and 4, one shared bit costs 6, while three independent edge bits cost 12. |
| [Arithmetic tensor geometry][ATG], Theorem 1.1 and Corollary 1.2, pp. 2–3, Theorem 2.1, p. 6, Theorem B.1, p. 97 | The planar approximation bound has both a congruence error and a norm error. The proof for a cut compares the size and divisibility of a minor. The exterior-power calculation retains determinant signs. |
| [Adelic comparison and Hodge filtrations][AH], Theorems A.1 and H.1, pp. 5–6 and 182 | The comparison fixes a totally imaginary field. Transport requires two packets of complex embeddings and additional geometric data. |
| [Simultaneous adelic comparison][Sim], Theorem 1.3 and Corollary 2.2, pp. 2–3 and 14 | One law per prime works across planar placements and positive scales. The summed estimate concerns the expected loss for a fixed tensor. Taking a different maximizing tensor at each prime would need a further bound. |
| [Absolute spectral height inequalities][Spec], Theorem 2.1 and Lemma 2.2, pp. 7–11, Theorem 3.3, p. 18 | The stable inequality allows equality at half the total mass. Formula (3.8) requires nonrational marks. |
| [Powerful progressions][EMW], Theorem 15.3 and Corollary 15.14, pp. 159–160 and 172 | Formula (15.21) retains the step raised to $5/3$ and the product of three separate simple-prime factors. |
| [Primes of order three][Beal], Theorem 1.2, p. 1, Lemmas 3.1 and 4.1, pp. 9 and 17–18 | The pair estimate needs three nonzero, pairwise coprime, 3-full terms. The first-order polynomial rule gives integrality. |

In [Sim][Sim], Theorem 10.12, Corollary 11.13 and Theorems 13.7 and 15.5 (pp. 102, 113, 131 and 140–143) use different hypotheses. The periodic maximum follows a multiplicative orbit. The independent inputs in the polynomial measurement cannot be replaced freely by three nearest integers satisfying a primitive relation. Their full solution lattice has only $`Q^2`$ residues modulo $Q$, and actual times can sample a smaller set. At time $3/8$ the nearest integers for $8,27,35$ are $3,10,13$. Their digits $`(t-t^7)/7`$ modulo 7 are $3,4,2$, giving $`3+4-2\equiv5`$ even though the original relation vanishes.

## The conditional estimate on a single rational line

Proposition 5.1 is a deduction from the stable inequality and the pivot construction of [Spec][Spec]. The mark is rational throughout. For $`1\lt T\le2`$ there is at most one slot of $`[1,T)`$ on each prime orbit, including at $p=T=2$. Thus the contact correction vanishes. At a selected prime let $`m\ge r`$ be the determinant order and set $`w=(m-r+1)\log p/T`$. In a unimodular flag basis the local coordinate $t$ has order $m$.

With $`\xi=p-\langle p\rangle`$, expand $`p^m`$ modulo $`\xi^r`$. Every retained power $`\langle p\rangle^{m-i}`$ has logarithmic valuation at least $uw$ for $`1\le u\lt T`$. It is divisible in the Witt ring by the square of the bracket of valuation $uw/2$ whenever the shift is in the value group. This gives an integral triangular change on the two input coordinates. Each successive pivot is $uw/2$. Continuity gives the real shifts, and integration against $`du/u^2`$ gives $`rw\log T/2`$.

Let $W$ be the sum of flag weights, $`R_0=r(1-1/T)`$ and $S$ the weighted sum in the proposition. If $`W\lt R_0`$, then $`S\le TW\lt r(T-1)`$. If one flag is overweight, all primitive representatives of its line agree up to sign. The product formula for its single nonzero determinant gives $`S\le TW\le 2h`$. In every remaining case stability holds, including equality. The reflection term is nonpositive and the diagonal interval term is at most $`r^2(1-1/T)\log(e/(1-1/T))/2`$. These factors give the stated bound.

For Corollary 5.2 two different eligible target lines cannot both attain order at least $r$ at the same prime once $`2^r\gt K_0^2`$. The determinant between them would be a nonzero multiple of $`p^r`$ of magnitude at most $`K_0^2`$. On subsequences with a contribution, $`R_*\log2\le h+\log K_0`$ implies $`\log K_0=o(h)`$. This justifies taking the height limit before shrinking the interval. The two coordinate targets on $`(2^j,3^{\lfloor j\log2/\log3\rfloor})`$ attain the leading constant 2.

The conditional progression application requires a separate argument at 2. For a coprime sum $`A+B=C`$ with $`A\gt B\gt 0`$, put $`e=\gcd(C,A-B)`$. The three entries are $2B/e,C/e,2A/e$. Odd prime orders are unchanged. At 2 the extra simple factor costs at most 2, including when $e=2$ and $C/2$ has order one. The 3-full condition in the other application must be checked after primitive reduction. The sum $8+27=35$ fails it even when a common scaling makes all original terms 3-full.

## The local condition at a rational zero

In Lemma 9.1 and Proposition 10.1 the same projective class is essential. For each $`p\mid q`$ the column must have the form $`t=u_pU+qW_p`$ with $`u_p`$ a unit and $`W_p`$ integral. The change of Taylor variables then has an integral inverse. This is the condition on the selected columns in Lemma 34.2 of the main paper.

The quadratic following Example 9.2 exhibits the failure across classes. Its gradients at $(6,1,6)$ and $(26,1,2)$ are $(-5,60,-5)$ and $(-1,76,-25)$. A separate test uses the cubic at $q=5$ given by

```math
F=(Y-Z)^2(Y-2Z)+25XZ^2.
```

Both $U=(-4,6,1)$ and $t=(-676,27,1)$ are exact zeros with unit entries. At $U$ the gradient vanishes modulo 5 and the coefficient of the squared $Y$ increment in $F(U+5Z')$ is $`25\cdot14`$. The local content has order 2. At $t$ the $Y$ derivative is $`1976\equiv1\bmod 5`$. The two points have different projective reductions, so the content computed at $U$ cannot be used for $t$.

For a point in the prescribed class, dividing the integral binary specialization by the primitive linear factor $`B_iX-A_iY`$ proves integrality of the derivative divided by $`B_i`$, even for individual degree one. In Example 9.2 this gives $10/2=5$. In Example 10.2 the six signed complementary minors of the five by six evaluation matrix are

```math
88\,979\,703\,435\,000\,000\,(1,-2,-14,0,10,0).
```

Their gcd has order 7 at 5 and order 11 at 7. This checks the sign of the kernel correction $`\nu(T-T')-j_pR'`$ at the original modulus. The value at 5 would contradict the uncorrected exponent 9.

For the general index in Proposition 10.1, the binomial basis on consecutive exponents is unimodular. Grouping by the sum of the first two exponents gives a triangular matrix with the inductive bases on its diagonal blocks. Degree raising over the rationals supplies the rank bound, while saturation gives the integral filtration at small primes as well. On the kernel of evaluation the multiplication map by $F$ contributes index exponent $`\nu T'+j_pR'`$. Subtracting it from $`\nu T`$ gives the stated correction. The auxiliary modulus avoids all prime divisors of the integer from the Bézout identity, so the substituted form has a unit coefficient at each auxiliary prime. Both lower bounds therefore concern the same gcd of minors.

## Four rows and the fresh selection of five

The input from Proposition 30.1 of the main paper is stronger than the weighted-triple assumption. It bounds completions at each time by 9, gives integrated mass at least $1/8000$, and controls all three pair heights. Propositions 31.9 and 32.1 keep the original column labels and make the exclusions before row selection. The projection and surface counts in §§33–36 use the five-row count even when restricting that array to four positions.

An independent count of bounded exponents gives the following values. The last column is $`Q'T+\delta B-sdR`$ at $`\lambda=\ell=c=E=0`$.

| Capacities | Degree | $R$ | $T$ | $B$ | Constant |
| --- | ---: | ---: | ---: | ---: | ---: |
| $(1000,1000,600,600)$ | 1600 | 289201801 | 281905600900 | 119256670400 | $-5631624824/5$ |
| $(16,16,8,8,8)$ | 28 | 9753 | 172620 | 62874 | $453999/50$ |

For four rows the loss in the auxiliary exponent is $0.0005$ and the number of prime factors is $20000R$. At $`\lambda\ge0.003`$ the surplus is at least $218932280$. This restricts the weight class. A fresh selection of five rows from that class uses loss $0.01$ and $1000R$ prime factors. Their surplus is positive throughout the remaining range.

For the quotient calculation, the derivative of the section density in the level variable vanishes at its centre by reflection. This explains why the shift $f$ can be replaced in the leading difference by $M/2$ even for $`2f\ne M`$. Taking $N$ to infinity at fixed capacities and then increasing the capacities gives the following values at $(x,y)=(1,1/2)$, where a dot denotes $`\partial_x+\partial_y`$.

```math
(V,\dot V,\dot T_0,\dot B_0)=(51/512,43/64,947/1024,159/512).
```

The five cyclic orders concern one factor. They give $`(J_F-\gamma)/M\ge614.632/510`$, exceeding the actual-root upper bound $6/5$ by at least $329/63750$. This positive margin concerns limiting exponents. It gives no explicit threshold for the original table size.

[pin]: https://github.com/openai/math/commit/d8a83e95f2784780115951f4e26343f0de305676
[history]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/history.md#december-14-2026
[EG]: https://raw.githubusercontent.com/openai/math/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf
[ATG]: https://raw.githubusercontent.com/openai/math/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf
[AH]: https://raw.githubusercontent.com/openai/math/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/paper.pdf
[Sim]: https://raw.githubusercontent.com/openai/math/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/paper.pdf
[Spec]: https://raw.githubusercontent.com/openai/math/d8a83e95f2784780115951f4e26343f0de305676/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/paper.pdf
[EMW]: https://raw.githubusercontent.com/openai/math/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/paper.pdf
[Beal]: https://raw.githubusercontent.com/openai/math/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/paper.pdf
