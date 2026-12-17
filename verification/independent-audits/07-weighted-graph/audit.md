# Audit of the passage from weighted triples to common columns

**Finding.** The weighted hypotheses below suffice to extract four fixed speed labels and many common columns, with the stated restrictions on triples and quadruples inside every column. The same argument gives five fixed labels once the four-row argument has forced $`\lambda\le 0.003`$. The two selections can use different labels. No joint hitting time for the selected edges follows from the extraction.

This audit checks the arithmetic, the counting of actual labels and the numerical conditions for the two selections. The reduction from near coverage to the weighted hypotheses, the geometric estimates for polynomial relations and the determinant arguments producing those relations require separate proofs.

## Input and counting convention

Let $`N\to\infty`$. On the representative used to measure time, take $`n\le N`$ distinct positive integer speeds at most $`N^C`$ for fixed $C$. They start together and may have a common divisor. For each ordered triple $e=(x,y,z)$ of distinct speeds, allow at most one primitive relation $h$ with all coefficients nonzero, with

```math
 h\cdot(x,y,z)=0,\qquad N^\kappa\le H=\max_i|h_i|\le N^{1+o(1)}
```

for fixed $`\kappa\gt 0`$. Require some pair on each edge to have $`L(u,v)=\max(u,v)/\gcd(u,v)\ge N^{2.856-o(1)}`$. Nonnegative measurable weights $`\omega_e(t)`$ are supported on actual simultaneous hits $`|it-m_i|\le1/N`$ with nearest integers $`m_i`$, pairwise distinct centres $`m_i/i`$ modulo one and $`h\cdot m=0`$. For every fixed pair of slots and speeds, the sum of completion weights at each time is at most $`K_N=N^{o(1)}`$, uniformly. Suppose

```math
 W_e=N^2\int_{\mathbb R/\mathbb Z}\omega_e(t)\,dt,\qquad
 \sum_e W_e\ge N^{2-o(1)}.
```

Call this last lower bound saturation. The closed hit convention measures strict avoidance by the complementary event $`\|it\|\gt 1/N`$ for all speeds. In the exact lonely runner conjecture $N=n+1$ and equality qualifies. All limiting exponents below are uniform on a selected subfamily along a subsequence. The divisor counts used below are $`N^{o(1)}`$ for nonzero integers of fixed polynomial size. This follows by bounding $k+1$ by $`p^{\epsilon k}`$ for all sufficiently large primes $p$, with a fixed multiplicative constant for each smaller prime, then letting $`\epsilon`$ decrease.

## What the time weights control

Set $`g_0=\gcd(x,y,z)`$ and, for a permutation $i,j,k$ of the slots, put

```math
 d_i=\gcd(j,k)/g_0,\qquad X_i=i/(g_0d_jd_k),\qquad r_i=h_i/d_i.
```

The $`d_i`$ are pairwise coprime, and $`d_i`$ is coprime to $`i/g_0`$. Thus $`d_i\mid h_i`$, the $`X_i`$ are pairwise coprime integers and $`\sum r_iX_i=0`$. The triple $r$ is primitive. Consequently

```math
 \gcd(r_j,r_k)=\gcd(r_j,X_i)=\gcd(r_k,X_i).
```

Indeed the left gcd divides $`X_i`$ by primitivity. A common divisor of $`r_j,X_i`$ divides $`r_kX_k`$ and is coprime to $`X_k`$.

For a direct check on the weight of one edge, let $`\mathbf v=(x,y,z)/g_0`$ and $`M=\max v_i`$. Fold time by $`g_0`$ and subtract $`\lfloor g_0t\rfloor\mathbf v`$ from $m$. The cross product with $`\mathbf v`$ is unchanged. It is $`\tau h`$ with $`\tau`$ a nonzero integer by the two exact equations, primitivity and distinctness of the centres. Errors of size $`1/N`$ imply $`|\tau|H\le 2M/N`$. A fixed $`\tau`$ determines the integer vector modulo $`\mathbb Z\mathbf v`$, since $`\mathbf v`$ is primitive. The largest coordinate then restricts folded time to an arc of length at most $2/(NM)$. The resulting bound is $`W_e\le 8K_N/H`$.

For fixed $i,j$, the corresponding component gives

```math
 J_{ij}=(i m_j-jm_i)/\gcd(i,j)=\pm\tau r_k\ne0.
```

There are at most $4L(i,j)/(ND)$ possible nonzero multiples of $D$ in $`|J_{ij}|\le2L(i,j)/N`$. Each has time measure at most $2/(NL(i,j))$ by the same integer-class argument for the primitive pair. Summing the weights pointwise before integrating gives

```math
 \sum_{k:\,D\mid r_k} W_{ijk}\le 8K_N/D. \qquad\mathrm{(1)}
```

This holds for any positive integer $D$ chosen for the fixed pair. Using the zero difference here would invalidate the count.

## Freezing the edge data

Choose one of the six ordered placements of the high pair $`u\gt v`$, with remaining slot $`k_0`$. This preserves the original slot labels. The tail $`W_e\lt N^{-2}`$ costs at most $N$. Choose dyadic classes of $`W_e`$ and $H$ retaining saturation, and pass to exponents $`W_e=N^{-w+o(1)}`$, $`H=N^{\alpha+o(1)}`$. The single-edge bound, the $`N^3`$ possible triples and (1) give

```math
 \kappa\le\alpha\le w\le1,\qquad
 \#\{\text{edges}\}=N^{2+w+o(1)},\qquad
 \deg(i,j)\le N^{w+o(1)}.
```

Each of $`g_0,d_x,d_y,d_z`$ divides two specified speeds. For any one such label $t$, let $W(t)$ be its weight and $`n_1(t),n_2(t)`$ the numbers of eligible multiples in those two slots. Then $`W(t)\le N^{o(1)}n_1(t)n_2(t)`$ by (1), and $`\sum_t n_i(t)\le N^{1+o(1)}`$. Cauchy–Schwarz gives $`\sum_t\sqrt{W(t)}\le N^{1+o(1)}`$. Hence the largest $W(t)$ retains saturation. Repeating this fixes all four integers exactly within each table. Each $`X_i`$ now determines and is determined by its original speed in its slot.

For fixed $`\nu\gt 0`$ and a positive integer $`M\le N^{O(1)}`$, summing (1) over divisors of $M$ bounds the weight of $`\gcd(r_k,M)\ge N^\nu`$ at a fixed pair by $`N^{-\nu+o(1)}`$. Taking $M=i$ and deleting exceptions in all slot orders gives $`\gcd(r_j,r_k)\le N^{o(1)}`$. Here and below, for each fixed $1/l$ as the threshold exponent, pass far enough along the sequence for the relative loss to be at most $1/l$, then increase $l$ slowly. Fix dyadic size classes and write $`s_i,\rho_i,\delta_i`$ for the exponents of $`X_i,|r_i|,d_i`$. Put $`\theta_i=\alpha-\rho_i\ge\delta_i`$.

For each ordered pair of slots choose a positive integer $`D_{ij}`$ depending only on the two speeds in those slots and dividing $`r_i`$ on the retained edges. Write $`c_{ij}`$ for its exponent and $`\iota_{ij}=\rho_i-c_{ij}`$ for the exponent of the residual $`r_i/D_{ij}`$. Maximize the sum of the six $`c_{ij}`$ over subsequences and saturated subfamilies. The constant choices $`D_{ij}=1`$ start the construction. Compactness of the exponent vectors and a diagonal choice of increasingly large tables with uniform exponent errors and saturation deficits tending to zero realize the supremum.

For any fixed $`\nu\gt 0`$ this gives some $`\eta\gt 0`$ such that

```math
 \sum_{i,j}\max_{1\le M\le N^4}
 \sum_{k:\,\gcd(r_i/D_{ij},M)\ge N^\nu} W_{ijk}
 \le N^{2-\eta}. \qquad\mathrm{(2)}
```

The outer sum is over speed pairs in the specified slots and the maximum is over integers. Otherwise choose a maximizing $M$ per pair, then the divisor of $M$ of size at least $`N^\nu`$ capturing the largest weight in that pair. There are only $`N^{o(1)}`$ divisors. Retaining these edges would preserve saturation while increasing the exponent of $`D_{ij}`$ by at least $`\nu`$ after dyadic selection.

For fixed speeds $i,j$, the two signed residuals determine $`h_i,h_j`$. The integer $`h_k`$ divides the nonzero sum $`h_i i+h_j j`$ and determines $k$. Counting completions yields $`\iota_{ij}+\iota_{ji}\ge w`$.

## Anchor and two-edge count

At least two slots attain $`U=\max_i(s_i+\rho_i)`$ by $`\sum r_iX_i=0`$. At most one slot $x$ fails

```math
 \max(\iota_{yx},\iota_{zx})\ge\min(\iota_{xy},\iota_{xz}),
```

since failure at two slots would give opposite strict inequalities between the same two exponents. Choose an attaining slot that passes. Write $`r=\iota_{yx},s=\iota_{zx}`$ temporarily, $I=r+s$ and $`\ell=\theta_y+\theta_z`$. Then $`\max(r,s)\ge w/2`$ and

```math
 s_x=U-\rho_x\ge2.856-\ell+(\theta_v-\delta_v)+\theta_{k_0}
 \ge2.856-2\alpha+r+s. \qquad\mathrm{(3)}
```

The first inequality uses $`u/\gcd(u,v)=d_vX_u`$. The chosen $x$ need not be $u$.

**Why $`w\gt 1/2`$.** View triples as edges between vertices $(x,y)$ and $(x,z)$ in disjoint graphs indexed by $x$. At either end, (2) tests the residual of the speed already fixed, and (1) tests the residual of the arriving speed. Both tests allow any integer up to $`N^4`$ chosen after fixing the vertex. For fixed $`\nu`$, the sum of the worst bad counts is at most $`N^{2+w-\eta}`$ for some $`\eta\gt 0`$, after slightly decreasing $`\eta`$ to absorb the weight conversion. Discard vertices whose worst count exceeds $`N^{w-\eta/2}`$. Their degree bound gives a negligible loss. Repeatedly discard vertices of degree less than the original edge count divided by $`8N^2`$. At most $`2N^2`$ vertices can be discarded this way. Every surviving vertex has degree at least $`N^{w-o(1)}`$. Taking $`\nu`$ slowly to zero retains a vanishing bad fraction at every surviving vertex.

For any fixed length $k$, this leaves at least $`N^{2+kw-o(1)}`$ alternating walks for either starting side with all signed residuals pairwise coprime up to $`N^{o(1)}`$. Each step tests the absolute values already used. Within a step the original gcd bound suffices. Put $`V_i=D_{ix}X_i`$ for nonanchor slots. A step from $i$ to $j$ satisfies

```math
 pV_i+q_1V_j=-r_x X_x,\qquad p=r_i/D_{ix},\quad q_1=r_j/D_{jx}.
```

Multiplying the congruences gives $`P V_{\rm start}\equiv R V_{\rm end}\pmod{X_x}`$ with $`P=\prod(-p)`$ and $`R=\prod q_1`$. For fixed endpoints, distinct ratios $`P/R`$ have cross difference of absolute value at least $`N^{s_x-o(1)}`$, since $`\gcd(V_{\rm start},X_x)\le N^{o(1)}`$. The product of the two coordinate bounds is $`N^{kI+o(1)}`$. Thus there are at most $`N^{(kI-s_x)_++o(1)}`$ directions. The same rectangular count used below follows by ordering representatives of distinct directions by angle in a half-plane. Triangles between successive vectors and the origin have disjoint interiors and twice their areas are the absolute cross differences.

Cancellation in $`P/R`$ costs $`N^{o(1)}`$, so signed divisor choices recover the step factors up to that many possibilities. Given the current vertex, the congruence for $`r_x`$ modulo $`|q_1|/\gcd(q_1,X_x)`$ leaves at most $`N^{w-\iota_{jx}+o(1)}`$ choices. Then $`V_j`$ is known and its divisors recover the possible $`X_j`$. Counting the at most $`N^3`$ ordered endpoints including the anchor gives, for the sum $S$ of the arrival exponents,

```math
 S\le1+(kI-s_x)_+.
```

Take the first $k$ at which the larger of the two alternating sums exceeds 1 and use that sum for arrivals. This $k$ exists since $`I\gt 0`$. The departure sum $`kI-S`$ is at most $`1+\min(r,s)`$, by starting on the smaller side and using the previous length. Thus $`s_x\le2+\min(r,s)`$. By (3) and $`\max(r,s)\ge\alpha/2`$, we get $`\alpha\ge0.856/1.5\gt 1/2`$.

**Recovering the middle speed.** Temporarily choose $`r\ge s`$ and take two edges with the same $(x,y)$ and distinct $z,z'$, with residuals $`(p,q_1),(p',q_1')`$. The preceding degree and gcd tests give at least $`N^{2+2w-o(1)}`$ ordered choices. The signed identity is

```math
 T=pq_1'V_{z'}-p'q_1V_z=(p'r_x-pr'_x)X_x.
```

If $T=0$, then $`|p|\le\gcd(p,p')\gcd(p,r_x)\le N^{o(1)}`$, contrary to $`r\ge w/2`$. Fixed $x,z,z'$ give at most $`N^{(2I-s_x)_++o(1)}`$ directions $`pq_1'/(p'q_1)`$ by the same determinant count. Each direction determines the four signed factors up to $`N^{o(1)}`$ choices.

The factor $`D_{xz}`$ is known and $`D_{xy}`$ divides the nonzero $`T/X_x`$. Enumerate the latter by divisors. Choose $D$ from the two giving the smaller exponent of $`r_x/D`$, at most $r$ by the anchor condition. In

```math
 DX_x(r_x/D)\equiv-q_1V_z\pmod{|p|},
```

the gcd of $`DX_x`$ and $p$ is subpolynomial on every admissible choice. Thus $`r_x/D`$ has $`N^{o(1)}`$ possibilities. Recover $`V_y`$ and then $`X_y`$ by divisors. Each original ordered triple carries at most one relation. Consequently

```math
 2+2w\le3+(2I-s_x)_+,\qquad s_x\le1+2I-2w,
```

where the second step now uses $`w\gt 1/2`$.

## The active columns and the two multiplicities

Reorder the nonanchor slots so $`a=\iota_{zx}\ge b=\iota_{yx}`$. Put $`\lambda=1-\alpha`$, $`c=c_{yx}+c_{zx}`$, $`d=a+b=2-2\lambda-\ell-c`$ and $`Q_0=2.856-\ell`$. The bounds just proved give

```math
 \begin{gathered}
 0\le\lambda,\ell,c,\qquad 2\lambda+\ell+2c+2(w-\alpha)\le0.144,\\
 1-\lambda\le w\le1,\qquad
 1-\lambda\ge a\ge b\ge1-\lambda-\ell-c\ge0.856+\lambda,\\
 Q'=s_x=Q_0+E\le3,\qquad E\ge0 .
 \end{gathered}
```

These comparisons use $I=d$, and the $`w-\alpha`$ term has positive sign on the left.

Set $`d_0=\gcd(r_y,r_z)`$, $`q=X_x/d_0`$ and $`D'_{ix}=D_{ix}/\gcd(D_{ix},d_0)`$. The correct reduced entries are

```math
 A=-r_z/(d_0D'_{zx}),\quad B=r_y/(d_0D'_{yx}),\qquad
 t=A/B\equiv \frac{X_yD'_{yx}}{X_zD'_{zx}}\pmod q. \qquad\mathrm{(4)}
```

Indeed $`D'_{ix}\mid r_i/d_0`$ and $`\gcd(r_i/d_0,q)=1`$ for $i=y,z$. The two entries are coprime units, of exponents $a,b$. The right side separates into a row factor and a column factor after fixing $`x,d_0`$. The integers $`A,B`$ themselves may depend on the entire edge. The adjustment matters even for $X=(8,1,3)$, $r=(-1,2,2)$ and $`D_{yx}=D_{zx}=2`$. Here $`d_0=2`$, $q=4$ and the unadjusted factors are nonunits.

Return to the saturated family. Each $(x,z)$ has only $`N^{o(1)}`$ choices of $`d_0\mid X_x`$. Apply the worst-count deletion above to $`(x,z,d_0)`$, using (2) for $A$ and (1) for $B$, since the adjusted integers divide the corresponding residuals. The sum of worst counts increases by at most a factor equal to the maximum number of choices of $`d_0`$. Discard columns of degree below the edge count divided by the number of possible columns and by $`\log N`$. This leaves $`N^{2+w-o(1)}`$ edges and degrees $`m_z\ge N^{w-o(1)}`$. Retain both a fixed power saving in the worst test with $`\nu=0.1`$ and a vanishing bad fraction for a slowly decreasing threshold. One can equivalently impose the test before splitting by $`d_0`$, by choosing the slow threshold so that the bad count is $`o(E_0/(N^2D_{\max}\log N))`$ for $`E_0`$ retained edges and $`D_{\max}=\max d_0=N^{o(1)}`$.

From here on let $r=4$ or $5$ be the number of rows to be selected. All but $`o(m_z^r)`$ ordered choices of $r$ rows are distinct and have pairwise gcds at most $`N^{o(1)}`$ among all $2r$ numerators and denominators. Each additional row tests at most eight previous integers.

* **Within a column**, a fixed rational $t$ determines $`|B|`$. Since $`B\mid r_y`$, (1) with fixed $(x,z)$ bounds its number of original row labels by $`N^{w-b+o(1)}`$.
* **Across columns**, after fixing the rows, the reduced numerator of any given $`t_i/t_j`$ retains a divisor of $`|A_i|`$ of size $`N^{a-o(1)}`$. Only a subpolynomial factor cancels within the column. Enumerate divisors of that fixed numerator and apply (1) to $`(x,y_i)`$, using $`A_i\mid r_z`$. This bounds the number of original column labels for the given ratio by $`N^{w-a+o(1)}`$.

## Exceptional triples of shortest directions

For fixed $`x,d_0`$ and each pair of row labels, choose the shortest vector in the lattice of integer pairs $(p,r)$ with $`p\equiv (t_i/t_j)r\pmod q`$. The lattice depends only on the two row labels by (4). Break ties in advance and use the exchanged vector for the inverse ratio. A shortest vector has length $`O(\sqrt q)`$ by pigeonholing pairs of coordinates from $0$ to $`\lceil\sqrt q\rceil`$ into $q$ residue classes. Both coordinates are nonzero for large $q$. Write it as $`h_0(P,R)`$ with $`P/R`$ reduced. For $`J=\max(|P|,|R|)`$ the valid modulus is

```math
 M=q/\gcd(q,h_0),\qquad Rt_i\equiv Pt_j\pmod M,\qquad
 J\ll\sqrt q,\quad M/J\gg\sqrt q.
```

For instance $(-2,2)$ is shortest in $`p\equiv3r\pmod 8`$. The reduced vector $(-1,1)$ obeys the congruence modulo $4$ and fails it modulo $8$.

Suppose the three shortest directions on a triple are compatible, so they are ratios $`f_i/f_j`$. Choose a pair of greatest reduced height and relabel it as $`f_2/f_1=P_2/R_2`$. Fix those rows. Write $`f_3/f_1=P/R`$ and group its height in $`[J,2J)`$. Fix $M$, $`d_1=\gcd(P,P_2)`$ and $`d_2=\gcd(R,R_2)`$. These cost $`N^{o(1)}`$ choices. Put $`P'=P/d_1`$, $`R'=R/d_2`$. The height bound for $`f_3/f_2`$ gives $`|R'|\le d_1`$ when $`|P_2|\ge |R_2|`$, and $`|P'|\le d_2`$ otherwise. The other coordinate is bounded by $`2J/d_1`$ or $`2J/d_2`$, respectively.

The vector $`(R'A_3,P'B_3)`$ therefore lies in a fixed rectangle with product of side bounds at most $`2J N^{d+o(1)}`$, in the lattice $`d_2 X\equiv d_1 t_1Y\pmod M`$ of index $M$. Here $`\gcd(d_1,d_2)=1`$ and $`t_1`$ is a unit. The rectangle count bounds its directions by $`N^{\beta+o(1)}`$ where $`\beta=d-Q_0/2\le0.572`$.

Let $`B_{\rm rem}=|B_3|/\gcd(B_3,R')`$. It divides the reduced denominator of this direction.

1. If $`B_{\rm rem}\ge N^{0.59}`$, enumerate its possible values by divisors and use (1) at fixed $(x,z)$. Summing over directions costs at most $`N^{w-0.018+o(1)}`$ labels.
2. Otherwise divide each vector by $`\gcd(B_3,R')\ge N^{b-0.59-o(1)}`$. This divisor is coprime to $q$, so the lattice is preserved. The reduced rectangle has area $o(M)$ since

```math
 2(b-0.59)-\beta\ge0.248-1.5\ell-c\ge0.032.
```

There is at most one direction. If $`B_{\rm rem}\ge N^{0.1}`$ use (1) again. Otherwise $`|R'|\ge N^{b-0.1-o(1)}`$ and $`|P'R'|\le2J`$. Thus $`|P'|\le N^{1.6-b+o(1)}`$. The reduced numerator retains the divisor $`|A_3|/\gcd(A_3,P')`$ of size at least $`N^{d-1.6-o(1)}\ge N^{0.256-o(1)}`$. That numerator is at most $`N^4`$ in absolute value. The uniform test at $0.1$ gives a fixed power saving, enough for all subpolynomially many labels. Overall $`o(m_z^3)`$ triples are lost. Setting the first cutoff to $0.572$ would provide no strict saving there.

## Exceptional quadratic forms

Work within a single column on quadruples already passing the gcd tests. Let $C$ be a primitive symmetric integer matrix with zero diagonal and $`F(T)=\sum_{i\lt j}C_{ij}T_iT_j`$ absolutely irreducible. Require both $F(t)=0$ in $`\mathbb Q`$ and $`Ct\equiv0\pmod G`$ for some $`G\mid q`$. Put $`g=\log_N G`$, $`\gamma=\log_N\max |C_{ij}|`$, $`j=g-\gamma`$. For the first selection let $`u_*= \lambda`$ and for the second let $`u_*=0`$ with $`\lambda\le0.003`$. Discard any quadruple admitting a witness with

```math
 j\ge1.421+4u_*+\ell+5c+4E-0.0001. \qquad\mathrm{(5)}
```

Modulo $G$, each row sum of $`(C_{ij}t_i t_j)`$ vanishes and its upper triangle sums to zero exactly. Subtracting the upper sum from two row sums proves equality of opposite edges without dividing by two. Write their residues as $u,v,h$ with $u+v+h=0$ modulo $G$.

If $`C_{12}=0`$, then $`C_{34}=0`$ since $`G\gt \max|C_{ij}|`$. Write $`t_1/t_2=x_1/x_2`$ and $`t_3/t_4=x_3/x_4`$ in lowest terms. All four $`|x_i|`$ have exponent $d$ by the gcd tests. The exact equation gives

```math
 (C_{13}x_1+C_{23}x_2,C_{14}x_1+C_{24}x_2)=k(x_4,-x_3)
```

with integer $k$. The gradient gives $`G\mid k`$, whereas $`|k|\le N^{\gamma+o(1)}\lt G`$. Hence the cross block is singular, contradicting irreducibility. All six coefficients are nonzero.

Let $`d_1,d_2,d_3`$ be the gcds of $u,v,h$ with $G$. They are pairwise coprime since a prime dividing two would divide all entries of $C$. Relabel so their exponents satisfy $`X\ge Y\ge Z`$. Let $`P_1,P_2,P_3`$ be the products of the opposite coefficients in these matchings and $`P=P_3-P_1-P_2`$. Multiplication by the unit $`\prod_i t_i`$ gives $`P\prod_i t_i\equiv 2uv\pmod G`$, so $`d_1d_2\mid P`$. Moreover

```math
 \det C=P^2-4P_1P_2,\qquad G^2\mid\det C.
```

For divisibility, change basis at each prime of $G$ using $`t,e_2,e_3,e_4`$. The first diagonal entry is exactly $2F(t)=0$ and both the first row and column vanish modulo the local part of $G$.

Group coefficient heights dyadically. Enumerating $P$ and $`\det C/G^2`$, including zero, costs at most

```math
 N^{\max(2\gamma,6\gamma-2g)-X-Y+o(1)}.
```

Indeed $`d_i\le N^\gamma`$, and the fixed nonzero integer $`4P_1P_2=P^2-\det C`$ permits recovery of all six coefficients by signed divisor choices. The choices of $`G,d_i`$ and height group cost only $`N^{o(1)}`$.

For fixed $`C,G`$ choose a reference solution $`t^0`$ and write $`s_i=t_i/t_i^0`$ modulo $G$. Adding the first two rows of the scaled gradient equations gives $`u(s_1+s_2-s_3-s_4)=0`$ modulo $G$. The other two matchings give analogous equations. Adding the latter two after reducing their moduli gives $`2(s_1-s_2)=0`$ modulo $`G/(d_2d_3)`$. Thus given earlier entries, the second, third and fourth values each occupy at most one class modulo, respectively,

```math
 \frac G{\gcd(G,2d_2d_3)},\qquad
 \frac G{\gcd(G,2d_1)},\qquad
 \frac G{\gcd(G,2)}.
```

The last two moduli are least common multiples of the available pair restrictions. This keeps the loss at the prime two. The number of different reduced values in one class modulo $M$ is $`O(1+N^{d+o(1)}/M)`$ by the rectangle count. The first row has $`m_z`$ choices. Only the next three incur the multiplicity $`N^{w-b+o(1)}`$. Combining with the matrix count gives a fraction at most $`N^{T-3b+o(1)}`$ of the quadruples, where

```math
 \begin{aligned}
 R&=(d-g+Y+Z)_++(d-g+X)_++(d-g)_+,\\
 T&=\max(2\gamma,6\gamma-2g)-X-Y+R .
 \end{aligned}
```

If $`g\ge2.4`$, then $`R\le X+Y`$. For two positive terms use $`Z\le g/3\le2(g-2)`$, and for one use $`Z\le X`$. Using (5), $`g\le Q'+o(1)`$ and $`b\ge1-\lambda-\ell-c`$ gives

```math
 \begin{aligned}
 2\gamma-3b&\le-0.130+3\lambda-8u_*-\ell-7c-6E+0.0002+o(1),\\
 6\gamma-2g-3b&\le-0.102+3\lambda-24u_*-7\ell-27c-20E+0.0006+o(1).
 \end{aligned}
```

Both bounds are at most $-0.0924+o(1)$. For $`g\lt 2.4`$, $`j\ge1.42`$ implies $`2\gamma\lt g`$. On $`2\le g\lt 2.4`$, use $`Z\le\gamma`$ to get $`T\le\max(2\gamma,3\gamma+4-2g)\le2.14`$. On $`g\lt 2`$, replace $d$ by $2$ to obtain $`T\le2\gamma+Z+3(2-g)\le1.74`$. Since $`3b\ge2.568`$, these cases also leave a strict saving. Thus all the quadratic exclusions together cost $`o(m_z^4)`$, including matrices of determinant zero.

## Common labels and the order of the two selections

For $r=4$ or $5$, exclude all placements of a bad triple or quadruple before choosing the common rows. Extending the counts by $`m_z^{r-3}`$ or $`m_z^{r-4}`$ and summing over a bounded number of placements still costs $`o(m_z^r)`$. Choose $`(x,d_0)`$ carrying at least $`N^{1+w-o(1)}`$ edges. There are at most $N$ different original columns $z$. Convexity gives

```math
 \sum_z m_z^r\ge N^{1-r}\Big(\sum_z m_z\Big)^r\ge N^{1+rw-o(1)} .
```

Dividing by at most $`N^r`$ ordered row tuples yields a fixed tuple and at least $`N^{m-o(1)}`$ distinct column labels, where

```math
 m=rw-(r-1),\qquad
 m_*=m-(w-a)\ge L_r=1-r\lambda-(\ell+c)/2 .
```

The last inequality uses $`a\ge d/2`$. The multiplicity bound holds for every fixed ratio on these columns, including after restriction to a subset. The count $m$ continues to refer to original column labels. For fixed positions and a fixed matrix, the gcd $`G_*=\gcd(q,Ct)`$ after clearing unit denominators is the same on every column, since the column vectors are proportional by units modulo $q$.

For clarity, the numerical interface with the separate geometric argument can be checked directly. Put $`\zeta=0.57-\ell/5`$, $`\sigma=\zeta/8`$. Then $`Q_0-5\zeta=0.006`$ and $`L_5-\beta\ge0.212`$. If the geometric argument gives $`m_*\le\max(2A,A+\beta-\sigma,\beta)`$ for a quadratic with $`A=(3d/2-Q'+j/4)_+`$, it follows that

```math
 j\ge4\big(\min(L_r/2,L_r-\beta+\sigma)-3d/2+Q'\big).
```

For $r=4$ the branches are $`1.424+4\lambda+\ell+5c+4E`$ and $`1.421+4\lambda+1.9\ell+8c+4E`$. For $r=5$ the coefficients of $`\lambda`$ become $2$ and $0$, respectively. Both cases fall inside (5) with room for finite-table errors.

Use $r=4$ first. The additional input for the second selection is the four-row estimate

```math
 B(E-s_0)+t(8/3-t)\lambda+(1-C_1)\ell/2+
 ((1+t)A_1-C_1/2)c\le0,
```

where $`t=(\sqrt{129}-9)/4`$, $`A_1=1-t/3`$, $`B=(1+t)A_1-1/2`$, $`C_1=(1-2t/3+t^2/6)/2`$ and $`s_0=0.144-(17-\sqrt{129})/40`$. The rational bounds $`0.58945\lt t\lt 0.58946`$ give $`B\gt 0`$ and coefficients of $`\lambda,\ell,c`$ greater than $`B,B/3,B`$, respectively. Hence $`E+\lambda+\ell/3+c\le s_0\lt 0.003`$. This is a restriction on the limiting parameters of the family. Return to that family for $r=5$, applying all the exclusions anew. No extension of a previously chosen four-tuple is required.

The resulting rectangular array records individually positive weighted triples. It does not imply a common positive-measure intersection of all those triples or settle the lonely runner conjecture.
