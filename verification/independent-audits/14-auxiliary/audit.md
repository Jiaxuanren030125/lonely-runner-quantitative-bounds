# Mathematical audit of Arithmetic and Analytic Tools for Sets of Integer Speeds

**Finding.** The arguments in §§1–13 support the conclusions with their stated hypotheses. The application at exponent $2.856$ depends on two results of the companion paper. The fraction estimate and the estimate for varying forms have separate hypotheses. No conclusion about every prescribed half of a near cover follows.

The version examined has SHA-256 prefixes `fc5606f9d78a43f9` for the article body, `ca9ccde151d90cfb` for the abstract and `15ae442d6fb02292` for `check_tools.py`. The body runs from the first section through the bibliography, with LF line endings and a final newline. The abstract is its text alone without surrounding whitespace. Equation and theorem numbers below refer to the auxiliary article unless indicated.

## Scope and arithmetic estimates

**§1.** For $`1\le n\le N`$ distinct positive integer speeds starting together and $`N\gt 2`$, the complement of closed hits is open. Nonemptiness is equivalent to positive measure. The example $`1,\ldots,N-1`$ has $`G_N=0`$ and attains equality at $`1/N`$, as the circular gaps among $`0,t,\ldots,(N-1)t`$ show. Throughout the audit, restricting the set preserves the denominator $N$. Common dilation preserves pair heights, valuation differences and Haar measure. Pointwise nearest integers can change.

**Lemma 2.1 and Theorem 2.2.** Factoring a reduced fraction gives the height identity. Projection onto independent prime coordinates separates the normalized speeds, including rank zero. In the weighted induction, removing $p$ in a cell with valuations $i,j$ contributes

```math
p^{(1-u)(i+j-2\max(i,j))+\tau(|i-j|-1)_+}.
```

This accounts for the two vertex masses and the lcm cutoff together. The normalized edge distribution need not have the vertex distributions as marginals. Summing on diagonals forces a common maximizing index for large $p$. With $s=1-u$ the combined tail $d$ satisfies $`d\ll p^{-s}d^u+d^{2u}`$ and $d=o(1)$, hence $`d\ll p^{-1}`$. The two discarded masses have exponents $2u$ and $`1+s-\tau`$, both strictly larger than one. The proof would lose this summability at either endpoint.

A retained edge has at most one departure of one level at each prime. Therefore $`\mathrm{lcm}(v,w)=Pac`$ even if $a$ or $c$ shares factors with $P$. For fixed $a$, the harmonic sum over $`Pa/(2R)\lt b\le Pa/R`$ is at most two. The dyadic sum in $`PA^2`$ has geometric tails on both sides of $F$. Restoring small primes costs a finite constant. Removing the prescribed primes before applying this uniform estimate avoids a cost for each prescribed prime. The last dyadic step contributes $`2^{-s|i-j|}`$, summable over interval differences. This verifies the weighted estimate directly. The [Green–Walker interval estimate, Theorem 1.1](https://arxiv.org/pdf/2012.02078v2#page=1) and the [weighted lcm estimate, Proposition 6.3](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-weak-inhomogeneous-Duffin-Schaeffer-conjecture-September-25-2026/build/sections/arithmetic.tex#L254-L271) provide context.

**Lemmas 3.1–3.2 and Theorem 3.3.** The missing exponents at an undeleted prime of order $e$ are $`(2-e)_+`$ and $`(3-e)_+`$. For $(72,12)$ one must use $(6,1)$. The single square $`p^2`$ gives $F=p$ and $B=1$ with no deletion. The list of consecutive speeds contains ratios $`2^j/1`$ of unbounded height with radical two.

After common division, fix $a$, a divisor of $a$ and the outside radical of $b'$. The remaining support has at most $`(\log N)^{1+\xi}+O_C(\log N)`$ primes. Counting exponent vectors gives $`N^{2C\xi+o(1)}`$ choices. Thus the exception count is $`O(N^{2-\delta/2})`$ because $`2C\xi\lt \delta/2`$. Both sides pass together on the specified dense family. Primes dividing at least $`N/(\log N)^{\xi/2}`$ normalized rows consume $`O_C((\log N)^{1+\xi/2})`$ of the budget.

**Corollary 3.5.** The statements of Theorems 1.2 and 11.1 of the companion paper supply Assumption 3.4 at $`\beta=357/125`$. The extraction gives actual subsets at the same denominator and a fixed polynomial bound after common division. This audit checks the implication from those statements. It does not independently establish their longer proofs. In a contradicting sequence the deletion exponent $1/j$ eventually fits any fixed $`\xi_1\lt \delta/(4C)`$ chosen after extraction. With $`\delta=\min(\varepsilon/2,1/40)`$, the exponent $`3-\beta-3\delta`$ is at least $0.069$, and $`(2-2\delta)/\beta\ge250/357-\varepsilon`$. Each pair uses its own height. The successful pairs may vary with the deleted primes. The older alternative at $`3+\gamma`$ follows here through its low-pair branch alone. This supplies no uniform claim up to avoidance measure $1/60$.

## Chains, lattices and determinants

**Proposition 4.1.** A zero avoidance measure excludes even a single strictly safe time for the entire finite set. Each protected subset needs its own strictly safe time. If there is no qualifying prefix, summation by parts bounds the weighted level counts by $1-1/p$. With the original $h$ fixed, $`L_0\gg h^{2/3}`$ and $`(h^{7/12}+1)w=o(L_0)`$. In the sparse case the later error $`h2^{-w}`$ fits the margin $1/(2h+1)$. In the dense case the disjoint residue classes give absolute error at most $`p^{-f}`$ per class before conditioning. The resulting $`O(h^{-1/2}\log^2 h)`$ is smaller than $`h^{-5/12}`$. The level decrements add to $a$, with each outside speed charged once for this prime.

**Proposition 4.3.** In the [higher abc comparator statement](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/SharpHigherABC.lean#L29-L60), take both fields rational, the degree bound one and the parameter $u=1$. The field cost is one and the ramification term vanishes. Primitivity turns unequal orders into divisibility of the product. This checks the specialization as a hypothesis. The comparator file provides the statement.

Coloring retains a subpower fraction of the list and makes the two endpoints of the telescoping tuple coprime. The inverse $`t_i=s_i/s_{i-1}`$ ensures that the exceptional polynomial remains nonzero after substitution. The common prime set costs at most $`N^C`$ once. The final exponent is negative since $`\lambda C\lt \delta/2`$ and $`r\delta/2\gt (1+\lambda)C`$. For a nonzero difference $h$, adjoining its primes costs at most another $`N^C`$ whenever a representation exists. Since $`\gcd(a,b)\mid h`$, the remaining orders survive reduction unchanged.

**Theorem 5.1 and Proposition 5.5.** The image kernel is $`\Lambda^\vee`$ in $`L^\vee`$. The covolume quotient and the layer indices agree because multiplication by $p$ identifies $`L_{t+1}/L_t`$ with $`pL_{t+1}/pL_t`$. Reducing in the original lattice throughout would miss this change. In the diagonal example the image orders are two and one for the dual and standard lattices. In the four-form example the normalized first column scales by $1/h$, preserving projective height, whereas $`m_{\{1,3\}}/m_{\{1,2\}}=(c-1)h`$. The $d+1$ distinct directions defeat a single nonzero binary form of degree at most $d$.

The logarithmic differential determinant follows by subtraction of the first normalized row. The additional product bound is Assumption 5.4. The [bounded-degree statement of Vojta's inequality](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/statements/VojtaConjecture.lean#L297-L326) alone does not supply the parameter uniformity used here. With $D$ independent of $m$, choose $`m\eta\ge D`$ and $`m\lambda\ge1`$. The product of violating points lies in the exceptional zero set. Successive coefficient extraction gives one homogeneous equation on the violating set. The grid loss $`dn^{r-1}`$ applies for fixed $`A,S`$.

**Propositions 6.1–6.2.** A shortest path through the sorted numbers minimizes the tree product by the cut exchange. Connecting child classes inside each parent maximizes all residue-level counts simultaneously for each fixed prime. The products $6,10,15$ confirm that different primes may require different trees. For $1,3,4,7$, reflection in time reduces the test to $`[0,1/2]`$. The first three restrictions leave $(2/5,9/20)$, blocked by speed seven. The reflected set $3,4,6,7$ attains $3/10$ at $1/10$.

The adjugate and primitivity give divisibility by the joint gcd. Cauchy–Binet counts unordered index subsets once. For exact resonances, expansion along the frequency rows leaves incidence minors of absolute value at most one. Primitivity is essential. With $x=(2,4)$, the two unit-weight root edges and $s=0$, the Jordan sum is $1+3=4$ while the reduced Laplacian determinant is one.

**Lemma 7.1 and Theorem 7.3.** The reciprocal substitution is invertible over integral formal power series at each unit lift. This gives both degree bounds on the common content. At a rational zero, division by $`B_iX-A_iY`$ gives an integer even for $`m_i=1`$. In the linear example the actual and modular zeros yield $1$ and $3/11$. In the quadratic example the linear coefficients are $50,-125,-175$ and a quadratic coefficient is $25$. Thus the content at five is exactly $25$. The exponent comparison requires fixed dimension, bounded degrees, two-sided scales and a nonzero derivative.

Multiplication by a primitive $F$ remains injective modulo every prime. Its coefficient rows form a saturated kernel by the rank hypothesis. Complementary minors give the real bound with $`K_*`$. In the Taylor index the kernel costs $`T_p(E')+j_pR'`$. In the ratio index it costs $`\nu B(E')`$ because the substituted equation survives reduction. The local estimates combine on disjoint prime sets.

A direct test of that last requirement uses $`F=X_1-X_2-X_3`$, capacities $(1,1,1)$ and $s=1$. The two rows $(2,1,1),(37,36,1)$ give all three absolute minors equal to $35$ for $q=5,D=7$. If instead $q=D=5$ and the second row is $(7,6,1)$, the same congruence tests hold and the maximal minors have gcd five. Multiplying the two separate lower bounds would incorrectly require $25$.

## Simultaneous times and exposed endpoints

**Lemma 8.1, Theorem 8.2 and Corollary 8.3.** Retaining the least speed at each rational centre preserves the union. A signed difference label has $g$ lifts in one period. The positive right sum for the overlap kernel underestimates its integral, with loss at most one rectangle per side. The nonzero-label error is bounded by both $`4/(DN^2)`$ and $2gF(0)$. The full-width zero label separately contributes $2/(NL)$. At fixed small ratios the nonzero-label mass itself can vanish.

At $t=1/11$ the two displayed resonances have integer layers zero and one. On the zero layer, the primitive cross-product multiplier has at most $`4V_*/(NH)`$ choices, each with time length at most $`2/(NV_*)`$. For a fixed pair, summing the weights before integration on the nonzero divisibility event yields $`4K/D`$. The three slot choices cost at most $12K$ per ordered pair. Polynomial size in the coordinates actually used gives $`\sum_a\sqrt{W(a)}\le N^{1+o(1)}`$ for each gcd label. The four successive selections preserve the required mass exponent.

Pointwise capacity cannot be weakened to an integral bound. Take $N=3$, speeds $(3,4,5)$ and relation $(1,-2,1)$. On $`[2/9,4/15]`$ the nearest integers are all one with distinct centres. Give this single ordered triple density $45/2$ there and zero elsewhere. Every pair completion has integral at most one, yet $W=9$ exceeds $8/H=4$.

**Proposition 9.1.** Division by $`g_0`$ changes a window step to $`D_i/\gcd(D_i,g_0)`$ without increasing its length. Two projective directions for one $i,b,c$ would give height at most $`2N^{3+\zeta+o(1)}`$, below the assumed cutoff. The divisor argument gives at most $`N^{o(1)}`$ completions per $`|t|`$. Surviving classes force $`Q,\max(|u|,|v|)\le N^{3\zeta}`$ and $`|P|\le N^{1+8\zeta}`$. The graph loss uses capacity at fixed $b,c$. An intersection larger than $`N^{62\zeta}`$ forces step height at most $`2N^{1+14\zeta}`$ and hence low pairs across the assigned classes. The last Cauchy–Schwarz estimate uses capacity at fixed $a,b$. Its small-intersection term is $`N^{3+62\zeta}=o(N^4)`$. The original ambient pair count is needed.

**Lemma 10.1 through Corollary 10.3.** The second moment yields $`|T|\ge\rho N/\sqrt2`$. For each selected difference the chosen endpoints determine at least $`\rho^5N^3/(2048\sqrt2)`$ walks. Their four labels recover each walk from the starting vertex. The factor $3072$ is sufficient. The minimal-growth argument agrees with [Petridis, Proposition 2.1](https://arxiv.org/pdf/1101.3507v3#page=5). The resulting sumset bound meets [Green and Ruzsa, Theorem 1.1](https://arxiv.org/pdf/math/0505198v2#page=2). In the integers the finite subgroup is trivial, so properness supplies the volume. Each removal takes a positive proportion of $N$. The converse follows from the progression sumset bound. The translated interval has energy at least $`N^4/(2N-1)`$, and the translated binary example has energy exactly $`2N^2-N`$. Both have large reduced heights by the difference bound on a gcd.

**Proposition 11.1.** The fourth power of sinc has the claimed normalization after multiplication by $3/2$. Splitting the absolute first moment at $`1/\pi`$ gives $`3/\pi^2`$. Each direction of the set difference costs only the one-sided translation loss. A relation supported on $`I\cup\{j\}`$ is determined by its $j$ coordinate. Deleting the indicated coordinate therefore gives joint Haar law, or the frequencies already lie on the $j$ axis. Truncation to exact phase measures before averaging in time justifies the factors $`1/q_j`$. When $`\max m_j=o(N)`$, the log-product error is bounded by $`O(\sum_j m_j^2/N^2)=o(1)`$, including a growing number of blocks.

**Lemma 12.1 through Corollary 12.3.** At $N=4$, the pair $1,3$ touches at $1/4$, while $1,5$ has a tied right endpoint won by speed one. The smaller-speed factor follows because any hit by such a speed removes the assignment. Integration from each gap start gives the minus sign. Reflection and even probe weights double its contribution. At $N=8,x=6,y=4$, the labels $0,3$ require separate readings of the probe weights at $0,2$.

For an independent sign check take $N=5$, $`C=\{1\}`$, $r=1$, $M=2$ and unit weights. Intersecting probe intervals with $(1/5,4/5)$ gives $1/20,0,-1/30$ respectively for the single probes $4,2,6$. Thus the positive integral in Corollary 12.3 requires a separate argument. With bounded cross ratios, a common centre has nonpositive contribution to the signed sum. The other terms number at most $`(3Mx+y)/N`$ per pair, giving the claimed stability under $`o(N^2)`$ pair deletions.

## Finite evidence and limits

Running `python -B check_tools.py` with assertions enabled reproduced all seven groups in §13.

| Check | Result |
| --- | --- |
| Radical inequalities | 4,096 cases |
| Exterior height | 500 cases, 153 changes under restriction of the dual lattice |
| Spanning trees | 142 primitive lists |
| Determinants and content | 154 pairs of coprime moduli and 98 quadratic cases |
| Signed overlap | 3,600 cases |
| Endpoint identity | 1,365 cases and 525 exposure marks, with signs negative 295, zero 446, positive 624 |
| Triple layers | 504 input choices and 454 pieces with distinct hit centres |

These checks exercise finite identities. They leave the asymptotic reasoning, the two companion inputs and the external hypotheses to their respective mathematical arguments. This is an internal mathematical audit. It makes no formal verification or priority claim.
