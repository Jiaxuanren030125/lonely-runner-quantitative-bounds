# Research handoff

**Jiaxuan Ren · Research edition 2.0 with Supplements 1 and 2 · 27 December 2026 UTC**

[Copy in English](#english) · [复制中文交接词](#chinese) · [Seven-page guide, LaTeX](supplements/research-update.tex) · [Pinned mathematical sources](https://github.com/Jiaxuanren030125/lonely-runner-quantitative-bounds/tree/102d601f16685a45da2506a31eb2802794bfc272/supplements)

**The general Lonely Runner Conjecture remains open in this project.** The first question for a successor is whether a near cover must have many pairs of speeds with reduced height at most a constant times $N$. The current exponent is $2.16$ with the external inputs below. The proposed way to reach linear height is to estimate how often a third runner is present at the *actual time* when two specified runners return.

## Where to start

| Read in this order | What to check |
| --- | --- |
| 1. [Guide, pp. 3–5](https://github.com/Jiaxuanren030125/lonely-runner-quantitative-bounds/blob/102d601f16685a45da2506a31eb2802794bfc272/supplements/research-update.tex#L121-L283) | The proposed bound is marked (*) on p. 3. Page 4 explains why a lattice count loses information. Page 5 expresses the same question as a sum over ordered pairs. |
| 2. [Return lists, §§1–6](supplements/returns/returns.tex) and [the excess lemma](supplements/returns/excess.tex#L8-L62) | The same entry must work for both slower rows of a triple. A list may depend on the table and weights but is fixed before observing time. Check Proposition 2.1 and the four factors in §3 together. |
| 3. [Large lattice unions](supplements/returns/union-example.tex) | The speeds are integers and the additive energy is small. The avoidance measure tends to $e^{-2}$, so the example refutes a proposed unsigned bound that omits near coverage. |
| 4. [Prime reduction, §1](supplements/returns/prime-reduction.tex) | The large-prime conclusion holds simultaneously on one extracted, normalized subfamily. Example 1.2 shows what can go wrong on the input table. |
| 5. [Height, §§1 and 25](supplements/height/height.tex) and [the earlier extraction](proofs/main-theorem/10-representative.tex) | Trace the passage from polynomially bounded speeds back to unrestricted inputs. [Section 25](supplements/height/height-transfer.tex) proves the transfer. Section 26 has additional hypotheses. |

To read the guide as a typeset document, run `tectonic research-update.tex` inside `supplements/`. Each article compiles from its own directory. The older [four-page summary](research-summary/Jiaxuan_Ren_LRC_Research_Summary.pdf) and [main paper](papers/main-paper.pdf) describe the $2.856$ baseline. The supplement supplies the subsequent proofs in LaTeX.

## What the project shows

Let $V$ contain $n\le N$ distinct positive integer speeds relative to a stationary runner. All $n+1$ runners start together. Write $\lVert x\rVert$ for the distance to the nearest integer and use probability measure on the time circle.

```math
G_N(V)=\Pr_t\big(\lVert vt\rVert>1/N\ \text{for all }v\in V\big),
\qquad L(i,j)=\max(i,j)/\gcd(i,j).
```

* **Whole-table bound.** Given (J), (G) and the earlier inputs, some absolute $c>0$ works for all sufficiently large $N$. If $G_N\lt c$, at least $cN^2$ ordered distinct pairs satisfy $L(i,j)\lt N^{54/25}$. The input speeds have no upper bound. The exponent $54/25=2.16$ concerns ratios of speeds. It gives no direct improvement to the distance bound.
* **Return lists.** For each speed $i$ prescribe at most $\lfloor N^{10^{-9}}\rfloor$ residues modulo $i$. There are absolute $c,\delta>0$ such that the following test suffices for large $N$. Mark at most $\delta N^2$ unordered pairs. If every triple avoiding marked pairs has at least one entry $a$ of its fastest row $i$ satisfying $0\lt\lVert va/i\rVert\le N^{-1+\delta}$ for both slower rows $v$, then $G_N\ge c$. The [common-return corollary](supplements/returns/returns.tex) requires a bound on the multiplicity of coincident centres.
* **Prime reduction.** At step $j$, delete the $m_j$ current speeds that are not divisible by $p_j$ and divide the rest by this prime. Keep $N$ fixed. For fixed $0\lt\delta\lt1/2$, if $\max_j m_j/N\le 1/2-\delta$ and $\max_j m_j/(Np_j)\to0$, the original tables form a near cover if and only if the final tables do. The finite number of steps may grow with $N$.

In the height proof, (J) is a relative logarithmic Jacobian inequality and (G) is nonvanishing for Dirichlet functions in the specified half-plane. [The height paper](supplements/height/height.tex) gives the exact inputs from OpenAI Families 383 and 384. With (J) alone added to the earlier inputs the range is $b>35/16$. The return-list and prime-reduction arguments require neither of these two inputs. The drafts have had internal AI-assisted checks of varying scope. External peer review and formal verification of the project proofs remain outstanding.

## The open estimate

A near cover has $N\to\infty$ and $G_N\to0$. Suppose it is dispersed, meaning that for **every fixed** $B>0$ only $o(N^2)$ ordered distinct pairs have $L(i,j)\le BN$. This is exactly the type of sequence obtained by diagonalizing a failure of uniform whole-table linear height.

Extract a genuine subfamily of polynomial height after common division, retaining $N$. Along a subsequence take the [partition, widths and weights in §3](supplements/returns/excess.tex). Use the ordered products $XXX,YXX,XYX,XXY$ and their prescribed factors. The construction gives $|X|\ge(1/2-o(1))N$ and additive energy $E_+(X)=o(N^3)$. No analogous energy bound is imposed on $Y$. For a triple $e=(i,j,k)$ of type $\tau$ let $W_e=c_\tau\int\pi_e(t)\,dt$ and $B_e=8c_\tau s_i s_j s_k/N^3$. Use lists of the same length as above with tolerance $2/N$. Let $\mathcal U$ contain the triples passing both tests at the same entry. No marked pairs are needed here. The two inputs are

```math
\liminf\sum_e (W_e-B_e)\ \ge\ \frac{564662584091}{44800000000000}\ >\ 0.0126,
\qquad \sum_{e\in\mathcal U}(W_e-B_e)\le o(1).
```

**Missing upper bound.** For each hypothetical dispersed near cover, is there one subsequence with one admissible choice of data and lists on it such that

```math
\limsup\sum_{i\ne j}p_{ij}d_{ij}\le0.0126\,?
```

Fix the first two **original** slots, even when the fastest row is third. Let $p_{ij}$ be the probability of the pair hitting at the prescribed widths with distinct centres. Define $d_{ij}$ as the conditional mean on this event of the **sum** of weights $c_\tau\pi_e(t)$ over the remaining third rows minus the reference sum $a_{ij}=2\sum_k c_{\tau(i,j,k)}s_k/N$. The sum runs over all eligible triples outside $\mathcal U$, including those with zero actual weight. Put $d_{ij}=0$ if $p_{ij}=0$. The [identity on p. 5](supplements/research-update.tex#L225-L283) gives

```math
\sum_{e\notin\mathcal U}(W_e-B_e)
=\sum_{i\ne j}\left[p_{ij}d_{ij}-a_{ij}\left(4s_i s_j/N^2-p_{ij}\right)\right].
```

The correction is nonpositive and its total tends to zero under dispersion. Thus the proposed upper bound would contradict the strict margin. It would give whole-table linear height. The stronger [assertion H](OPEN_PROBLEMS.md) asks for the pairs inside **every prescribed half**. Even H would leave concentration, finite-size and endpoint questions at $N=n+1$. The speeds $1,\ldots,N-1$ have $G_N=0$ and attain equality at $t=1/N$.

### First test

On any simultaneous hit with distinct centres, the actual integer of the fastest row provides a successful entry. That entry can change with time. A short list has to be chosen in advance, so the comparison leaves some triples uncontrolled. Their signed excess is the quantity to bound.

Fix two actual nearest integers and the time interval where they persist. Split it wherever the full or shortened active sets, coincident centres or chosen representatives change. Integrate each completion by its duration. Subtract the reference volume once per original ordered triple, even if several list entries work. Check the two sides of the identity before estimating either. Membership in a union of lattices alone loses both the duration and the overlaps. A short three-row relation can still have all pair heights large. See [the quadratic example in §27](supplements/height/boundary-prime.tex) before trying to lower the exponent in the weighted-triple estimate.

## Copy a handoff

The following blocks identify the same fixed mathematical revision. Either one can be passed to another researcher without local files.

### English

```text
Please take over Jiaxuan Ren’s independent project on the Lonely Runner Conjecture. The conjecture is open here and the project has no counterexample.
You may revise any argument or choose a different approach.

Repository https://github.com/Jiaxuanren030125/lonely-runner-quantitative-bounds
Handoff https://github.com/Jiaxuanren030125/lonely-runner-quantitative-bounds/blob/main/RESEARCH_HANDOFF.md
Start with pp. 3–5 of the guide at the pinned mathematical revision.
https://github.com/Jiaxuanren030125/lonely-runner-quantitative-bounds/blob/102d601f16685a45da2506a31eb2802794bfc272/supplements/research-update.tex#L121-L283
Then read returns.tex §§1–6, excess.tex, union-example.tex and prime-reduction.tex under supplements/returns/.
For the height argument see supplements/height/height.tex §§1 and 25.

For n≤N distinct positive integer relative speeds, let G_N be the fraction of times with all ‖vt‖>1/N and put L(i,j)=max(i,j)/gcd(i,j).
The norm measures distance to the nearest integer. With n+1 runners starting together the conjecture permits equality at 1/(n+1).
With the stated external inputs (J) and (G), the project gives a whole-table exponent of 2.16, down from 2.856.
For some absolute c>0 and all large N, G_N<c forces at least cN² ordered distinct pairs with L<N^(2.16), with no original speed bound.
The return-list and prime-reduction arguments use neither (J) nor (G). These drafts have internal review only.

The first target is a whole-table cutoff of order N.
Suppose G_N→0 and, for every fixed B>0, only o(N²) ordered distinct pairs have L≤BN.
Extract an actual subfamily, divide out its gcd, keep N fixed and use the guide’s four ordered products and weights.
On an actual triple hit at distinct centres, the return label can change with time, whereas each short list must be chosen in advance.
Total signed excess has liminf strictly above 0.0126. The excess on triples passing the lists is at most o(1).
This forces the remaining triples to carry the strict excess.
For each hypothetical sequence, can one choose admissible data and lists along one subsequence so that
limsup Σ_{i≠j} p_ij d_ij ≤ 0.0126 for the remaining triples? This bound is open.

Here p_ij is the probability of a simultaneous hit by two rows at distinct centres.
The quantity d_ij is the conditional mean of the total remaining third-row weight minus its reference value, set to zero for p_ij=0.
First reconstruct the exact identity on p. 5 by partitioning actual time intervals.
Retain the integer labels, background, multiplicities and one volume charge per ordered triple.
The large lattice-union example has G_N→e^(-2), so it lacks near coverage.
The target would yield linear height for the whole table.
The prescribed-half assertion H and the exact conjecture would still require separate arguments.
```

### Chinese

```text
请接手 Jiaxuan Ren 的 Lonely Runner Conjecture 独立研究项目。一般猜想仍未解决，项目没有找到反例。你可以独立复核、修正或更换路线。

仓库 https://github.com/Jiaxuanren030125/lonely-runner-quantitative-bounds
交接 https://github.com/Jiaxuanren030125/lonely-runner-quantitative-bounds/blob/main/RESEARCH_HANDOFF.md
直接读补篇 2 第 3–5 页（固定版本）
https://github.com/Jiaxuanren030125/lonely-runner-quantitative-bounds/blob/102d601f16685a45da2506a31eb2802794bfc272/supplements/research-update.tex#L121-L283
然后读 supplements/returns/ 下的 returns.tex §§1–6、excess.tex、union-example.tex 和 prime-reduction.tex。
高度证明见 supplements/height/height.tex §§1、25。

同点起跑的总人数是 n+1。V 含 n≤N 个互异正整数相对速度，L(i,j)=max(i,j)/gcd(i,j)。
G_N 是所有速度同时满足 ‖vt‖>1/N 的时间比例，‖·‖ 表示到最近整数的距离。原猜想取 N=n+1，允许等号。
项目的书面论证使用相对对数 Jacobian 不等式 (J) 和狄利克雷 L 函数非消失输入 (G)，将整表约分高度指数从 2.856 降至 2.16。
存在绝对常数 c>0，对充分大的 N，若 G_N<c，则至少 cN² 个有序异行对满足 L<N^(2.16)。原速度无上限。
回返清单定理和逐素数归约不依赖这两项。目前仅作项目内部复核，未获外部同行评议，未做全链形式化。

首选问题是把整表的高度门槛降到常数倍 N。反设存在 G_N→0 的分散列，即对每个固定 B>0，只有 o(N²) 个有序异行对满足 L≤BN。
按指南提取实际子表并同除公因数，保持 N 不变，沿子列选合法的四类有序三元组、权和预选清单。
同刻三行异心命中时，最快行的实际整数编号可以随时间变，预先选好的短清单未必覆盖这些命中。
总超额的下极限严格大于 0.0126，清单内的超额上界为 o(1)。因此，清单外的部分必须承载这一严格超额。
对每条这样的假想列，能否沿某条子列选出一组满足全部条件的数据和清单，使下式成立？
limsup Σ_{i≠j} p_ij d_ij ≤ 0.0126。
这条上界仍待证明。若成立，就会与严格下界矛盾。

p_ij 是两行同刻异心命中的概率。d_ij 是在这一条件下，清单外第三行的总权重均值减去基准。p_ij=0 时取 d_ij=0。
保留真实最近整数、共同时间、背景和完整重数，每个有序三元组只扣一次体积。
先按时间段重算指南第 5 页的恒等式，再尝试证明上界或给出符合全部假设的反例。
已知格并反例有 G_N→e^(-2)，缺少近覆盖。解决这个上界可以推出整表线性高度，任意指定半表 H 和精确 LRC 仍需另证。
```

## Earlier work and audit routes

| Goal | First reading | Review or cross-check |
| --- | --- | --- |
| Understand the question quickly | [Four-page summary](research-summary/Jiaxuan_Ren_LRC_Research_Summary.pdf) | [Scope check](verification/independent-audits/16-summary/audit.md) |
| Check the half-table condition | [Supplement 1](supplements/half-cuts/half-cuts.pdf), pp. 1–8 | [Review and exclusions](supplements/half-cuts/REVIEW.md) and [five exact checks](supplements/half-cuts/verify.py) |
| Check the 2.856 baseline | [Monograph](papers/main-paper.pdf), pp. 5–8 and 299–300, then [three proof inputs](PROOF_DEPENDENCIES.md) | [Review directory](verification/independent-audits/README.md) and [external hypotheses](references/external-inputs.md) |
| Review a short independent result | [Sparse sampling](papers/sparse-sampling.pdf), Theorems 1.1 and 1.2 | [Interpolation and sampling audit](verification/independent-audits/11-sampling/audit.md) |
| Study the endpoint problem | [Endpoint tests](OPEN_PROBLEMS.md) and [full paper](open-problems/residual-discrepancy.pdf), §§1, 11, 12, 15 | [Endpoint audit](verification/independent-audits/10-discrepancy/audit.md) |
| Examine an arithmetic argument | [First-order information](papers/arithmetic-methods.pdf), §§9–13 | [Source audit](references/arithmetic-sources.md) and [arithmetic check](verification/independent-audits/13-arithmetic/audit.md) |
| Find a prior construction | [History](THEOREM_INDEX.md), [evidence register](data/evidence-register.md) and [counterexamples](FAILED_APPROACHES.md) | [Literature comparisons](references/literature-review.md) |

### The separate half-table question

The target in Supplement 1 is [Question 4.3](supplements/half-cuts/README.md#the-missing-estimate). Start with the fixed sampling fraction determined by the extracted residual group. Compute the joint hits using the same actual return label and displacement for every row, retain their full multiplicities and subtract the time mean. Control the sign after deleting the nearby ratios separately for each probe. The two additional hits need not be at different centres. An estimate for raw frequency multiplicities alone cannot be assumed, as [Example 7.3](supplements/half-cuts/REVIEW.md#integer-speeds-and-large-raw-multiplicity) shows.

### Other approaches in the base edition

An economical first project is to rederive the sampling argument from its deletion hypothesis. The same interpolation parameter must work for an entire batch. Then ask whether the necessary simultaneous bias can be ruled out **for all markings of a single random sample** with positive probability. A saving for a predetermined marking, or for most markings, does not suffice.

For work directly on the residual obstruction, freeze the signed endpoint records before sampling any blockers. A fixed power saving for the first randomly perturbed block with probability bounded away from zero along a subsequence of each potential failure would contradict Theorem 15.3. This is a question about the original common times and the original integer labels. A successful estimate on a surrogate model needs a comparison preserving the sign and size of the statistic. The related whole-table sample uses a different probability space.

A useful outside review would concentrate on the transfer in §§12–24 and the simultaneous use of the original modulus and the auxiliary modulus in §§34–37 of the monograph. Keep the same columns when applying the upper and lower divisibility estimates. The independent reports document what was checked and where another theorem is used.

## Reading the archive

1. Use the [notation guide](NOTATION.md) to translate between the speed count and the radius denominator. The first edition's study H is a bounded-height study. The current assertion H is a different problem.
2. Start with [base-edition statements](data/core-results.json). The [historical database](data/research-dependencies.json) contains all 483 numbered records and 54 selected companions through R019. A dependency can concern just one part of an older record. The data include 1,198 such directed uses. A heading in the archive is not a certification level.
3. Use [verification status](VERIFICATION_STATUS.md) and [reproduction instructions](REPRODUCIBILITY.md) before relying on a numerical bound. The [earlier edition](Lonely-Runner-Black-and-White.pdf) is preserved as published. The current papers specify the versions they use.
4. When reporting a change, identify the document, theorem, hypothesis, proof step and smallest examples you checked. State whether the issue changes the main conclusion or only a stronger suggested extension.

The programme can be changed freely. No part of the handoff presupposes that the determinant method or the proposed probabilistic approach will settle the conjecture.

