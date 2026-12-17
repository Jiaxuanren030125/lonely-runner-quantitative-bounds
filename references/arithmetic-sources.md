# Arithmetic sources for the Lonely Runner analysis

**Scope of the audit, 17 December 2026 UTC.** The four OpenAI preprints in Family 385 and three earlier papers help explain why the arithmetic argument tracks common labels, integral minors and successive orders of vanishing. The determinant estimate and rational-root argument for the exponent $2.856$ are independent of the results of all seven papers. Applications below that invoke a preprint theorem inherit its status.

The claim under discussion concerns $`1\le n\le N`$ distinct positive integer speeds $`v_i`$ starting together. There is no restriction on their common divisor or maximum. Write $`\lVert\cdot\rVert`$ for distance to the nearest integer and $`G_N`$ for the normalized measure of times $`t\in\mathbb R/\mathbb Z`$ with $`\lVert v_i t\rVert\gt 1/N`$ for every $i$. The proposed result gives constants $`c\gt 0`$ and $`N_0`$ such that for $`N\ge N_0`$ and $`G_N\lt c`$, at least $`cN^2`$ ordered pairs of distinct speeds $x,y$ satisfy $`\max(x,y)/\gcd(x,y)\lt N^{2.856}`$. The Lonely Runner Conjecture asks for a time at threshold $1/(n+1)$ and accepts equality.

The checks covered source identity, the cited statements and hypotheses, selected proof steps and the scope of the formal results. They did not include a full proof review of the seven papers, a rerun of their finite searches or a local Lean build. OpenAI describes the [verification levels of the collection][repo]. No priority claim follows from this comparison.

## Editions and source identity

All links to the papers use the same [OpenAI repository snapshot][commit], `d8a83e95f2784780115951f4e26343f0de305676`. The title links retrieve the original PDF. Each edition date links to the publisher's notice. All dates in the table are in 2026. The printed and PDF page numbers agree for the passages cited.

| Key | Manuscript by OpenAI | Family | Title page | Edition | Pages |
| --- | --- | ---: | --- | --- | ---: |
| EG | [Euclidean geometry in the asymptotic spectrum of tensors][EG] | 379 | 24 November | [24 November][EG-notice] | 86 |
| ATG | [Arithmetic tensor geometry][ATG] | 382 | 9 December | [11 December][ATG-notice] | 104 |
| AH | [Adelic comparison for tensors and Hodge filtrations][AH] | 382 | 9 December | [11 December][AH-notice] | 218 |
| SAC | [Simultaneous adelic comparison and arithmetic tensor geometry][SAC] | 385 | 14 December | [14 December][SAC-notice] | 162 |
| EMW | [The Erdős–Mollin–Walsh conjecture and gaps in powerful progressions][EMW] | 385 | 14 December | [14 December][EMW-notice] | 187 |
| ASH | [Absolute spectral height inequalities on the projective line][ASH] | 385 | 14 December | [14 December][ASH-notice] | 207 |
| B | [Beal’s conjecture and primes of order three][B] | 385 | 14 December | [14 December][B-notice] | 45 |

The [release history][history] groups EG under 24 November, ATG and AH under 12 December, and the last four under 14 December. The Family 385 merge occurred on 15 December at 07:46:08 UTC. The EG PDF matches the [November release][older1]. Both ATG and AH match the [December 12 release][older2]. In particular the date printed on those two title pages predates the edition date by two days.

At the time of the audit the official main branch and the pinned commit were identical. The release history, seven notices, repository issue search and public title searches disclosed no official correction, replacement or withdrawal affecting these citations. A [separate community revision on 10 December][community] adds references to earlier work on diversities in EG following [a priority and attribution comment][issue99]. The page references below use the OpenAI edition. The search cannot establish the absence of mathematical errors.

## How the papers connect

EG supplies the planar shared-label formula recalled in ATG on p. 2. On p. 11, AH uses the plane supplied by [ATG Theorem 5.8, p. 16][atg58]. SAC starts its proof on p. 10 with the scale-one case of AH Theorem A.1. EMW uses SAC Theorem 1.3 for a joint comparison of windows, as explained on pp. 43 and 52–53 of EMW. ASH imports EMW Theorem 6.6 in its own equation (5.1) on p. 37. B invokes ASH Theorem 3.3 on p. 14 for points obtained from two algebraic covers. This chain concerns the preprints. The applications to speeds require separate arguments.

## What the comparison theorems measure

### Shared indices and rank

**EG.** For a tensor over any field with its indices placed in a real Hilbert space, [Theorem 1.1, p. 2][eg11] gives compatible spectral prices. A common label with $d$ possible values at a finite nonempty set $S$ costs $`W(S)\log_2 d`$. Here $W$ is mean width normalized to give a segment its length. [Theorem 5.3, p. 25][eg53] forces this value on a Euclidean flat in a spectral space. On a triangle of perimeter $P$ one shared bit costs $P/2$. Three independent bits, one on each edge, cost $P$. This distinction warns against counting several occurrences of the same speed label as independent choices. To obtain a numerical bound for speeds from EG one would first need a tensor construction realizing the required restriction maps.

**ATG.** [Theorem 1.1 and Corollary 1.2, pp. 2–3][atg11] treat products $Y$ of shared indices in the plane. In the asymptotic version, write

```math
Y^{\otimes k}=Z_k+G_k+L_k,\qquad
Z_k\in 2^{-b_k}\mathbb Z,\quad G_k\in 2^{q_k}\mathbb Z
\quad\text{entrywise}.
```

The bit counts are integers with $`b_k\ge0`$, $`q_k\ge1`$. The assumptions include $`b_k/q_k\to0`$ and $`\lVert L_k\rVert_F/\lVert Y\rVert_F^k\to0`$. If $`Z_k`$ is a sum of $`2^{o(k)}`$ restrictions of wire products, at least one product has weighted wire length $`\ge k\,w(Y)-o(k)`$, with $w$ the sum of the shared-label costs. For relative Frobenius error $`\epsilon\lt 1`$, [Theorem 2.1, p. 6][atg21] bounds the rank of a flattening of $Z$ from below. Its proof estimates one minor via both divisibility and real size. The more general [Theorem 8.1, p. 27][atg81] specifies a modular spectral flat, an even base and an explicit error threshold. The comparison of divisibility with real size is useful for speeds. A near-covering table alone supplies no such approximation to a power of $Y$.

[Appendix B, Theorem B.1, p. 97][atgb1] starts with $s$ columns spanning a vector space and a signed determinant tensor built from repeated copies. In natural-log units one maximizes the spectral value plus the total score over admissible column multiplicities. The limiting optimum per copy is the expected maximum over column bases of the sum of the scores $`t_i+x_i\cdot Z`$. A **single** rotationally invariant vector $Z$ is used for the entire basis. Its unit projections have logistic tail $`1/(1+e^u)`$. With $k$ copies the total error is at most $`s\,W(\{x_i\})\log(k+1)`$. A nonzero determinant detects a basis over the chosen field. Its prime-power divisibility requires additional integral data.

### One tensor across places and scales

**AH.** [Theorem A.1, p. 6][ah1] works over a fixed totally imaginary number field. For each scale $`\lambda\gt 0`$ it supplies distributions of local functionals. With $`n_v`$ the local degree divided by the global degree and $`F_v`$ the coefficient maximum norm at finite places or Frobenius norm at infinity, the inequalities for nonzero $T$ are

```math
P_v(T)\le H(T)+\lambda\log F_v(T),\qquad
\sum_v n_v\big(\mathbb E P_v(T)-H(T)\big)\ge0.
```

Summing the nonnegative gaps $`H(T)+\lambda\log F_v(T)-P_v(T)`$ in expectation with weights $`n_v`$ gives at most $`\lambda\sum_v n_v\log F_v(T)`$. The separate [Theorem H.1, p. 182][ah2] assumes the variations, arcs, grids, two sets of complex embeddings, admissible tests and growth condition (H1) in §§H1a–H1c, pp. 180–182. Its comparison uses limits along a fixed ultrafilter. Rational speeds have the same image under every complex embedding. A finite prime cannot serve as a second complex embedding.

**SAC.** [Theorem 1.3, p. 3][sac13] chooses a common geometric functional over $`\overline{\mathbb Q}`$. At each prime there is one probability law on a place over the prime and a scale-one functional. The place has local-degree marginals on every number field. Throughout the support, $`P_\lambda(T,x)=\lambda P_1(T,x/\lambda)`$ for the placement $x$. For every nonzero placed tensor with algebraic integer coefficients and every $`\lambda\gt 0`$,

```math
P_\lambda(T)\le H(T),\qquad
\sum_p\mathbb E_p\big[H(T)-P_\lambda(T)\big]
\le \frac{\lambda}{[K:\mathbb Q]}
\sum_{\sigma:K\hookrightarrow\mathbb C}\log\lVert \sigma T\rVert_F ,
```

where $K$ contains the entries. The right side is calculated on one global object. Optimizing the tensor separately at each prime would require another argument.

For an integral matrix of positive rank $r$ with nonzero Smith factors $`d_j`$, put the two legs a unit distance apart. The loss is $`\log(r/\sum_j p^{-\lambda v_p(d_j)})`$, where $`v_p(p)=1`$. For $`\mathrm{diag}(1,p^m)`$ the loss stays below $`\log 2`$ even as $`m\to\infty`$ at fixed scale. Dividing the loss by $`\lambda`$ and taking $`\lambda\downarrow0`$ recovers $`(\log p)\sum_j v_p(d_j)/r`$ by [Corollary 2.2 and the calculation on p. 14][sac22]. Direct integral minors retain this depth.

### Windows and shared inputs

A frequency in the arithmetic papers parametrizes a measurement in a limit of finite rings. In the runner problem, a Fourier term of integer frequencies $`h_i`$ survives integration over the common time $`t\in\mathbb R/\mathbb Z`$ precisely when $`\sum_i h_i v_i=0`$. Nothing in the following results identifies these two kinds of frequency.

* [SAC Definition 7.11 and Theorem 7.12, p. 78][sac712]. The projection tail $`1/(e^u-1)`$ for $`u\gt 0`$ in [equation (7.9), p. 80][sac79] belongs to a measure of infinite total mass. It occurs in a positive-part integral for the capacity of a sector query. It differs from the probability law of ATG Appendix B. Neither tail describes the distribution of runner hits.
* [SAC Definition 10.11 and Theorem 10.12, p. 102][sac1012]. Fix $`b\lambda_b=\kappa\gt 0`$, a sector and a common floor $a$. The radius $`r=\xi\cdot e`$ is a vertical projection by [Definition 7.14, p. 80][sac714]. The theorem on the field of size $`q=p^\ell`$ assumes $`r(f(\xi)-a)\le k(p)=\kappa\log p`$ for each window, which ensures descent at level one by [equation (10.3), p. 102][sac103]. The relevant profile is the maximum over the dilates $`q^j\xi`$, $`j\in\mathbb Z`$. Its period in $`\log r`$ is $`\log q`$. Adding the contributions from duplicate periods would count a reading twice.
* [SAC Corollary 11.13, p. 113][sac1113]. On a band $`[l,u)`$ with $`0\lt l\lt u`$, the input in coordinate $j$ runs independently through zero and all solutions of $`z^{q_j-1}=1`$, where $`q_j`$ is a positive power of the same prime and $`q_j\ge u/l`$. With the prescribed initial heights and sensors on linear forms of algebraic integer coefficients, adjoin the coordinate rows. At each frequency, maximize the sum of the row heights over nonsingular bases and subtract the initial coordinate sum. The limiting gain is the integral of this difference. This tests nonvanishing of a minor. It gives no list of its valuations at all prime powers.
* [SAC Theorem 13.7, p. 131][sac137]. In the rescaled limit, independent variables range over the full ring in one sector and start with only their height-zero readings. For a polynomial of fixed finite support the window increment is the integral of $`(F-\beta/r)_+`$ against $`d\omega\,dr/r`$, where $`\beta`$ is the least rescaled valuation of a nonconstant coefficient. For a constant polynomial the increment is zero. Three nearest integers $`m_i`$ satisfying an exact primitive relation $`\sum_i h_i m_i=0`$ cannot range independently over three full residue alphabets modulo the same prime. Some coefficient is a unit modulo that prime. Even eliminating one coordinate leaves the distribution of the other two to be justified.
* [SAC Definitions 15.1–15.4 and Theorem 15.5, pp. 140–142][sac155]. For an unramified ring of residue size $q$ and precision $L$, the requirement is $`L\gt k+E/v`$ for maximum order $k$, energy bound $E$ and $`v=\kappa\log p\gt 0`$. A rectangle over radii $D$ has $`D_+/D_-\le q`$ and $`D_+(t-a)\le E`$. The full-period identification with the first $j$ digits also needs $`D_+(t-a)\le v`$ and the specified input ring. Part (vi) requires a pointwise Frobenius relation between the residues. These are distinct hypotheses.
* [EMW Theorem 6.6, p. 45][emw66]. Definitions 6.1–6.5 on pp. 44–45 specify a common finite test and the allowed changes and costs at infinity. Equation (6.3) applies to constant tops and a finite set of finite places including all places where a window argument fails to be integral. A mean on bounded functions suffices, so countable additivity is unavailable without further proof. Each test must survive the comparison at all these places.

### Heights, first-order terms and stability

**ASH.** The [data in §2.1, pp. 7–9][ashdata] use a finite Galois extension $`E/\mathbb Q`$, one $`L\in\mathrm{SL}_2(\mathbb R)`$, flag bases in $`\mathrm{GL}_2(\mathbb Z)`$ at finite places and finitely supported nonnegative weights $`w_v`$. The order $a(u)$ is a nonnegative integral step function of compact support in $`(0,\infty)`$. The marked projective point $P(u)$ varies by steps where $`a(u)\gt 0`$. Put mass $`n_vw_v`$ on each flag line and spread $`a(u)\,du/u^2`$ equally over conjugates of the mark. [Theorem 2.1, p. 9][ash21] allows rational marks when every line carries at most half the total, including equality. It bounds

```math
\sum_v n_v\big(G_v-w_vh_L(\alpha_v)\big)
\le \int a(u)h_L(P(u))\,\frac{du}{u^2}
+\frac{C_P(a)+D_P(a)}2 .
```

The signs matter. Equation (2.3) counts unordered pairs of distinct intervals once and subtracts their interaction for equal marks. Equation (2.4) integrates over the whole square and uses a negative sign when **every** complex conjugation takes the first mark to the second.

The general weight choice in [Theorem 3.3, equation (3.8), p. 18][ash33] requires **all marks to be nonrational** and changes the flag cost to $`\max\{h_L(\alpha_v),-\tfrac12\int a(u)\,du/u\}`$. A rational speed ratio remains rational in $`\mathbb Q(i)`$. Equation (3.9) has another hypothesis, that the line carrying excess mass is distinct from every mark. [Proposition 3.4, pp. 18–19][ash34] permits arbitrary marks by paying for another flag. An application must specify which case applies.

A prime orbit $`p^s u`$, $`1\le u\lt p`$, uses one input. Each layer is read on the kernel left by earlier layers. [Lemma 2.2, p. 10][ash22] proves order independence for the **weighted sum** of the pivots under admissible interleavings. In equation (2.2) on p. 8, $`G_v=D_v^0-C_p^0(a)/2`$. Splitting the frequency slots into groups gives

```math
0\le D_v^0-\sum_iD_{v,i}^0\le C_{\rm cross}
```

by [equation (2.7) on p. 12][ash27]. Using isolated pivot sums as a lower bound for the gain still costs the full half-contact $`C_p^0(a)/2`$. [Example 2.3, pp. 11–12][ash23] has zero isolated pivots and joint gains of opposite signs according to a residue condition.

A mark near a flag has coordinates $`[\alpha_v+t\beta_v]`$ in the chosen basis. For an integral $t$ algebraic over $`\mathbb Q_p`$, take $`A_{\inf}=W(\mathcal O_{\mathbb C_p^\flat})`$, Fontaine evaluation $`\theta`$, a multiplicative Teichmüller lift $`\langle t\rangle`$ from compatible roots, and $`\xi=p-\langle p\rangle`$. The first-order coefficient is $`\partial t=\theta((\widetilde t-\langle t\rangle)/\xi)`$, where $`\widetilde t`$ is the algebraic lift modulo $`\xi^2`$ after inverting $p$. See ASH pp. 7–8, 10 and 12 and [EMW Lemma 2.7][emw27] and [Definition 2.8][emw28], pp. 10–12. With $`\nu(p)=\log p`$, [ASH Lemma 2.4, p. 12][ash24] gives the isolated two-layer value $`\min\{x,d,2c-x\}`$ for $`x=zw_v`$, $`c=\nu(t)`$ and $`d=\min\{c,\nu(\partial t)\}`$.

For nonzero $`t=p^m u`$ at an unramified place, $`m\ge0`$ and $u$ a unit, [ASH §1.1, p. 2][ash11] gives $`d=(m-\mathbf{1}_{p\nmid m})\log p`$. The unit and simple-zero cases both give $d=0$. If $`t^2=p`$ with $p$ odd, the ramified example has $`d=-(\log p)/2`$. [ASH Theorem 6.8, pp. 81–82][ash68] treats higher orders in a common frame. Writing $b$ for its auxiliary integer $n$, (6.11) specifies $`0\le j\le J`$, $`m\gt L\ge J+b-1`$ and $`\mathrm{ess\,sup}_u u h(u)\le\min\{b,p^{m-L}\}\log p`$ for the height $h$ above the floor. Part (vi) allows lifts depending on all the variables, while the underlying residue labels still need the stated independence or a surjection with constant fibre size.

## Testing the transfer to integer speeds

At a common hit, write $`|v_i t-m_i|\le 1/N`$ with $`m_i\in\mathbb Z`$. If $`\sum_i h_i v_i=0`$ with integer $`h_i`$, then $`|\sum_i h_i m_i|\le\sum_i|h_i|/N`$. In particular, $`\sum_i|h_i|\lt N`$ forces the corresponding relation on the $`m_i`$. A longer relation requires its own check. The arithmetic tests below do not require a hit.

### A rational mark on a narrow interval

The conditional estimate for a rational mark in *From Arithmetic Tensor Geometry to the Lonely Runner Conjecture* uses ASH Theorem 2.1. Two checks are decisive. A positive integer order $r$ on $`[1,T)`$, zero elsewhere, with $`1\lt T\le2`$ has at most one slot on each orbit under powers of a prime. Even at $p=T=2$ the endpoint $2$ is excluded. The contact is therefore zero. When all positive flag weights lie off the mark, the mark has mass $`R_0=r(1-1/T)`$. If the total flag weight is $W$ and the largest flag mass is $`W_{\max}`$, stability requires exactly

```math
W\ge R_0,\qquad 2W_{\max}\le W+R_0 .
```

For the application, take a primitive integer row $P$ and a finite set of primitive integer rows $`\alpha`$ off its line. Put $`m_{p\alpha}=v_p(|\det(\alpha,P)|)`$, take $`0\le b_\alpha\le1`$, and maximize $`b_\alpha(m_{p\alpha}-r+1)_+`$ at each $p$. For a positive maximum select a maximizing $`\alpha_p`$ and set $`w_p=(m_{p\alpha_p}-r+1)\log p/T`$. Assign zero weight at the remaining primes. The sum of the maxima weighted by $`\log p`$ is then at most $TW$. If $`W\lt R_0`$ the sum is below $r(T-1)$. If instead some flag line has mass $`W_\alpha\gt (W+R_0)/2`$, then

```math
TW\lt 2TW_\alpha-r(T-1)\le 2\log|\det(\alpha,P)|-r(T-1),
```

since the primitive representatives on the line agree up to sign. Only the stable case uses the printed inequality, and this application includes equality in the stability test. The formal results described below do not certify that general case.

### A first-order coefficient and an ordinary polynomial derivative

Here is a direct calculation using the definitions in ASH. For $`t\in\mathbb Z_p`$, use the full quotient $`Y_t=(t-\langle t\rangle)/\xi\in A_{\inf}`$. Apply Frobenius $`\varphi`$ to $`\xi Y_t=t-\langle t\rangle`$ and then evaluate. Since $`\varphi`$ fixes $`\mathbb Z_p`$ and raises each bracket to the power $p$,

```math
(1-p^{p-1})\theta\varphi(Y_t)=\delta_p(t),\qquad
\delta_p(t)=\frac{t-t^p}{p}.
```

Frobenius acts by $`x\mapsto x^p`$ modulo $p$. Reduction in the residue field of $`\mathbb C_p`$ gives $`\overline{\partial t}^{\,p}=\overline{\delta_p(t)}`$. Since the right side belongs to $`\mathbb F_p`$, the equation $`X^p=\overline{\delta_p(t)}`$ has the unique solution $`X=\overline{\delta_p(t)}`$. If $`t\equiv a+pb\bmod p^2`$ for $`0\le a,b\lt p`$, expansion gives $`\delta_p(t)\equiv\delta_p(a)+b\bmod p`$. Thus one recovers the second digit from the first digit and this extra residue. The truncated pair $(c,d)$ need not retain it. At $p=3$ the units $1,4$ give $(0,0)$ and distinct residues of $`\delta_3`$. The exact Frobenius calculation uses the full $`p`$-adic input. Teichmüller lifts are multiplicative and can fail to preserve addition.

[B Lemma 4.1, pp. 17–18][beal41] gives an integrality conclusion for $`\sum_i Q_{X_i}(t)\partial t_i`$ when $Q(t)=0$, $Q$ has coefficients in $`\mathbb Z_p`$, and the arguments are integral and algebraic over $`\mathbb Q_p`$. The ordinary derivative used in the runner proof has a separate justification. For $`F\in\mathbb Z[X_1,\ldots,X_r]`$, take $`m_i=\deg_{X_i}F\ge1`$ in the chosen variable and $`m_j=\deg_{X_j}F`$ elsewhere. Let $`t_i=A_i/B_i`$ in lowest terms, with $F(t)=0$. The binary polynomial

```math
P_i(X,Y)=Y^{m_i}\prod_{j\ne i}B_j^{m_j}
 F(t_1,\ldots,t_{i-1},X/Y,t_{i+1},\ldots,t_r)
```

has integer coefficients. Its root $`(A_i,B_i)`$ gives divisibility by the primitive form $`B_iX-A_iY`$ over $`\mathbb Z`$ by Gauss's lemma. Differentiating in $X$ at this root and dividing by $`B_i`$ identifies the integer

```math
E_i=B_i^{m_i-2}\prod_{j\ne i}B_j^{m_j}\,\partial_i F(t)
```

with the quotient evaluated at the same root. This includes $`m_i=1`$. If $q$ is a positive multiple of $p$ and all denominators are $`p`$-adic units, the coefficient of $`Z_i`$ in $F(t+qZ)$ is $`q\,\partial_iF(t)`$. If every coefficient is divisible by $`p^s`$ locally, then $`v_p(E_i)\ge\max(0,s-v_p(q))`$. To bound divisibility by real size, at least one such integer must be nonzero. A congruence root alone need not yield this integer. For $`F=X_1-X_2`$, $t=(1/2,2)$ is a root modulo $3$ and gives $`E_1=1/2`$.

### Simple primes in a reduced sum

[EMW Theorems 1.1 and 1.2, p. 1][emw1] concern positive integers $`x\gt d\gt 0`$. If every prime factor in each of $x-d,x,x+d$ occurs to order at least two, then $`d\ge3`$ and $`d\gt x^{1-3/\sqrt{10}}/52`$. The exclusion of steps one and two uses the finite search of [Proposition 16.1, p. 174][emw161]. The growing lower bound has a separate derivation in Corollary 15.15 on p. 172.

For a more flexible application, write $`P_1(y)=\prod_{v_p(y)=1}p`$ for positive $y$ and $`\chi=5/3-\sqrt{5/2}`$. [EMW Theorem 15.3, pp. 159–160][emw153] uses the reduced centre and step, a weighted centre, separate costs for the prime $2$ and the denominator, and the [degree-twelve coordinate in (15.3)][emwcover]. For coprime $`x\gt D\gt 0`$ the weaker form of [Corollary 15.14, equation (15.21), p. 172][emw1514] obtained by dropping two factors at least one is

```math
U=P_1(x-D)P_1(x)P_1(x+D)\gt 
\frac{2x^\chi}{2345D^{5/3}} .
```

The order-one prime factors must be counted separately in the neighbours. In the example in EMW §15.1, $`P_1(10)P_1(12)=30`$ while $`P_1(120)=15`$.

Suppose $`A+B=C`$ with $`A\gt B\gt 0`$ and $`\gcd(A,B)=1`$. Put $`e=\gcd(C,A-B)\in\{1,2\}`$, $x=C/e$ and $D=(A-B)/e$. Indeed $e$ divides $2A$ and $2B$. The neighbours are $2B/e$ and $2A/e$. The odd prime contributions to $U$ agree with those in $`P_1(ABC)`$. The prime $2$ can occur at most once in $U$, since if both neighbours are even one is divisible by $4$ and the other has valuation one. Thus $`U\le2P_1(ABC)`$ and the cited corollary implies

```math
P_1(ABC)\gt \frac{x^\chi}{2345D^{5/3}}.
```

This is a conditional use of EMW. For $D$ comparable to $x$ the right side tends to zero. The hypothesis that a table nearly covers the time circle gives no such small step in this calculation.

### Prime orders in a primitive sum

[B Theorem 1.1, p. 1][beal1] concerns positive bases and integer exponents at least three in $`x^i+y^j=z^k`$. Its conclusion is a common prime divisor of the bases. Theorem 1.2 on that page requires three pairwise coprime nonzero integers $`T_i`$ summing to zero, with every prime divisor of each term occurring to order at least three. For $`P_3(y)=\prod_{p\ge5,\,v_p(|y|)=3}p`$ it includes, for every pair $`i\ne j`$,

```math
\max_k |T_k|\lt 2^{65}P_3(T_iT_j)^{37500/5027}.
```

The paper uses [two covers of degrees six and twelve, §3.1, pp. 8–9][bealcovers]. Their rational flags are distinct from the algebraic marks. For a primitive sum $`A=B+C`$, [Lemma 3.1 on p. 9][beal31] proves nonrationality on the first cover for integers with $`|A|\le\min\{|B|,|C|\}`$ and on the second for Eisenstein integers. [Equation (4.3) on p. 14][beal43] then uses the unrestricted weights in ASH.

For a relation $`\sum_{i=1}^3 h_i v_i=0`$ with nonzero coefficients, divide the three products by their common gcd. Any prime dividing two reduced terms would divide the third, so the reduced terms are pairwise coprime. Fullness must be tested after reduction. With speeds $(1,8,16)$ and coefficients $(8,1,-1)$ the products $(8,8,-16)$ are all three-full. The primitive terms $(1,1,-2)$ fail the test. For a separate relation on actual nearest integers, repeat the normalization and exclude zero terms first.

## What the formal checks cover

* The [Family 379 scope][f379] distinguishes the finite-dimensional construction from the infinite-dimensional extension in EG. The [Lean diagonal law][diag] on a convex Euclidean chart includes joint convexity among its assumptions. The [Family 382 scope][f382] explicitly excludes general tensor bounds and adelic comparison of Hodge filtrations from its Comparator statements.
* The [Family 385 guide][f385] covers two targets, Beal's conjecture and Fermat's Last Theorem. It records a difference between the Beal proof in Lean and the one on paper. It does not list the main results of SAC, EMW or ASH as formalized. The [Beal challenge][t1] and [Fermat challenge][t2] state the targets with placeholders for the proofs. The solution gives a [common prime][main], deduces [the gcd formulation][gcd] and uses [reduction to coprime bases for equal exponents][flt].
* [Andrew Sutherland's verification report][mit], updated 15 December 2026 at 15:21 UTC, records successful checks of both targets and per-module replay of 925 modules in Lean and lean4lean, using Lean 4.34.1 and Mathlib `d13f23b7`. It also records an initial memory failure before the export checks were repeated serially and an incompatible cross-version lean4lean export reader. The per-module and export results must be distinguished.
* The solution invokes [Spectral.inequality][leanineq] directly in [the main proof, line 36][main]. The [input and bound][leaninput] take a totally imaginary Galois field, one nonzero integral row and its conjugates, a single [positive frequency interval][leanband], and a Gram matrix of the form $`I+T^*T`$ at each embedding. The integral matrix underlying $T$ includes the conjugate rows and two zero rows. Each integral flag basis has determinant one and gives a nonzero denominator in the slope. The two-layer test requires bounds for **every** [approximate derivation in the definition][leanjet]. For every line, half the total flag mass minus the flag mass on that line must exceed the reciprocal width $`1/u_{\min}-1/u_{\max}`$ by a uniform positive margin. This is stricter than allowing equality in the stability test of ASH Theorem 2.1. The [Lean replay log][leanlog] and [lean4lean replay log][l4llog] include the inequality module on lines 608 and 596 respectively, counting from one.

These checks give evidence for the stated formal targets and the listed module. They do not verify the more general printed spectral inequality, the arithmetic substitutions above or the Lonely Runner argument.

## PDF integrity

For each file, the SHA-256 digest is computed from the unmodified PDF bytes. The Git object identifier is SHA-1 of the ASCII bytes of `blob `, the decimal byte count, a zero byte and the file contents, in that order. All seven computed identifiers matched the PDF objects at the pinned commit. The four Family 385 files total 601 pages.

| Key | Bytes | SHA-256 | Git object |
| --- | ---: | --- | --- |
| EG | 861799 | `7800f8d812fefb03a080baf10662fa905cb932aaa3da94c8897eb8477fc385e5` | `454c78cb02f90e80dd10cfa59c3e46ea16a5b818` |
| ATG | 1113805 | `532b755b3da3966c6bcca40d8fc0ecbace19c87170c0ee0eb41456185f763a68` | `cb65493f4f15f8bfd72137a14c37a96dae2e2c3e` |
| AH | 2118817 | `aba24566c27884a0f6a8759927da9ba260f192465ff43f74e4b3d2bd9ab4b7d9` | `f0c06d5cc92f3feba11e4b48a36d86a559be1d62` |
| SAC | 1300293 | `d400b721522aebdc2983d95606d46dbabc8948c830ad9e5718b8d01ff70caa02` | `5dcc41feb6cfc201c1fe3c93bf2bb8a5de74cfbf` |
| EMW | 1611873 | `e761086241d8bdd6d9fd0009a4fec6be7eae86393e5eb5a9598257ac16d8d6ce` | `7abd35ac6c69e0e8583b3dfab8f68014dffbd9dc` |
| ASH | 1733582 | `ceb103a5340739235684658f612f1eeebae88ffa1ba492c72710cf0fd58598b1` | `45f394bf58f3f027c66693ba81d364f7a7e49c59` |
| B | 684661 | `3f090021c5c0f91171a41263b1286b29cba1c7c12d13b3a15ac820b7330389fe` | `4ac22917c6350102009d13c0cfc752031cce68da` |

[EG]: https://raw.githubusercontent.com/openai/math/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf
[EG-notice]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/README.md
[ATG]: https://raw.githubusercontent.com/openai/math/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf
[ATG-notice]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/README.md
[AH]: https://raw.githubusercontent.com/openai/math/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/paper.pdf
[AH-notice]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/README.md
[SAC]: https://raw.githubusercontent.com/openai/math/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/paper.pdf
[SAC-notice]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/README.md
[EMW]: https://raw.githubusercontent.com/openai/math/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/paper.pdf
[EMW-notice]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/README.md
[ASH]: https://raw.githubusercontent.com/openai/math/d8a83e95f2784780115951f4e26343f0de305676/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/paper.pdf
[ASH-notice]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/README.md
[B]: https://raw.githubusercontent.com/openai/math/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/paper.pdf
[B-notice]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/README.md
[eg11]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L39-L58
[eg53]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L161-L166
[atg11]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L234-L288
[atg21]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L457-L518
[atg81]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2030-L2064
[atgb1]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7412-L7477
[ah1]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L386-L414
[ah2]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L13949-L13974
[sac13]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L215-L239
[sac22]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L998-L1043
[sac712]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L5796-L5815
[sac1012]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L7638-L7661
[sac1113]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L8485-L8518
[sac137]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L9823-L9844
[sac155]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L10515-L10681
[emw1]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/build/main.tex#L238-L274
[emw66]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/build/main.tex#L3704-L3735
[emw153]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/build/main.tex#L12976-L13033
[emw1514]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/build/main.tex#L14056-L14065
[emw161]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/build/main.tex#L14274-L14286
[ash21]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/build/main.tex#L793-L853
[ash22]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/build/main.tex#L938-L952
[ash24]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/build/main.tex#L1137-L1152
[ash33]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/build/main.tex#L1580-L1595
[ash34]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/build/main.tex#L1647-L1665
[ash68]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/build/main.tex#L6780-L6885
[beal1]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L115-L156
[beal41]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1516-L1535
[repo]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/README.md#L3-L12
[history]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/history.md
[commit]: https://github.com/openai/math/commit/d8a83e95f2784780115951f4e26343f0de305676
[older1]: https://github.com/openai/math/commit/3344da59991ed94f9ba711217b29c1d760badfa6
[older2]: https://github.com/openai/math/commit/0a7d702ba75db81ba09de7600adeefcd637588c1
[community]: https://github.com/mathcommunity/oai-math-revised/commit/d8b3958e2d36a6bbce47447cc8c7878ed881079d
[issue99]: https://github.com/mathcommunity/oai-math-revised/issues/99
[f379]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/docs/379.md#L15-L17
[f382]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/docs/382.md#L14-L24
[f385]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/docs/385.md#L10-L23
[diag]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/LinearAlgebra/SpectralBooks/SpectralFlatLaw.lean#L98-L112
[t1]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/ComparatorChallenges/Beal.lean#L20-L29
[t2]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/ComparatorChallenges/FermatLastTheorem.lean#L20-L25
[main]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/Main.lean#L31-L44
[gcd]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/GCD.lean#L33-L47
[flt]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/FermatLastTheorem.lean#L32-L38
[leanineq]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/SpectralBound/Inequality.lean#L21-L32
[leaninput]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/Spectral.lean#L21-L132
[leanband]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/Band.lean#L10-L61
[leanjet]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/Jets.lean#L14-L31
[mit]: https://math.mit.edu/~drew/beal/
[leanlog]: https://math.mit.edu/~drew/beal/logs/replay-results.txt
[l4llog]: https://math.mit.edu/~drew/beal/logs/l4l-results.txt
[atg58]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1279-L1281
[sac714]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L5968-L5976
[sac103]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L7604-L7617
[ash23]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/build/main.tex#L1068-L1096
[ash27]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/build/main.tex#L1098-L1117
[emw27]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/build/main.tex#L925-L955
[emw28]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/build/main.tex#L1085-L1094
[ash11]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/build/main.tex#L318-L339
[emwcover]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/build/main.tex#L13063-L13086
[beal31]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L822-L832
[beal43]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1246-L1268
[sac79]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L5938-L5946
[ashdata]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/build/main.tex#L678-L792
[bealcovers]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L711-L746
