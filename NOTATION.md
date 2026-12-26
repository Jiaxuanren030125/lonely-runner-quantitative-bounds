# Notation and quantifiers

[Research handoff](RESEARCH_HANDOFF.md) · [Proof guide](PROOF_DEPENDENCIES.md) · [Historical index](THEOREM_INDEX.md)

## Supplement 1

In [Random Halves and Simultaneous Returns](supplements/half-cuts/README.md) write $W=R\sqcup S$ for the extracted table, $M=|R|$ and $Y\subseteq R$ for a prefix of a uniform permutation of $R$. Its complement is $A=W\setminus Y$. The half size is $`\lceil N/2\rceil`$, with $N$ fixed on taking a subset. $Z_Y$ counts every hitting row and $C_Y$ counts distinct active rational centres. Both discrepancies subtract $2|Y|/N$, even for the centre count. The Bernoulli experiment in Appendix D samples the whole table. The cut and the probability space in the earlier endpoint paper have their own conventions.

## Two questions about the circle

All starts coincide. The relative velocities are the **distinct positive integers** in a set $V$. A row consists of the intervals belonging to one speed. In this edition $`n=\#V`$ counts speeds relative to an observer, so the usual runner count is $n+1$. Fix $`N\ge n`$ separately. Deletions leave $N$ unchanged.

- $`\mathbb T=\mathbb R/\mathbb Z`$ carries probability measure. Write $`\lVert a\rVert=\min_{m\in\mathbb Z}\lvert a-m\rvert`$ and $`\langle a\rangle\in[-1/2,1/2)`$ for the signed representative.
- $`B_v(t)=\mathbf1_{\lVert vt\rVert\le 1/N}`$ is a hit. For $`S\subseteq V`$, put $`Z_S=\sum_{v\in S}B_v`$, $`F_S=\mathbf1_{Z_S=0}`$ and $`G_N(S)=\int F_S`$. The convention on endpoints matters for pointwise statements. It has zero cost in the integral.
- $`M(V)=\max_t\min_{v\in V}\lVert vt\rVert`$ is the distance in the conjecture. The goal is $`M(V)\ge1/(n+1)`$. In contrast, $`G_{n+1}(V)\gt 0`$ is equivalent to **strict** improvement on that threshold by continuity. The symbol $`M_S=(Z_S-1)_+`$ in the sampling paper counts repeated hits.
- A near cover has $`N\to\infty`$ and $`G_N(V)\to0`$. A minimal near cover has in addition, for each fixed $`\delta\gt 0`$, some $`b_\delta\gt 0`$ such that every deletion of at least $`\delta N`$ rows leaves $`G_N\ge b_\delta`$ eventually. This does not require sensitivity to deletion of a single row.

## Arithmetic quantities

| Symbol | Meaning |
| --- | --- |
| $H(S)$ | $`\max S/\gcd S`$ for nonempty $S$. This common height differs from the assertion named H. |
| $L(u,v)$ | $`\max(u,v)/\gcd(u,v)`$, also the larger entry of the reduced ratio. |
| $`P_b(S)`$ | Number of ordered **distinct** pairs in $`S^2`$ with $`L\lt N^b`$. |
| $`P_{\le h}(S,U)`$ | Number of ordered distinct pairs in $`S\times U`$ with $`L\le h`$. When equal speeds are allowed in the sampling count they contribute at most $N$. |
| $`E_+(S)`$ | Number of ordered quadruples in $`S^4`$ with $a+b=c+d$. Low energy means $`o(N^3)`$. |
| $`d[KN]`$ | $d$ times the integers from $1$ to $`\lfloor KN\rfloor`$. A translated progression has a separate translation. |
| $`m_v`$ | Actual nearest integer to $vt$ at a hit. Its value is attached to a common $t$, and its centre is $`m_v/v`$ modulo one. |
| $h$ | A primitive integer relation on a selected ordered triple. The simultaneous argument requires $`h\cdot v=h\cdot m=0`$ for that triple. |
| $q$ | In the determinant argument, the modulus of the given projective congruences. It can be composite. Coprimality and common classes are specified locally. |

Dividing every speed of a set by its gcd preserves the measure and pair heights. Dividing different rows by unrelated factors need not preserve their common times.

## Two scales and two samples

In the discrepancy argument $`W=Z\sqcup W_f`$ is a minimal near cover. The slow group $Z$ is negligible in speed relative to $T$ and need not be negligible in size. The low-energy residual group is $`R_*`$, written $R$ in the summary. A cut splits $`W_f`$ into $X$ and $Y$. The primed sets are fixed-band restrictions. The right endpoint $`t_{xm}=(m+1/N)/x`$ uses the **actual** integer $`0\le m\lt x`$. A frequency $ky$ has multiplier $k$ and probe speed $y$. There need be no speed in the table equal to that frequency.

A random subset of **blockers** in the discrepancy report changes an endpoint predicate while retaining exit and probe labels. A random sample $E$ of the **entire table** in the sampling paper admits a marking $`S\subseteq E`$. The two probability spaces answer different questions. In the latter problem the further deletion producing $`S_i`$ depends on the probe $i$.

Constants implicit in $O$, $o$, $`\ll`$ and $`\gg`$ refer to the limit stated in each assertion. In particular $`o_K(N^2)`$ is for each fixed $K$, and does not allow an arbitrary growing $K$. The papers record when a slowly growing sequence is obtained by a diagonal argument. Historical studies can reuse symbols locally. Their definitions govern their statements.

