# Independent audit of the four-coordinate exclusion

**Finding.** I found no defect in the implication from the weighted triples in the main paper to the contradiction in *Forcing equations on four and five rows*. The crucial intermediate statement excludes a homogeneous equation of **any fixed bounded degree**, with coefficients allowed to vary along subsequences, on **any four positions of the freshly chosen five rows**. The column count here is $`N^{5w-4-o(1)}`$. Replacing it by $`N^{4w-3-o(1)}`$ would leave a gap.

This is an internal mathematical check. Its input is the conclusion supplied by *From a near cover to weighted triples*. I checked the interface, the subsequent counting and determinant arguments, and the arithmetic of the two extractions. The proof that an arbitrary near cover supplies the input, including the polynomial bound for a representative, needs its own review. No claim of a proof of the full Lonely Runner Conjecture or of formal verification follows.

The theorem names and source labels below identify the passages in the R020 main paper. The exact section texts examined are identified by their SHA-256 prefixes at the end.

## 1. What the assertion consumes

The table consists of at most $N$ distinct positive integer speeds starting together, on a representative of height at most $`N^C`$ with $C$ fixed. A common factor is allowed. A hit includes $`|v_i t-m_i|\le 1/N`$, where $`m_i`$ is the actual nearest integer. For each ordered triple there is at most one assigned primitive integral vector $h$ of full support. Its height $H$ lies between $`N^\kappa`$ and $`N^{1+o(1)}`$ for fixed $`\kappa\gt 0`$. At least one pair satisfies

```math
L(v_i,v_j)=\frac{\max(v_i,v_j)}{\gcd(v_i,v_j)}\ge N^{2.856-o(1)} .
```

A nonnegative weight $`\omega_e`$ is supported on simultaneous hits with the three centres distinct modulo one and both $`h\cdot v=0`$ and $`h\cdot m=0`$. Every two specified slots with specified speeds have total weight over their completions bounded *at each time* by $`K=N^{o(1)}`$. Saturation means $`\sum_e W_e\ge N^{2-o(1)}`$ with $`W_e=N^2\int\omega_e`$. All exponent errors are uniform within a table.

The proposition with source label `entry:triples` supplies all three pairs above or at the cutoff, $`H\le10^5N`$, pair capacity $9$ and total unscaled mass at least $1/8000$. Edges with zero mass can be deleted. These bounds suffice for `graph:input`. In particular equality at the pair cutoff is on the high side. The reduction uses no claim that different triples survive at a common time.

### From the actual centres to the exponents

Use $`g=\gcd(v_1,v_2,v_3)`$, $`d_i=\gcd(v_j,v_k)/g`$, $`X_i=v_i/(g d_jd_k)`$ and $`r_i=h_i/d_i`$. The $`d_i`$ are pairwise coprime and $`d_i\mid h_i`$. The $`X_i`$ are integral and pairwise coprime. The speed equation reduces to $`\sum r_iX_i=0`$, with primitive coefficient vector. Thus

```math
\gcd(r_j,r_k)=\gcd(r_j,X_i)=\gcd(r_k,X_i).
```

The cross product of $v/g$ with the nearest-integer vector is a nonzero integral multiple $`\tau h`$. If $`V=\max v_i/g`$, then $`|\tau|H\le 2V/N`$. At fixed $`\tau`$ all the possible integer vectors differ by integral multiples of $v/g$, giving an arc of length at most $2/(NV)$ in the folded time. At a fixed pair the directed difference $`(v_i m_j-v_jm_i)/\gcd(v_i,v_j)`$ equals $`\pm\tau r_k`$ and is nonzero. Its size is at most $`2L(v_i,v_j)/N`$. Each prescribed difference gives measure at most $`2/(NL(v_i,v_j))`$. These facts yield

```math
 W_e\le 8K/H,\qquad
 \sum_{k:\ D\mid r_k} W_{ijk}\le 8K/D .
```

The second estimate sums the pointwise weights on a pair event before integration. It works for a divisor chosen from the fixed pair. Counting completions separately here would lose a power of $N$.

After a dyadic restriction write $`H=N^{\alpha+o(1)}`$ and $`W_e=N^{-w+o(1)}`$, giving $`\kappa\le\alpha\le w\le1`$ and $`N^{2+w+o(1)}`$ edges. Each of the four common labels $`g,d_1,d_2,d_3`$ can be fixed in turn. For any one label, its value $t$ divides the two corresponding speeds. The pair bound and Cauchy–Schwarz give $`\sum_t\sqrt{W(t)}\le N^{1+o(1)}`$ by the divisor bound on each speed. Consequently the heaviest class remains saturated.

I checked the order of the divisor selections in `graph:sieve`. For six pair-dependent divisors $`D_{ij}\mid r_i`$, maximize the sum of their exponents by diagonal selection. If a residual $`R_{ij}=r_i/D_{ij}`$ shared a power-sized gcd with an integer in $`[1,N^4]`$ on a saturated family, one could choose the test integer separately at each pair and then choose one divisor per pair. This would increase the sum. Thus the sum **over pairs of the local maxima** saves a power for every fixed threshold. The missing coefficient $`r_k`$ has this bound directly. After deleting exceptional pairs and pairs of very small degree, the surviving tests still give a power saving at threshold $`N^{0.1}`$. For a threshold tending to exponent zero the exceptional count must be $`o(E_0/(N^2 D_{\max}\log N))`$, with $`E_0`$ the edge count and $`D_{\max}`$ the maximum pairwise coefficient gcd. The diagonal choice in the proof gives precisely this stronger relative estimate. It survives the later subdivision by that gcd.

### Why a single high pair suffices

Write $`s_i,\rho_i,\delta_i,\iota_{ij}`$ for the exponents of $`X_i,|r_i|,d_i,|R_{ij}|`$, and put $`\theta_i=\alpha-\rho_i\ge\delta_i`$. Fixing two residuals at a given pair determines the missing coefficient up to divisors of a known nonzero integer, so $`\iota_{ij}+\iota_{ji}\ge w`$. The maximum of $`s_i+\rho_i`$ is attained at least twice. At most one slot can fail the eligibility test of `graph:height`, since failure at two would impose opposite strict inequalities on their common edge. Take an eligible maximizing anchor $x$ and name the other slots so $`a=\iota_{zx}\ge b=\iota_{yx}`$. Then $`a\ge w/2`$. With $`\ell=\theta_y+\theta_z`$ and high pair $`u\gt v`$ having remaining slot $`k_0`$,

```math
s_x\ge 2.856-\delta_v+\rho_u-\rho_x
      =2.856-\ell+\theta_{k_0}+\theta_v-\delta_v\ge2.856-\ell .
```

For fixed length $k$, the screened walks have $`N^{2+kw-o(1)}`$ choices. With sums $`A_k,B_k`$ of the departing and arriving residual exponents, the walk product has at most $`N^{o(1)}(1+N^{A_k+B_k-s_x})`$ values at fixed anchor and endpoints. Indeed, the cancelled factor is subpower, and cross multiplication gives a nonzero difference of size at least $`N^{s_x-o(1)}`$ for distinct fractions. Divisor enumeration restores the signed factors. Step recovery costs at most $`N^{k\alpha-B_k+o(1)}`$ by solving for $`r_x`$ modulo the arriving coefficient after removing its subpower gcd with $`X_x`$. The first length with $`\max(A_k,B_k)\gt 1`$ can be oriented so $`B_k\gt 1`$. Comparing counts yields $`s_x\le1+A_k\le2+b`$, since the smaller increment was $b$. Combining with $`s_x\ge2.856-2\alpha+a+b`$ gives $`\alpha\gt 1/2`$.

For the sharper two-step bound, write $`V_i=D_{ix}X_i`$ and $`p_i V_z+q_iV_{y_i}=-r_{x,i}X_x`$. The eliminated quantity

```math
p_1q_2V_{y_2}-p_2q_1V_{y_1}
       =(p_2 r_{x,1}-p_1r_{x,2})X_x
```

cannot vanish. Otherwise $`p_1\mid p_2r_{x,1}`$ despite $`|p_1|=N^{a+o(1)}`$ and both relevant gcds being subpower. The right side after division by $`X_x`$ thus determines $`D_{xz}`$ up to divisors. Of $`D_{xz}`$ and $`D_{xy_1}`$ choose the one minimizing the residual exponent of $`r_{x,1}`$. Eligibility puts that exponent at most $a$. Recovery modulo $`|p_1|`$ now costs only a subpower, since both $`X_x`$ and the divisor have subpower gcd with $`p_1`$. Comparing $`N^{2+2w-o(1)}`$ walks with $`N^{3+o(1)}(1+N^{2(a+b)-s_x})`$ gives $`s_x\le1+2(a+b)-2w`$. The strict $`w\gt 1/2`$ is necessary for this inference.

Set $`\lambda=1-\alpha`$, $c$ equal to the sum of the exponents of $`D_{yx}`$ and $`D_{zx}`$, $d=a+b$, $`Q_0=2.856-\ell`$, $`Q'=s_x=Q_0+E`$. The resulting common range is

```math
\begin{gathered}
\lambda,\ell,c,E\ge0,\qquad 2\lambda+\ell+2c\le0.144,\qquad
1-\lambda\le w\le 1,\\
d=2-2\lambda-\ell-c,\qquad
1-\lambda\ge a\ge b\ge 1-\lambda-\ell-c\ge0.856+\lambda,\qquad Q'\le3 .
\end{gathered}
```

## 2. Label counts before and after projection

Fix the anchor and the common value $`d_0=\gcd(r_y,r_z)`$. This divides $`X_x`$, so $`q=X_x/d_0`$ is integral. The correct divisors at the row and column are $`D'_{ix}=D_{ix}/\gcd(d_0,D_{ix})`$. In fact $`d_0D'_{ix}`$ is the least common multiple, and the gcd identity above gives $`\gcd(r_i/d_0,q)=1`$ for $i=y,z$. Put

```math
 A=-r_z/(d_0D'_{zx}),\qquad B=r_y/(d_0D'_{yx}),\qquad t=A/B .
```

Reverse both signs if needed. The numerator and denominator are coprime units modulo $q$, and
$`t\equiv(X_yD'_{yx})(X_zD'_{zx})^{-1}\pmod q`$. This handles primes dividing both $`d_0`$ and $q$.

In each active column there are $`m_z\ge N^{w-o(1)}`$ original rows, with $`\sum_zm_z\ge N^{1+w-o(1)}`$. For a fixed column, $`D\mid B`$ allows at most $`N^{w+o(1)}/D`$ rows. A single $t$ costs at most $`N^{w-b+o(1)}`$ rows. For a fixed row the bound for $`D\mid A`$ controls the number of **columns**. Once the pairwise gcds of the $2r$ entries are subpower, the reduced numerator of $`t_i/t_j`$ retains a divisor of $`A_i`$ of size $`N^{a+o(1)}`$. Enumerating the divisors of this numerator gives at most $`N^{m_0+o(1)}`$ columns per specified rational value, where $`m_0=w-a`$. The two multiplicity bounds have different exponents.

A shortest vector in a ratio lattice may have nontrivial content. Write it as $h(P,R)$, with primitive coordinates of height $J$. The surviving modulus is $`M'=q/\gcd(q,h)`$ and $`M'/J\gg\sqrt q`$. For a compatible triple of shortest directions, fix two rows on the largest-height side. Write $`f_{21}=P_2/R_2`$, $`f_{31}=P/R`$. Divide $`P,R`$ by $`\gcd(P,P_2),\gcd(R,R_2)`$ respectively to get $P',R'$. The reduced height of $`f_{32}=f_{31}/f_{21}`$ is at most that of $`f_{21}`$. After grouping by the two divisors and a dyadic interval for $J$, the product of the uniform bounds on $`|P'|,R'`$ is $O(J)$. Thus $`(R'A_3,P'B_3)`$ belongs to an index-$`M'`$ lattice in a rectangle of half-length product $`O(J)N^{d+o(1)}`$. The index follows from coprimality of the two removed divisors and the unit $`t_1`$. Angular separation gives at most $`N^{\beta+o(1)}`$ directions with

```math
 \beta=d-Q_0/2=0.572-2\lambda-\ell/2-c .
```

If $`B_3/\gcd(B_3,R')\ge N^{0.59}`$, this residual divides the direction denominator. The column divisor count saves at least $`0.59-\beta\ge0.018`$ in the exponent. Otherwise divide both coordinates by the common factor $`\gcd(B_3,R')`$, a unit modulo $M'$. The scaled rectangle has half-length product $o(M')$ because $`2(b-0.59)-\beta\ge0.032`$. Only one direction remains. A residual of at least $`N^{0.1}`$ still saves a power. Below this, $`R'\ge N^{b-0.1-o(1)}`$ and $`|P'|\le N^{1.6-b+o(1)}`$. The reduced direction numerator shares a divisor at least $`N^{d-1.6-o(1)}`$ with $`A_3`$, so the earlier local maximum test applies. This proves that compatible triples cost $`o(m_z^3)`$ uniformly. The use of the column test at $0.1$ after the other screens requires a *fixed* power saving to absorb the divisor classes.

In the common-column proposition one also discards the exceptional quadruples examined below. Once all local exclusions total $`o(m_z^r)`$, convexity gives at least $`N^{1+rw-o(1)}`$ surviving incidences. Some fixed ordered tuple of $r$ distinct rows therefore occurs on at least $`N^{m-o(1)}`$ original labels, where

```math
m=rw-(r-1),\qquad m_*=m-m_0\ge L_r=1-r\lambda-(\ell+c)/2.
```

The count $m$ is a lower bound. No upper bound of this same magnitude is needed. The shortest bases are chosen before column selection, and the basis for an inverse ratio swaps both original coordinates. The incompatibilities consequently hold on every projection of the selected tuple. In the second extraction $m=5w-4$ even after one row is suppressed. The same original column can have a different vector from another column of the same rational ratio. All estimates below preserve this possibility.

## 3. Projection onto a triple of coordinates

Here I checked *Three ratios and the components of a plane cut*, in particular the union estimate and the lemma on a nested cut. Let $`U=t_1/t_2`$, $`V=t_1/t_3`$, $`W=t_2/t_3`$, so $`V=UW`$. Define

```math
B_*=2\beta,\qquad \zeta=0.57-\ell/5,\qquad \sigma=\zeta/8 .
```

The assertion for a union of $l$ bounded-degree curves in $`U,V`$ is an upper bound of
$`N^{m_0+o(1)}(N^\beta+lN^{\beta-\sigma})`$ labels. Paying $`N^\beta`$ separately for each curve would invalidate the later surface comparison. I tested the following points in its proof.

### Rational axes and weighted determinants

For each pair $(U,V),(V,W),(U,1/W)$ write the ratios as $`P/Q,P_*/Q_*`$. All four absolute entries have exponent $d$. In the first chart the numerator gcd has exponent $a$ and the denominator gcd has exponent $b$. In the others these exponents are reversed. The cancellation in each individual ratio is subpower. In particular $`\gcd(P,P_*)`$, $`|P|/\gcd(P,P_*)`$ and $`\gcd(Q,Q_*)`$ all have exponent at least $b$.

In a reduced lattice basis write the ratio as $`(u_1X+u_2)/(v_1X+v_2)`$, with $`X=[s_X:t_X]`$ and coordinate bounds $`S_X,T_X`$. The determinant is $`\pm q`$, each coefficient pair of a numerator or denominator is primitive by surjectivity, and $`S_X T_X\le N^{B_*+o(1)}`$. The aspect $`R_X=S_X/T_X`$ is at least one. If there are at least two values per axis, the second basis length is $`O(N^{d+o(1)})=o(q)`$, so no basis coordinate vanishes. A constant axis already costs at most $`N^{m_0+o(1)}`$ labels. A divisor of a fixed nonzero integer of polynomial size that divides $P$ or $Q$ is a unit at $q$. Requiring such a divisor of size at least $`N^{b-o(1)}`$ imposes an index of at least that size. Separation in the rescaled rectangle then costs at most $`N^{m_0+(B_*-b)_++o(1)}`$ labels.

This divisor argument applies when the original curve misses $(0,0)$ or $`(\infty,\infty)`$ in a chart. It also applies to a graph $`P_*/Q_*=\mathcal A(P,Q)/\mathcal C(P,Q)`$ with coprime equal-degree homogeneous forms. If $`\mathcal A(0,1)\ne0`$, the numerator gcd divides that integer. Otherwise $`P\mid \mathcal A(P,Q)`$, so $`|P|/\gcd(P,P_*)\mid\mathcal C(0,1)\ne0`$. The integer equations here exist because a bounded-degree irreducible curve containing enough distinct rational samples has a one-dimensional kernel in its actual degree. A second independent equation would have only boundedly many intersections with the curve. Clearing sample denominators and taking minors bounds the coefficients by a fixed power of $N$.

In the parameter plane, for degree $`h\ge2`$ in the second coordinate, the local determinant with $(K+1)h$ columns of bidegrees at most $(K,h-1)$ costs $`N^{B_*/h+o(1)}`$ distinct sample points. I checked the prime choice after excluding the bounded derivative locus. Each point excludes only a bounded number of primes in $`[N^\theta,N^{\theta+\epsilon}]`$ for fixed $`\theta\gt 0`$, so a bounded list suffices. Each used class has a simple second root. The integral power series in the first difference yields valuation at least $`\binom{(K+1)h}2`$. The length bound on the same determinant has exponent $`B_*(K+1)h(K+h-1)/2+o(1)`$. Taking $`\theta\gt B_*/h`$ and then $K$ large forces an equation of second degree below $h$, so only boundedly many samples remain in each of $`O_h(p)`$ classes. This argument is uniform in the bounded-degree curves. For $`h\ge3`$ or the divisor cases the desired saving follows from
$`\beta-\sigma\gt \max(0,B_*/3,B_*-b)`$.

It remains to treat curves of bidegree $(2,2)$ in all three charts. In a parameter chart let the primitive coefficients be $`c_{ij}`$ and let $`\mathcal H=\max |c_{ij}|R_X^{i-1}R_Y^{j-1}`$. For degree $(D,D)$ the multiples of this equation have dimension $`(D-1)^2`$, leaving $4D$ independent evaluations if there are sufficiently many distinct points. The complementary minors have a common integer quotient because multiplication by the primitive equation is injective modulo each prime. On scaling the monomials by their lengths, multiplication by the normalized polynomial has a maximal minor bounded away from zero for fixed $D$, by compactness. The quotient has absolute size at most

```math
 N^{4B_*D^2+o(1)}\mathcal H^{-(D-1)^2}.
```

When $`\mathcal H\ge N^\zeta`$, the local divisibility at $`\theta=\beta-\sigma+\epsilon`$ exceeds this by $`8\epsilon D^2+O(D)`$ in the exponent for fixed large $D$. Thus these curves cost $`N^{\beta-\sigma+o(1)}`$ points each. This use of compactness is at fixed degree. The later growing-degree surface bound needs a separate uniform real estimate.

### Why only one exceptional component can remain

The difficult case has all three coordinate heights $`\mathcal H\lt N^\zeta`$, and both prescribed points occur in every original projective chart. On $`X=\infty`$ the original ratio $U$ equals $`f_U`$ and remains finite and nonzero in a neighbourhood. The change $`V\mapsto V/U`$ therefore gives a regular isomorphism on the entire other projective line near this fibre. The corresponding changes at $`Y=\infty`$ and $`Z=\infty`$ are also isomorphisms. If $`R_X\gt N^\zeta`$, integrality kills $`c_{21},c_{22}`$, and $`c_{20}\ne0`$ forces $`Y=\infty`$ on that fibre. The other chart forces $`Z=\infty`$ there. Such a point would satisfy $`f_V=f_U f_W`$, which was excluded. Hence $`R_X,R_Y,R_Z\le N^\zeta`$.

Suppose two distinct exceptional curves exist. The resultant in the second projective variable is a nonzero form of degree eight in the first. Counting only distinct intersections would be insufficient. At any fibre move a common nonroot to infinity and make the quadratics monic over the local power series ring. The Sylvester cokernel is then the quotient by the two polynomials. Its length is the valuation of the determinant, and splitting by the generalized eigenspaces of the second coordinate gives the local intersection multiplicities, including at singular roots. These lengths are invariant under the fibre isomorphisms.

Write $`i_X`$ for the total multiplicity on $`X=\infty`$ and $`i_{XY}`$ for the part at $`X=Y=\infty`$. The two prescribed finite intersections in each chart give

```math
 i_X+i_Y-i_{XY}\le6,\qquad i_X+i_Z-i_{XZ}\le6 .
```

The points on the first fibre given by $`Y=\infty`$ and $`Z=\infty`$ are distinct by incompatibility. Thus $`i_{XY}+i_{XZ}\le i_X`$ and $`i_X+i_Y+i_Z\le12`$. Choose an axis with $`i_X\le4`$. Its affine resultant $`P_0`$ has degree at least four. In the norm $`\|P\|_R=\max_j |[X^j]P|R^j`$, the four selected powers of the second variable in the Sylvester determinant sum to four. The second aspect therefore cancels, giving $`\|P_0\|_{R_X}\ll N^{4\zeta}R_X^4`$.

The prescribed intersections give primitive factors $`u_1X+u_2`$ and $`v_1X+v_2`$. Their product divides $`P_0`$ over the integers, leaving an integral factor of degree at least two and norm at least $`R_X^2`$. The product of the first two norms is at least $`qR_X/2`$ by the determinant of the basis. The bounded-degree product norm inequality follows by scaling, normalization and compactness. Consequently $`qR_X^3\ll\|P_0\|_{R_X}`$, whence $`q\ll N^{5\zeta}`$. But $`Q_0-5\zeta=0.006`$. This leaves at most one distinct exception for the entire fixed triple and the fixed bases. The unrestricted $h=2$ estimate pays $`N^\beta`$ once, as required.

### The nested cut and the proper projections

For a fixed small $`\eta\gt 0`$ put $`L=N^{A_s+2\eta}`$, $`p\asymp_\eta N^\eta`$, $`J_0=\lceil(A_s+2\eta)/\eta\rceil`$. A bounded number of families of nested cells have $`O_\eta(p^{2j})`$ cells of degree $`O_\eta(1+Lp^{-j})`$ at level $j$. The last degree is bounded by a constant $`C_\eta`$. Apply the three-ratio estimate only to the level-zero components of degree at most $`C_\eta`$. These cost
$`N^{m_0+o(1)}(N^\beta+LN^{\beta-\sigma})`$ labels.

For any other projected point, follow its level-zero component to the first child whose polynomial loses it. On each parent-child edge intersect the child with the product of the parent factors absent from the child. The factors are coprime to the child, giving a total count of points at most

```math
 O_\eta\left(\sum_{j=1}^{J_0}(p^j+pL)(p^j+L)\right)
     =O_\eta(N^{2A_s+6\eta}).
```

This counts points even if several labels have the same projection, since each point is then charged at most $`N^{m_0+o(1)}`$ labels. Taking the $N$ limit before decreasing $`\eta`$ gives

```math
 m_*\le\max(2A_s,A_s+\beta-\sigma,\beta). \qquad\mathrm{(1)}
```

An equation on at most three positions gives one bounded-degree curve after dividing by a power of $`t_1`$ and clearing denominators. The union bound excludes it since $`m_*-\beta\ge0.428-(r-2)\lambda+c/2\ge0.212`$. For a relation on four positions, choose an irreducible factor retaining the label exponent. A second equation of bounded degree outside its multiples would eliminate one coordinate, giving a nonzero homogeneous resultant on three positions. For total degrees $f,h$ and partial degrees $u,v$ in that coordinate, the resultant degree is $vf+uh-uv$. If the second equation omits the coordinate it is itself a forbidden projection. This justifies the rank-one equation kernel in degree $f$ and the primitive integral representative of polynomial height from maximal minors. It also shows that every first partial can be kept nonzero after discarding a negligible set of labels. Exactly the same elimination applies to five positions once all five four-position projections have been excluded.

## 4. Determinants on the four-variable surface

Let $F$ be the primitive absolutely irreducible factor just obtained, $f$ its total degree, $`m_i`$ its partial degrees and $`M=\sum_i m_i`$. Write $`H_F=N^{\gamma+o(1)}`$ for its coefficient height. For a retained column $`t^0`$ put

```math
 j_p=\min_\alpha v_p([Z^\alpha]F(t^0+qZ)),\qquad
 \mathcal J=\prod_{p\mid q}p^{j_p}=N^{J+o(1)} .
```

The minimum is independent of the column since the local affine change induced by a unit rescaling and translation is invertible. The highest homogeneous part bounds $`\mathcal J\mid q^f`$. Componentwise reciprocation gives the complementary bound $`\mathcal J\mid q^{M-f}`$, using the inverse formal power series at each unit and the monomial clearing factor, also a unit series.

### Integral index and real size

For capacities $`\mathbf c`$ and total degree $s$, let $`R_j`$ count the bounded monomials of degree $j$. Write $`v=\min(s,\sum c_i-s)`$, $`R=R_s`$ and $`T=vR-\sum_{j\lt v}R_j`$. A tilde denotes the section with capacities $`c_i-m_i`$ and total degree $s-f$. Every multiple of $F$ in the first space is $F$ times a member of the shifted space because partial and total degrees add. At full quotient rank $`h=R-\widetilde R`$, take $h$ independent sample vectors cleared by $`\prod B_i^{c_i}`$. Denote by $`D_k`$ the gcd of their maximal minors.

I checked that the integral filtration of `quotient:binomial` remains valid at small primes. On fixing $`n=e_1+e_2`$, the possible $`e_1`$ form a consecutive run. The first binomial polynomials on this run give a unimodular basis by forward differences, even if the run starts above zero. For local degree $j$ the supporting runs identify with the box section obtained by merging the first two capacities to $`c_1+c_2-2j`$ and lowering the total by $j$. The associated products of binomial representatives form a triangular integral basis, with $`R_j-R_{j-1}`$ new vectors at degree $`j\le v`$ after reflection if needed. Raising degrees by the sum identity is used over the rationals only. The integral basis is saturated, so no prime dividing a raising coefficient loses rank. The lattice enlarged by integrality after $`X\mapsto t^0+qZ`$ has index $`p^{v_p(q)T}`$ at $`p\mid q`$.

The kernel intersection in that enlarged lattice is $`p^{-j_p}F`$ times the enlarged shifted lattice. This follows from additivity of the coefficient minimum under multiplication, valid by reduction in a polynomial domain. In the original lattice it is $F$ times the ordinary shifted lattice by primitivity. Subtracting the kernel contribution from the full index therefore gives

```math
 \prod_{p\mid q}p^{v_p(D_k)}
       \ \ge\ q^{T-\widetilde T}\mathcal J^{-\widetilde R}. \qquad\mathrm{(2)}
```

For the real bound, the maximal minors of the multiplication matrix by $F$ have gcd one, since multiplication remains injective at every prime. The evaluation minors equal their complementary minors up to sign and the common factor $`D_k`$. For increasing capacities a fixed-dimensional compactness bound would lack the needed uniformity. In lexicographic order every Gram–Schmidt residual of the multiplication rows represents $`F P`$ where the leading coefficient of $P$ is one. The torus geometric mean of $`|P|`$ is at least one by successive univariate factorization. The same calculation bounds $`H_F`$ by $`2^M`$ times the geometric mean for $F$. The residual norm thus exceeds or equals $`H_F/2^M`$. Cauchy–Binet with at most $`2^R`$ minors gives a maximal minor of absolute size at least $`2^{-R/2}(H_F/2^M)^{\widetilde R}`$. For $`c_i=k`$, $s=2k$ this proves

```math
 D_k\le h!\,2^{R/2}
  (\max |A_i|\max |B_i|)^{2kh}(2^M/H_F)^{\widetilde R}. \qquad\mathrm{(3)}
```

### The other primes and the exponent of the cut

The projected equation is $`S(U,V,Z)=U^{m_2}V^{m_3}F(1,U^{-1},V^{-1},Z)`$ with $`Z=t_4/t_1`$. The torus transformation preserves absolute irreducibility and $S$ has no coordinate factor. Its degree in $Z$ is positive. The locus $`S_Z=0`$ projects to a bounded-degree plane equation by the resultant, allowing its removal.

For fixed degree the products of two forms of given positive degrees form a closed subset in projective coefficient space. The domain of multiplication is a product of projective spaces and the target is separated, so the closed-image statement follows for instance from the Stacks Project, [Lemma 29.44.5](https://stacks.math.columbia.edu/tag/01W7) and [Lemma 29.42.7](https://stacks.math.columbia.edu/tag/01W6). Equations of this locus over the rationals, cleared of denominators, vanish identically on formal products over the integers. A separating equation evaluated at the homogenized $S$, together with a leading coefficient, therefore excludes bad reduction outside divisors of one nonzero integer of polynomial size. For linear $S$ only a leading coefficient is needed.

For the resulting affine surface in three-space the required estimate is $`p^2+O_f(p^{3/2})`$ with leading coefficient one. I checked the geometrically irreducible affine hypothesis and the uniform dependence on the degree in Kaloyan Slavov, [*Nearly sharp Lang–Weil bounds for a hypersurface*, Theorem 1.3, p. 655, PDF p. 2](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/914A64CB5086FB6421B3742085CA097D/S0008439522000625a.pdf/nearly_sharp_langweil_bounds_for_a_hypersurface.pdf#page=2), Canadian Mathematical Bulletin 66 (2023). A bound with an unspecified leading multiplier on $`p^2`$ would change the exponent. The use of many primes is motivated by [Per Salberger, *Counting rational points on projective varieties*](https://doi.org/10.1112/plms.12508). The determinant and index inequalities here are established separately.

Each retained point excludes a product of primes of polynomial size from its numerators, denominators and nonzero derivative. A bounded list of primes $`p_0\asymp_\eta N^\eta`$ away from $q$ and the bad reductions suffices to assign every label to a good prime for that point. At level $j$ the residues of $`U,V,Z`$ modulo $`p_0^j`$ give $`O_f(p_0^{2j})`$ cells since the derivative lifts $Z$ uniquely at prescribed next digits of $`U,V`$. On a common smooth class modulo $`p^e`$, expanding $Z$ in two local differences forces the determinants on $u$ points to have valuation at least $`e\,\tau(u)`$, where $`\tau(u)`$ is the least total degree of $u$ distinct monomials in two variables. There are $i+1$ at degree $i$, giving $`\tau(u)=(2\sqrt2/3)u^{3/2}+O(u)`$.

The separate class prime contributes $`j\,\tau(h)\log p_0`$. In the range $`(\log N)^2\lt p\le k`$ omit $`p_0`$, primes dividing $q$ and bad reductions. With $`b_p`$ ineligible points among the $h$ samples, the remaining residues grouped into at most $`p^2+O_f(p^{3/2})`$ classes contribute by convexity at least

```math
 \frac{2\sqrt2}{3}\frac{(h-b_p)^{3/2}}{p(1+O_f(p^{-1/2}))}-O(h)
```

to the valuation of **each** maximal minor. The exceptional point cost after logarithmic weighting is $`O(h^{3/2}/\log N)`$ from $`\sum b_p\log p\ll h\log N`$. The weighted prime sum is $`\sum_{p\le k}(\log p)/p=\log k+O(1)`$, as follows from the factorial expansion and the elementary binomial bound for the sum of $`\log p`$. Small excluded primes cost $`O(\log\log N)`$, while large excluded divisors of the common polynomial-sized integer cost $`O(1/\log N)`$. Thus the total logarithmic contribution off $q$ is at least

```math
 \frac{2\sqrt2}{3}h^{3/2}\big(\log(kp_0^j)-O_f(\log\log N)\big)
             -O_f(hk+jh\log p_0). \qquad\mathrm{(4)}
```

This concerns the same $`D_k`$ as (2) and (3). In particular $`p_0`$ is never paid twice.

The central four-width section has
$`\widetilde R=\frac23 k^3+O_f(k^2)`$,
$`h=\frac M2 k^2+O_f(k)`$,
$`T-\widetilde T=\frac{5M}6 k^3+O_f(k^2)`$.
To check the noncentral shift, inclusion-exclusion for the count subtracts terms with top displacement $`m_S-f`$ for a subset $S$. The term proportional to $f-M/2$ cancels by reflection symmetry of the sum density at the centre. The polynomial on truncated powers is differentiable there, including at knots. The index uses its own smaller complementary level $v$ on each section. Reflection gives
$`T=(\sum c_i+1)R/2-\prod(c_i+1)/2+O_f(k^2)`$ for either near-central section. In the difference, the change of the total width itself contributes $`M\cdot(2/3)/2`$ to the cubic coefficient.

Combining (2)–(4) and dividing by $`k^3\log N`$ gives the full-rank condition

```math
 \log_N(kp_0^j)\le A_s+o(1)+O_{f,j}(1/k),\qquad
 A_s=\frac{(3d-5Q'/2+2(J-\gamma)/M)_+}{\sqrt M}. \qquad\mathrm{(5)}
```

For levels before the last, $`k=\lceil N^{A_s+2\eta}p_0^{-j}\rceil`$ grows by a fixed power. On the last level take a sufficiently large fixed integer to suppress the $O(1/k)$ term. Full rank is then impossible in every cell. An equation outside the multiples of $F$ follows by rank deficiency. Its transformed polynomial and $S$ are coprime after localization since $F$ has no coordinate factor. Eliminating $Z$ gives a nonzero plane equation of degree $`O_f(k)`$, even if a leading term drops at some projected points. These are exactly the cells used in (1).

## 5. Low-degree exceptions and the numerical comparison

The actual rational root gives more than a congruence. At a retained zero with $`\partial_i F(t)\ne0`$, clear the other coordinates and homogenize the $i$th variable to degree $`m_i`$. The primitive factor $`B_iX-A_iY`$ divides the resulting binary form over the integers. Differentiate in $X$ and divide by $`B_i`$ at $`(A_i,B_i)`$ to obtain the nonzero integer

```math
 E_i=B_i^{m_i-2}\prod_{j\ne i}B_j^{m_j}\,\partial_i F(t).
```

The linear coefficient of the local expansion implies $`\mathcal J/\gcd(\mathcal J,q)\mid E_i`$. Even at $`m_i=1`$ the division is exact, and the two-sided denominator scale is essential for bounding the term with a negative power. Consequently

```math
 J\le \min(f,M-f)Q',\qquad
 J-\gamma\le Q'+(f-1)a+(M-f-1)b\le Q'+M-2. \qquad\mathrm{(6)}
```

All four coordinates occur, and none divides $F$. Hence $`M\ge4`$ and $`1\le f\le M-1`$.

| Degrees | Check on the numerator in (5), before the positive part |
| --- | --- |
| $`M\ge6`$ | By (6) the numerator is at most $`3d-5Q'/2+2+2(Q'-2)/M`$. It decreases in $Q'$ and $M$ since $`Q'\gt 2`$. At $`Q_0,6`$ the bound is $`3d-13Q_0/6+4/3`$. |
| $M=5$ | The degrees are $(2,1,1,1)$ up to permutation. There is a monomial omitting the first variable, so $f=2$ or $3$. The unique square, after reciprocation if $f=3$, yields $`J-\gamma\le2Q'-b`$. This gives $`3d-17Q_0/10-2b_-/5`$ with $`b_-=1-\lambda-\ell-c`$. |
| $`M=4,\ f=1,3`$ | The reciprocal content bound gives $`J\le Q'`$, yielding $`3d-2Q_0`$. |
| $`M=4,\ f=2`$ | The matrix of the gradient is symmetric with zero diagonal. This requires the separate deletion below. |

For clarity, in the second line at $f=2$ the coefficient $`C_*`$ of $`t_1^2`$ is nonzero and $`B_1\mid C_*B_2B_3B_4`$ after clearing denominators. The subpower pairwise gcds force $`|C_*|\ge N^{b-o(1)}`$. At $f=3$ the omitted-variable monomial is $`t_2t_3t_4`$. It becomes the unique $`t_1^2`$ term of the reciprocal polynomial. The reciprocal denominators have exponent $`a\ge b`$ and satisfy the same gcd controls. This excludes both possibilities without a distinct determinant at unequal capacities.

Since $`L_r\gt \beta`$, (1) forces $`A_s\ge\min(L_r/2,L_r-\beta+\sigma)`$. At $r=4$ these thresholds are

```math
 0.5-2\lambda-(\ell+c)/4,\qquad 0.49925-2\lambda-\ell/40+c/2 .
```

At $r=5$ subtract $`\lambda/2`$ and $`\lambda`$ respectively. For the three nonexceptional bounds divide the positive part by $`\sqrt i`$, with $`i=\min(M,6)`$. Each is strictly below
$`H_*=0.468-2\lambda-(\ell+c)/4\ge0.324`$. The intercepts before division are $0.288$, $0.7448$, $859/750$ in order $i=4,5,6$. The closest squared comparison is $`6(0.468)^2-(859/750)^2=53/22500\gt 0`$. The losses per unit of $`\lambda,\ell,c`$ before division are at least $28/5,5/6,13/5$, respectively. Each divided loss exceeds the corresponding loss in $`H_*`$. Both required thresholds exceed $`H_*`$ by at least $`1/32-(r-4)\lambda`$. This is positive in the second application once $`\lambda\le0.003`$.

### Zero-diagonal quadratics, including rank three

Write $`F(t)=\sum_{i\lt j} C_{ij}t_it_j`$, where $C$ is symmetric with zero diagonal. Absolute irreducibility forces rank at least three. At an actual zero the expansion is $`q(Ct)\cdot Z+q^2 F(Z)`$. Primitivity gives $`J=Q'+g_*`$ with $`g_*`$ the exponent of $`G_*=\gcd(q,Ct)`$ after clearing unit denominators. This formula holds at two as well. The common divisor is unchanged under changing the selected column by a projective unit modulo $q$. Put $`j_*=g_*-\gamma`$. Then $`A_s=(3d/2-Q'+j_*/4)_+`$, and (1) forces $`j_*`$ to be at least $4E$ plus the smaller of the following two expressions.

| Selected rows | From $`L_r/2`$ | From $`L_r-\beta+\sigma`$ |
| --- | --- | --- |
| Four | $`1.424+4\lambda+\ell+5c`$ | $`1.421+4\lambda+1.9\ell+8c`$ |
| Five | $`1.424+2\lambda+\ell+5c`$ | $`1.421+1.9\ell+8c`$ |

To check the preselection deletion put $`u_4=\lambda`$, $`u_5=0`$ and $`\tau_r=1.421+4u_r+\ell+5c+4E`$. In one active column count quadruples admitting a primitive such $C$ and divisor $`G\mid q`$ with $F(t)=0$, $`Ct=0\bmod G`$, $`G/H_C\ge N^{\tau_r-0.0001}`$. Here $`H_C`$ is the largest coefficient magnitude. The choices of $`C,G`$ can depend on the individual quadruple.

1. With $`D_{ij}=C_{ij}t_it_j`$, subtract the sum above the diagonal from two row sums. Opposite edges agree modulo $G$, and the three residues $u,v,h$ satisfy $`u+v+h=0\bmod G`$. There is no division by two. If $`C_{12}=0`$, then $`C_{34}=0`$ since $`G\gt H_C`$. In primitive ratios $`t_1/t_2=x_1/x_2`$, $`t_3/t_4=x_3/x_4`$, each $`|x_i|=N^{d+o(1)}`$. The image of $`(x_1,x_2)`$ under the off-diagonal block transpose is $`k(x_4,-x_3)`$ for an integer $k$. Congruence forces $`G\mid k`$ and size gives $`|k|\le H_C N^{o(1)}\lt G`$, so $k=0$. The block is singular and the whole rank at most two. Thus all six entries are nonzero.
2. Order $`d_i=\gcd(G,u),\gcd(G,v),\gcd(G,h)`$ decreasingly after relabelling. They are pairwise coprime since a common prime would divide all coefficients. Write $`X,Y,Z`$ for their exponents. Let $`P_1,P_2,P_3`$ be the opposite products of the original coefficients and $`P=P_3-P_1-P_2`$. Multiplication by the common unit $`\prod t_i`$ shows $`d_1d_2\mid P`$. Moreover $`\det C=P^2-4P_1P_2`$ is divisible by $`G^2`$. Replace the first basis vector by $t$ in both matrix arguments. The corner is exactly zero and every other first-row or first-column entry has the required divisibility.
3. For a dyadic upper height $H$ with exponent $`\gamma_0`$ and $`g=\log_N G`$, count $P$ and $`\det C/G^2`$. Their numbers of choices are $`O(H^2/(d_1d_2))`$ and $`O(1+H^4/G^2)`$. The latter includes zero. Even when singular, $`P^2-\det C=4P_1P_2\ne0`$. Factoring this and then the three opposite products gives a matrix cost of $`\max(2\gamma_0,6\gamma_0-2g)-X-Y`$ in the exponent.
4. For one solution $`t^0`$, write $`s_i=t_i/t_i^0`$ modulo $G$ for another. The four linear equations after scaling have opposite entries $u,v,h$. Adding rows in pairs gives congruences for the three signed sums of the $`s_i`$. Taking a further sum or difference gives equality along matching $i$ modulo $`G/\gcd(G,2\prod_{k\ne i}d_k)`$. Fix the first actual row. The second uses the first matching, the third uses both earlier rows, and the last uses all three. The simultaneous moduli are

```math
 \frac{G}{\gcd(G,2d_2d_3)},\qquad
 \frac{G}{\gcd(G,2d_1)},\qquad
 \frac{G}{\gcd(G,2)} .
```

The possible factor two is retained in each. Spacing of rational numbers of the given sizes in one class gives an additional exponent

```math
 R_*=(d-g+Y+Z)_++(d-g+X)_++(d-g)_+ .
```

Each value still costs up to $`N^{w-b+o(1)}`$ row labels in this column.

Divide the resulting count by $`m_z^4`$. The exponent is at most
$`\max(2\gamma_0,6\gamma_0-2g)-X-Y+R_*-3b+o(1)`$. For $`g\ge2.4`$, $`R_*\le X+Y`$ since $`Z\le g/3\le2(g-d)`$. Substitution of the threshold and $`g\le Q'+o(1)`$ bounds the two alternatives by

```math
\begin{aligned}
 &-0.130+3\lambda-8u_r-\ell-7c-6E+0.0002,\\
 &-0.102+3\lambda-24u_r-7\ell-27c-20E+0.0006
\end{aligned}
```

up to $o(1)$. The worst value in the second application with $`\lambda\le0.003`$ is $-0.0924$. For $`g\lt 2.4`$ one has $`g-\gamma_0\ge1.42`$, so the first matrix alternative dominates. Before subtracting $3b$, the bound is at most $2.14$ for $`2\le g\lt 2.4`$ by using $`Z\le\gamma_0`$ when both positive parts contribute. For $`g\lt 2`$ it is at most $`6-3(g-\gamma_0)\le1.74`$ by replacing $d$ with $2$. Both are below $`3b\ge2.568`$.

The divisor choices, height groups and boundedly many placements cost only $`N^{o(1)}`$. Discarding these tuples before selection costs at most $`m_z^rN^{-0.09}`$ for sufficiently large $N$. On a surviving tuple $`j_*\le\tau_r-0.0001`$ by taking $`G=G_*`$. This contradicts both branches in the table, including equality. It completes the four-coordinate exclusion for $r=4$ without the small bound on $`\lambda`$, and for $r=5$ with that bound.

## 6. How the two extractions fit together

Let $B$ now denote the sum of $`\binom{l}2`$ over blocks of a central section in which $`e_3,\ldots,e_r`$ are fixed and $l$ is the block size. Within each block the first exponent runs consecutively. A common ratio residue modulo the auxiliary product $D$ gives $`D^B`$ by Vandermonde determinants within the blocks. This is combined with $`q^T`$ on disjoint primes. Each label individually excludes primes dividing $`q\prod_i|A_iB_i|`$. Since $D$ has exponent $`\delta`$, a positive surplus $`Q'T+\delta B-sdR`$ forces rank deficiency on every eligible residue class.

### Removing the auxiliary modulus

I checked the multiplicity and quantifier order in the removal lemma `force:erase`. For $M'$ remaining labels, write $`B_0`$ for the maximum count of an equal rational ratio. At one level suppose each child has a cover by at most $L$ hyperplanes whose union misses at most $`E_0`$ of its labels. Take primes at scale $`P=N^{\delta/J_1}`$, with $`J_1`$ the fixed number of levels. When $`M'\ge32P E_0+B_0P^{4R+2}`$, a uniform label and a fresh prime see an omitted or forbidden choice with probability below $1/8$. Among $4R$ samples with replacement the intersection dimension drops at most $R$ times. Averaging gives a fixed prefix with probability at least $5/8$ of a proper next hyperplane containing the previous intersection. The samples only inspect the children. Primes on an actual path are distinct.

A prefix partitions labels into at most $`(1+2PL)^{4R}`$ blocks. Those smaller than $`B_0P`$ have negligible total mass at this threshold. In any larger successful block $A$, let $`T_0`$ count available primes. The sum of squared counts indexed by prime, residue and assigned hyperplane is at most $`B_0|A|T_0+O(|A|^2)`$ by the nonzero cross difference for unequal rationals. The diagonal term includes *all* labels of equal rational value. Since $`T_0\le2P`$ the second moment is $`O(|A|^2)`$, so $`\gg T_0^2`$ distinct triples occur at positive success density. Their hyperplanes contain the entire block intersection. Counting incidences with the original label weights thus covers $`\gg M'/(L\log N)`$ labels by one proper hyperplane. Iterating leaves at most $`O_{J_1}(B_0 P^{J_1+4R+1})`$ labels uncovered at the root. The condition $`(4R+1)\delta/J_1\lt \mu-\delta`$ and $`\mu\lt m_*`$ makes this negligible, while the cover size has only a fixed power of $`\log N`$. This is how a single bounded-degree equation survives on $`N^{m-o(1)}`$ original labels.

### Numerical checks and the final rank argument

The following counts refer to the fixed central sections.

| Capacities | $s$ | $R$ | $T$ | $B$ | $`\delta`$ | $`J_1`$ |
| --- | --- | --- | --- | --- | --- | --- |
| $(1000,1000,600,600)$ | 1600 | 289201801 | 281905600900 | 119256670400 | $`L_4-0.0005`$ | $20000R$ |
| $(16,16,8,8,8)$ | 28 | 9753 | 172620 | 62874 | $`L_5-0.01`$ | $1000R$ |

Choose $`\mu`$ halfway between $`\delta`$ and $`L_r`$. The layer condition holds in both cases. In the first row the surplus expands to

```math
 -5631624824/5+448419081600\lambda
 +121188945500\ell+403094546400c+281905600900E .
```

At $`\lambda=0.003`$ with all other parameters zero this is $`218932280\gt 0`$. A forced equation would contradict the first four-position exclusion. Hence $`\lambda\lt 0.003`$ on the saturated weight class. This is the sole inference needed from those four chosen rows. A fresh choice of five rows is made from the weight class, repeating every triple and quadruple deletion at the new thresholds. Its surplus is

```math
 453999/50+231798\lambda+69027\ell+241647c+172620E\gt 0 .
```

Now the rank argument forces a degree-28 equation. The preceding four-coordinate proof excludes every proper projection at the **new** label count. Consequently a primitive irreducible factor $F$ retains that count, involves all five positions, and admits only multiples on any further subset retaining the exponent.

For a fixed larger section, the quotient version of the auxiliary index requires one more forbidden integer. The coefficients in the other variables of $`F(ZX_2,X_2,\ldots)`$ have no common complex root. Otherwise $F$ would have a factor $`X_1-\alpha X_2`$. A bounded-degree Bézout identity cleared by a nonzero minor gives an integer of polynomial size to include among the exclusions at each label. Thus the substituted $F$ has coefficient minimum zero at eligible auxiliary primes. Subtracting the index of the kernel leaves $`B-\widetilde B`$. If the following inequality failed strictly, choose $`\delta\lt L_5`$ sufficiently close and apply the same removal proof in dimension $h$, using a single basis of monomial representatives of the quotient for every residue class. This would give a bounded-degree equation outside the multiples of $F$. Hence, writing $`s=ks_0`$,

```math
 Q'(T-\widetilde T)-J\widetilde R+L_5(B-\widetilde B)
      \ \le\ ks_0dh-\gamma\widetilde R .
```

The $N$ limit precedes the section-size limit. Average the inequalities for the same factor in the five cyclic coordinate orders, with widths $k(1,1,1/2,1/2,1/2)$. Each partial degree has average $M/5$. No common choice of auxiliary classes across these five orders is required. The leading coefficients of $`\widetilde R`$, $h$, $`T-\widetilde T`$, $`B-\widetilde B`$ at powers $`k^4,k^3,k^4,k^4`$ are respectively

```math
 \frac{51}{512},\qquad
 \frac M5\frac{43}{64},\qquad
 \frac M5\frac{947}{1024},\qquad
 \frac M5\frac{159}{512}.
```

For the last difference pair the two block-separation sums at the same separation. Only boundedly many terms near the end are unpaired and each has $`O(k^2)`$ choices. The integrated derivative includes the endpoint contribution from the first two widths. Reflection removes the shift in total degree as before. With $`s_0=7/4`$, the lower bound becomes

```math
 J-\gamma\ge\frac M{510}(947Q'+318L_5-1204d)
   =\frac M{510}(614.632+818\lambda+98\ell+1045c+947E).
```

The constant exceeds $6M/5$ by $329M/63750$. At $M=5$ the excess is $329/12750$. Yet (6) gives $`J-\gamma\le Q'+M-2\le M+1\le6M/5`$. This contradiction closes the weighted-triple argument.

## 7. Counterchecks on the assumptions

Two proposed simplifications fail by exact arithmetic. These examples concern local statements and do not model a near cover.

**Omitting denominator separation at $M=5$.** For a prime $`p\gt 13`$ take $`t_i=(30p+c_i)/p`$ with $`(c_1,c_2,c_3,c_4)=(1,3,7,13)`$. The numerators are pairwise coprime since common primes would divide their differences, whose prime factors lie in $`\{2,3,5\}`$, and direct reduction at these primes rules them out. Each numerator is a unit at $p$. All denominators equal $p$. The primitive equation

```math
 4(T_1-T_2)(T_1-T_3)-(T_1-T_4)(T_2-T_3)=0
```

holds identically on these samples. In the three independent differences $`A=T_1-T_2`$, $`B=T_1-T_3`$, $`C=T_1-T_4`$, the quadratic is $`4AB+AC-BC`$. Its gradient matrix in these variables has determinant $-8$, so the form is absolutely irreducible. Its partial degrees are $(2,1,1,1)$ and its height is five. Thus one cannot infer a height of denominator size from the root and numerator gcds alone. The deletion of large common denominator factors in the actual selection prevents this example.

**Replacing an actual root by a congruence in (6).** For $`F=T_1T_2-T_3T_4`$ and $t=(1/(1+q),1,1,1)$ one has $`F(t)=-q/(1+q)\equiv0\bmod q`$, with all entries units. However the would-be integer $`E_1=1/(1+q)`$ fails integrality. The actual-root condition is used before the archimedean comparison.

### Exact finite checks

The accompanying script `check_four.py` uses Python 3.10 or later and only the standard library. From its directory run

```console
python -B -X utf8 check_four.py
```

The computation passed with the following coverage.

- Rolling convolution and block counts reproduce both fixed sections. Rational comparisons cover the four vertices of the first parameter region and six of the second, including the endpoints for $Q'$. The large-modulus deletion margins before the vanishing errors are $507/5000$ and $231/2500$.
- Seventeen combinations of partial degrees and total degree test the shifted profiles by finite differences for $`k=40,44,\ldots,68`$. The four-coordinate vectors are $(1,1,1,1)$, $(2,1,1,1)$, $(2,2,1,1)$ and $(4,2,3,1)$. The five-coordinate vectors are $(1,1,1,1,1)$ and $(3,1,2,1,2)$. These checks include noncentral shifts and cyclic averaging.
- Nine equations are tested at $(k,j)=(2,1),(3,2)$, giving 18 full-rank evaluation systems and 415 sample rows. The equations include both ranks of irreducible zero-diagonal quadratics and the reciprocal of a quadratic with a unique square. The original modulus is 20 or 35. At the rank-three quadratic the original content is $`q^2`$, and elsewhere it is $q$. Each sample belongs to one common smooth class modulo $`11^j`$ within its system. Modulo 13 the samples occupy several smooth classes. Two distinct choices of complementary minors give the same integer quotient in each system. The code checks the product of the original modulus contribution and the two smooth-prime contributions against that integer, together with the real size bound and the integral derivatives. The total required valuations over these separate systems were 2730 at 11 and 380 at 13.
- The two negative controls above each have five direct numerical instances.

The synthetic evaluation systems test exact algebra and divisibility. They do not enforce every gcd restriction of the selected columns or test the asymptotic supply of labels. The large parameters in the proof are fixed before $N$ grows. No explicit minimum table size is certified.

### Texts checked

The identifiers below are for the source sections examined, before concatenation and publication formatting. The labels remain useful when equation numbers change.

| Main-paper section | Principal source labels | SHA-256 prefix |
| --- | --- | --- |
| From a near cover to weighted triples, statement only | `entry:triples` | `4e30fc3021b53c8f` |
| From weighted triples to a rectangular array | `graph:input`, `graph:exp`, `graph:grid` | `99f7b85007975608` |
| Removing exceptional quadruples in a single column | `quad:prune`, `quad:exclude` | `a6828eb1737d2ffb` |
| Three ratios and the components of a plane cut | `projections:three`, `projections:proper`, `projections:cut` | `29fe8239c0152c5b` |
| Determinants on a rational hypersurface | `quotient:binomial`, `quotient:gradient`, `quotient:determinant`, `quotient:five` | `4552edd019928453` |
| Counting columns on a four-variable hypersurface | `surface:bound`, `surface:extra`, `surface:cost` | `083aed1539fa44a7` |
| Excluding relations in four or fewer coordinates | `budget:exclude` | `a1d97b1410978ab5` |
| Forcing equations on four and five rows | `force:erase`, `force:det`, `force:exclude` | `4924c391945680b2` |
