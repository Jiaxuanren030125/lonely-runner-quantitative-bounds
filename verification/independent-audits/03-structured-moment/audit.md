# Audit of the structural reduction and the folded first moment

## Finding and scope

The structural argument supplies a first moment and a positive background avoidance probability **after extraction from a near-covering sequence**. The calculation below checks how the energy decomposition, comparison on finitely many progressions, and original rational centres fit together. It is conditional on the earlier sequence and dynamical inputs specified below. The low-pair hypothesis has a separate role. It passes to the residual set and supplies a uniform bound on the number of its neighbours of any given speed.

Throughout, $V$ consists of $`n\le N`$ distinct positive integer relative speeds starting together. Write $`\|u\|`$ for distance to the nearest integer, $`\mathbb T=\mathbb R/\mathbb Z`$, and use probability Haar measure. A hit at time $t$ means $`\|vt\|\le 1/N`$. Let $`G_N(S)`$ be the probability of strict avoidance of every speed of $S$. For the exact lonely runner question $N=n+1$ and equality is admissible. Set

```math
 L(x,y)=\frac{\max(x,y)}{\gcd(x,y)},\qquad
 P_b(S)=\#\{(x,y)\in S^2\mid x\ne y,\ L(x,y)\lt N^b\}.
```

Counts are ordered. The audit applies to the use of $b=2.856$ in this reduction. It does not verify the later three-row estimate or derive that exponent.

### A test that rules out a stronger reading

Take $`m=\lfloor N/10\rfloor`$ and

```math
 X=\{x_i=N^8+4N^2i+i^2\mid 1\le i\le m\},\qquad Y=2X.
```

The coefficient $`4N^2`$ separates the sum of two indices from the sum of their squares. Those two data recover the unordered pair, so the ordered additive energy is $`E_+(X)=2m^2-m`$. For different indices, the gcd of $`a x_i`$ and $`a' x_j`$, with $`a,a'\in\{1,2\}`$, divides $`aa'(x_i-x_j)`$ and is $`O(N^3)`$. Thus $`P_{2.856}(X\cup Y)=2m`$ for large $N$.

In $X$ keep only the slowest speed at each centre $`j/x\bmod 1`$, and let $Z$ count the remaining arcs containing $t$. The loss from the raw mean is at most $`\sum_{i\lt j}2\gcd(x_i,x_j)/(N\max(x_i,x_j))=O(N^{-4})`$, so $`\mathbb E Z\to 1/5`$. Every such arc shrunk to half its radius is covered by the associated speed $2x$ of $Y$. With $H$ indicating any hit of $Y$,

```math
 \mathbb E(ZH)\ge \tfrac12\mathbb E Z,\qquad
 \mathbb E H\le 2m/N\le 1/5.
```

This violates first-moment factorization. It is consistent with the reduction, since the table has $`G_N(X\cup Y)\ge 3/5`$ and $Y$ has no fixed-complexity progression cover to arbitrarily small relative error. The latter follows from the energy bound below applied to $2X$.

## 1. Inputs used from earlier arguments

The following are genuine prerequisites. They specify the scope of the audit.

1. **Extraction and dichotomy.** From $`N\to\infty`$ and $`G_N(V)\to0`$ one can extract actual subtables with the same property and $`\max W/\gcd W\le N^C`$ for a fixed $C$. After minimizing the limiting mass as described below, along a further subsequence either one window $`d[KN]=\{dj\mid 1\le j\le KN\}`$ contains all but $`\epsilon N`$ rows for each fixed $`\epsilon\gt 0`$, or there is $`T_0\subset W`$ with $`|T_0|/N\to t_0\gt 1/2`$ and $`\sup_d|T_0\cap d[KN]|=o_K(N)`$ for each fixed $K$. In the latter case the upper tail of $`v/L_*`$ in $W$ is tight, where $`L_*`$ is the $`\lceil N/4\rceil`$-th largest speed of $W$. The exponent $C$ is required for later arithmetic estimates. The reduction below imposes no bound on the height of the original $V$.
2. **Absolute comparison by direction.** For any sufficiently large number $m$ of nonzero integer rows on a torus of any dimension, with radii at most $1/m$, simultaneous avoidance is at least an absolute $`c_0\gt 0`$ times the least avoidance probability within a single unoriented rational direction. This is a substantial earlier theorem. Its uniformity in ambient dimension is essential.
3. **Dynamical inputs.** For the fixed, separated systems in Section 3 the uncoloured joint limit is product Haar, with the complete congruence frames when the time period is a multiple of the tested moduli. This includes the required one-point intensities and the independent-row intensity in ordinary lattice dimension at least three. The weighted argument needs the uncoloured first moment for distant rows with one width per reduced denominator. It also uses the joint distribution of the polynomial nilpotent extensions, their conditional mixing under rational shifts, and the resulting first moment for a fixed finite collection of nilsequence tests. Sections 4–6 specify the use of these facts. Their full earlier proofs, including the rigidity and primitive-centre estimates behind the uncoloured first moment, are outside this audit.
4. **Numerical avoidance bounds.** The earlier estimates at radii $0.508/m$ and $0.5000005/m$ for sufficiently large $m$ provide, respectively, gaps at least $`10^{-18}`$ and $0.001156$. Their numerical certificates are separate inputs. Section 7 distinguishes what they add.

Minimize by taking the infimum of attainable limiting mass ratios of further near-covering subtables along subsequences. Choose a diagonal of increasing indices with avoidance tending to zero and mass ratio tending to the infimum. Any deletion of at least $`\epsilon N`$ rows from the resulting $W$ leaves a uniform positive gap for all sufficiently large indices. Otherwise a further subsequence realizes a smaller mass. This gap can depend on the sequence and on $`\epsilon`$. In particular, any actual subcollection with unshrunk hit union of measure $o(1)$ has $o(N)$ rows. This property passes to every subtable.

All heights can now be measured after dividing the **whole** $W$ by its common divisor. Passing to a subset preserves the fixed-power bound on the reduced height. Multiplication of time by a common positive integer preserves Haar probability, and common rescaling preserves $L$, additive energy and cardinalities. Intersections with a prescribed cover of $V$ are taken back in the original units.

## 2. The exact additive inverse input

Write $`E_+(S)=\sum_z r_{S+S}(z)^2`$, counting all ordered quadruples. For $`|S|\le N`$ and $`E_+(S)\ge\epsilon N^3`$, fixed $`0\lt \epsilon\le1`$, a positive fraction of $N$ rows lies in one integer progression of bounded rank and coefficient volume $`O_\epsilon(N)`$. Here is a check that requires no quantitative inverse estimate with growing parameters.

Put $`\rho=\epsilon/2`$. Keep sums of multiplicity at least $`\rho N`$. The discarded energy is at most $`\rho N^3`$, so the bipartite graph on two copies of $S$ labelled by the retained sums has at least $`\rho N^2`$ edges and at most $`N/\rho`$ labels. Pad the right side to $N$ vertices with isolated vertices. The neighbourhood $T$ of a uniform right vertex has size at least $`\rho N/2`$ with probability at least $`\rho/2`$. Call an ordered left pair bad if it has fewer than $`\lambda N`$ common neighbours, where $`\lambda=\rho^3/256`$. The expected number of bad pairs in $T$ is at most $`\lambda N^2`$. Hence one can choose such a large $T$ with at most $`4\lambda N^2/\rho\le |T|^2/16`$ bad pairs.

At least $`3|T|/4`$ vertices in $T$ each have at most $`|T|/4`$ bad partners in $T$. Call this set $C$. Any two members of $C$ are joined by at least $`(|T|/2)(\lambda N)^2`$ walks of length four through a middle vertex good for both ends. Their four labels recover the walk from a fixed starting vertex. The alternating sum of the labels equals the endpoint difference. Choosing one endpoint pair for each difference thus gives $`|C-C|\ll_\epsilon N`$.

To check the **sumset** hypothesis, choose nonempty $`P\subset C`$ minimizing $`K=|P-C|/|P|`$. For finite $F$, add the translates $P+f$ in order. If $`R\subset P`$ gives the new points at one step, $`(P\setminus R)-C+f`$ is already covered in the corresponding union of translates of $`P-C`$. The new cost there is at most $`K|R|`$ by minimality. Thus $`|P-C+F|\le K|P+F|`$. Taking $`F=-C`$ gives

```math
 |C+C|\le |P-C-C|\le K^2|P|\le |C-C|^2/|C|.
```

Now $`|C|\gg_\epsilon N`$ and $`|C+C|\ll_\epsilon |C|`$. [Green and Ruzsa, *Freiman’s theorem in an arbitrary abelian group*, Theorem 1.1, pp. 1–2](https://arxiv.org/pdf/math/0505198v2#page=2) give a coset progression of bounded rank and size $`O_\epsilon(|C|)`$. The finite subgroup in $`\mathbb Z`$ is trivial. Properness identifies its cardinality with the product of its side lengths. This is the sole use of properness here.

At step $i$ remove a maximum number of still available rows in a translate of an integer generalized arithmetic progression of rank at most $i$ and coefficient volume at most $iN$. A maximum exists since the possible counts are finite integers. Take a diagonal subsequence on which all fixed-step removal fractions converge to $`b_i`$. Their sum is at most one. Take $`m_N\to\infty`$ sufficiently slowly that the sum of the absolute errors up to $`m_N`$ tends to zero. Write $`Y_j`$ for the rows removed through step $j$, $`Y=Y_{m_N}`$ and $`X=W\setminus Y`$. Then

```math
 \lim_{j\to\infty}\limsup_N |Y\setminus Y_j|/N=0,\qquad E_+(X)=o(N^3).
```

Indeed a positive energy fraction along a subsequence for $X$ would give at every sufficiently large fixed step an admissible progression meeting the current remainder in at least the same positive fraction of $N$ rows. This contradicts summability of the $`b_i`$.

For a finite set $S$ of rational numbers one has

```math
 |S\cap X|^4\le |S+S|\, E_+(X).
```

This is Cauchy–Schwarz on the sum multiplicities of $`S\cap X`$. Each fixed-rank progression of volume $O(N)$ has $`|S+S|=O(N)`$, including progressions with collisions. The bound is uniform over the chosen generators and translates. Apply it separately to each fixed rational dilate, each offset and each progression. A union need not have small doubling, as $`[N]\cup N^2[N]`$ illustrates.

## 3. Normalizing a fixed prefix

Fix $j$ **before** taking $`N\to\infty`$. Give each removed row one representation. Slice the bounded axes into fixed choices and discard groups of $o(N)$ rows. Each remaining group has a number of parameter tuples comparable to $N$. Write $`L=\mathrm{diag}(L_1,\ldots,L_d)`$ for its diverging ordinary side lengths. A bounded nonzero relation among the ordinary generators, measured in the norm $`\|aL^{-1}\|_\infty`$, permits a strict dimension reduction.

In detail, project the scaled lattice onto the orthogonal complement of a primitive vector $r$ in the relation line. The inverse covolume of the projection is $`\det(L)|r|_2=O_j(N)`$ by completion of a saturated basis. The integer-valued speed functional descends to the projection. Independent vectors attaining the successive minima have a product of lengths comparable to its covolume by Minkowski’s second theorem. Their index is therefore bounded and their unit directions have determinant bounded away from zero. Multiplying by the index gives integer coordinates of size $`O_j(1/\nu_i)`$ on any bounded set, with $`\nu_i`$ the corresponding lengths. The product of these new scales is $`O_j(N)`$. The projected original coordinate vectors span, so all the $`\nu_i`$ tend to zero when all original axes diverge. A positive-density group keeps at least one long axis. Iteration terminates by dimension. Requiring $`\det L=N`$ then changes the scales only by bounded factors.

For equal ordinary dimension merge two blocks precisely when both admit embeddings of the form

```math
 bD_j=E D_i,\qquad b\in\mathbb Z_{\gt 0},\quad
 E\text{ integral},\qquad b,\ \|L_j E L_i^{-1}\|_\infty=O_j(1)
```

in the corresponding directions, passing to subsequences for this finite classification. The subscript on the bound here denotes dependence on the fixed prefix. The unscaled entries of $E$ may grow. Use a representative ordinary block, and introduce the offsets as free coordinates. A bounded normalized relation now has a nonzero bounded integer coefficient on some free coordinate. Clear that coefficient and eliminate the coordinate. There are only finitely many such eliminations.

The final systems have an integer column $`W_i=(M_i,D_i)^{\mathsf T}`$ with $`s_i`$ free entries and $`d_i`$ ordinary entries. Each row has an assigned representation

```math
 qv=uM_i+aD_i,\qquad
 1\le q=O_j(1),\quad \|u\|_\infty,\ \|aL_i^{-1}\|_\infty=O_j(1).
```

In this formula $`L_i`$ denotes the diagonal scale matrix for system $i$. The minimum of $`\max(\|u\|_\infty,\|aL_i^{-1}\|_\infty)`$ over nonzero relations tends to infinity. Distinct systems of equal ordinary dimension eventually lack simultaneous embeddings in both directions at each fixed bound. This condition allows joint relations involving several blocks.

For every fixed $C$, the $`x\in X`$ satisfying $`qx=uM_i+aD_i`$ with the displayed three bounds replaced by $C$ number $o(N)$ by Section 2, first fixing $q,u$. A slow diagonal cutoff now supplies a subset of $X$ distant from **each** system at every fixed bound. In all weighted tests, set the omitted $o(N)$ widths to zero and keep the mask defined by the whole $X$. This costs $o(1)$ in mean. It avoids making any claim that distant rows are independent of a newly chosen mask.

The rest of the audit checks the comparison for such fixed systems. Their count, ranks, labels, tests and congruence moduli are fixed throughout a population limit. A later prefix may use completely different coordinates.

## 4. Unweighted comparison

Write $d$ for an ordinary dimension, $s$ for the number of free coordinates, $m=d+1$ and $r=s+m$. A local real basis and its integer change of basis have the form

```math
 G=\gamma U_W(t)\mathrm{diag}(I_s,L^{-1},N),\quad
 \gamma=[E\mid A\mid l]
 =\begin{pmatrix}I_s&*\\0&\gamma_0\end{pmatrix},
 \quad \gamma_0\in\mathrm{SL}_m(\mathbb Z).
```

Here $E$ consists of the first $s$ coordinate columns and $`U_W(t)`$ adds $tW$ above the last diagonal entry of the identity. A bounded local chart is chosen injectively in the quotient, with Haar-null boundary. A horizontal test is a bounded function of $hA$ for a fixed integer row $h$. Fixed finite products, congruence conditions on $`\gamma`$, and fixed real windows of null boundary are allowed. One must read all frames on a common multiple period. At the end the actual speed events have period one.

### Underlying inputs and order of use

* The uncoloured calculation needs simultaneous Haar convergence for the systems of Section 3. In the Lie algebra argument a direct graph between two ordinary blocks forces the two bounded embeddings by clearing the rational intertwiner at time zero. A dual graph for $`m\gt 2`$ would place $m-1$ independent contracting rows on one contracting axis of the dual lattice. In dimension two the dual automorphism is inner. For the nilpotent extension one needs generation by the **same centred bases** along every infinite subsequence. Marginal convergence alone would leave this step open.
* The normalized reference for this dynamical step is [Mozes and Shah, *On the space of ergodic invariant measures of unipotent flows*, Corollary 1.5 and its definitions, PDF pp. 3–4](https://people.math.osu.edu/shah.595/limitmeasures.pdf#page=4). It requires a lattice in the ambient group and regularity of the basepoint for the sequence of unipotent subgroups. Full generation along each infinite subsequence excludes a proper closed subgroup containing infinitely many such flows. At a periodic point one may take sufficiently long integer multiples of the period. This describes the theorem interface. Regularity and the lifted group calculation remain substantive prerequisites.
* The inverse theorem concerns a bounded function on a **scalar integer interval** at fixed order and fixed uniformity threshold. [Green, Tao and Ziegler, *An inverse theorem for the Gowers norm*, Conjecture 1.2 and Theorem 1.3, pp. 3–4](https://arxiv.org/pdf/1009.3998v5#page=3) give a finite family of possible nilmanifolds for orders at least four and positive correlation with a bounded Lipschitz nilsequence. For a real $`[0,1]`$-valued function, starting with approximation zero, rotate each correlating sequence and take its real part. Adding a step equal to the guaranteed correlation and clipping pointwise to $`[0,1]`$ lowers the squared error by at least the squared correlation. A bounded number of steps gives a bounded structured approximant with small residual uniformity norm. Products of the compact spaces accommodate the successive steps. The approximation controls a norm of the residual, rather than its mean absolute value.
* For these fixed nilmanifolds the Mal’cev coordinate requirements are given in [Green and Tao, *The quantitative behaviour of polynomial orbits on nilmanifolds*, Definition 2.1 and remarks, p. 11](https://arxiv.org/pdf/0709.3562v6#page=11) and [Lemmas A.2–A.3, pp. 53–54](https://arxiv.org/pdf/0709.3562v6#page=53). In an adapted basis the commutator of the integer coordinate one-parameter subgroups has polynomial coordinates taking integer values at integer arguments. Rational interpolation gives rational coefficients. The mixed quadratic coefficients give the Lie brackets. One can then clear denominators in the changes of coordinates and in the finite Baker–Campbell–Hausdorff formula. The use here permits coefficients varying with $N$ at fixed degree.
* Encode the ordinary integer coordinates with sufficiently large balanced digit bases. On an inner box, equality of two pair sums in the scalar code implies equality coordinatewise, since all digit differences in such an equation are strictly below the bases. This identifies supported cubes by their two-dimensional faces. The inner cutoff is necessary. It can be taken smooth on a slightly larger box and equal to one on all actual output positions. On the scalar interval its pullback is approximable in normalized $`L^1`$ by bounded finite sums of linear phases using the digit floor formulas. The order, box enlargement and cutoff accuracy are fixed before asking for small residual norm. The later independent-matrix comparison uses the full digit interval differently, as described in Section 6.

### Outer prime block and signs

At a prime block $`[P,2P)`$ use $`J=\lfloor P^{2/3}\rfloor`$ selected primes, after stabilizing the parameters at each fixed modulus. Repeatedly keep a majority for the tests $`D_i=0\bmod p`$ and $`uM_i=0\bmod p`$ and diagonalize the countably many fixed $u$. Infinitely many blocks have at least $`P^{4/5}`$ primes, already by divergence of the sum of prime reciprocals. For an inactive ordinary block the eventually vanishing free rows form a saturated subgroup. A fixed unimodular change exposes the retained coordinates. Upon division by the common gcd of all the systems in this **unweighted** step, at least one block or free coordinate is active.

Merge all multiples on each unoriented row line. At old time $`\tau`$ read $`(\tau+b a)/p`$, $`0\le a\lt p`$, where $b$ is the fixed modulus and the old period is a multiple of $`b\prod p`$. Each reading is uniform modulo $b$. The change $C$ from old to new rows has determinant $p$, $`CE=E`$. For an output primitive row $h$, its old row $`k=hC`$ satisfies

```math
 hA'=kA,\qquad kl\equiv ba\,k[E\mid A]W\pmod p.
```

Remove active tests for which the coefficient of $ba$ vanishes. The cost is $O(1/P)$ by uniformity of complete frames, or zero when only the free coefficient is active. A surviving $k$ is primitive because its content divides $p$. For each $p$ the displayed congruence allows at most one value of $a$ for this $k$.

On a fixed old compact set only $O(P)$ rows per position occur by lattice spacing in a bounded horizontal and $O(P)$ vertical window. Each active letter occurs at most $J$ times. The expected number of distinct inactive letters is $O(J)$ by $`kl=0\bmod p`$, allowing $O(1)$ candidates per prime divisible by $p$. Thus the event that their number exceeds $`P^{5/6}`$ has probability $o(1)$. For a target letter $v$ and another active letter $w$ let $`m_{vw}`$ be their joint multiplicity. One needs

```math
 \mathbb E\sum_{v,w}m_{vw}^2\ll P^2+PJ+J^2=o(PJ^2).
```

In different systems complete frames are independent in the uncoloured limit. In one system a nonzero minor of two nonparallel candidates is $`O(P^2)`$, hence is divisible by only a bounded number of primes in this range. For other primes, two independent equations on a uniform vector with nonzero ordinary part cost $`O(p^{-2})`$ at fixed $a$. Summing over $a$ gives $`O(p^{-1})`$. Independence across primes is used only for these necessary congruences. Markov’s inequality discards a vanishing probability with excessive joint multiplicities. The chart inequalities have polynomially many truth patterns by fixed-dimensional hyperplane counting. Frame and inactive-letter assignments multiply this by at most $`\exp(O(J\log P)+O(P^{5/6}))`$, yielding $`\exp(o(P))`$ lists.

Give independent unbiased signs to the possible oriented target rows for each list. The expected maximum over other active letter assignments of the absolute test sum is $o(PJ)$. To see the role of the joint multiplicity bound, mark each companion letter independently with probability $`\delta`$. Require all but the first of the $`a_0`$ companion positions to be marked, giving survival probability $`\alpha_0=\delta^{a_0-1}`$. For fixed marked assignments, sum the maxima over the first letter. Its expectation is $`O((P\sum m_{vw}^2)^{1/2})`$ by the second moment in the signs. Maximizing over the marked assignments costs $`O(\sqrt{\delta}\,\alpha_0 PJ)+o_\delta(PJ)`$ in expectation by bounded differences. Indeed the expected sum of squared retained target degrees is $`O(\alpha_0^2PJ^2)+O(\sum m_{vw}^2)`$, separating disjoint marking requirements from intersecting ones. Divide by $`\alpha_0`$ and then let $`\delta`$ decrease to zero. With no companions the ordinary second moment suffices. Consequently the estimate allows the companion values to depend on the whole sample.

For any fixed $`\alpha\gt 0`$, a maximum above $`\alpha PJ`$ has probability at most $`\exp(-c_\alpha P)`$ **per list**, since at most $O(P)$ signs affect that list and each change costs at most $2J$. For residual values $`f_k=f_N(kA)`$, the distribution on the pair of signs on one line is

```math
 \frac{1+(\sigma_k f_k+\sigma_{-k} f_{-k})/2}{4}.
```

Its means are $`f_{\pm k}/2`$. Take independent pairs on distinct lines. The probability of the large maximum is now a polynomial in these readings, between zero and one for arbitrary real inputs in $`[-1,1]`$. Its constant coefficient is the unbiased probability and every nonconstant monomial uses at most one reading per line. The residual average is bounded by $`2\alpha`$ plus four times the sum of these probabilities clipped at one, up to truncation and rounding errors. The next step transfers this **nonnegative** expression.
