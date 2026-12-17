# Common-time comparison and energy decomposition

**Scope and finding.** I checked the internal arguments of Sections 13–24 through the final steps of the common-time comparison and the energy decomposition. I found no unresolved internal gap in that chain. This finding takes the cited external theorems, the direction estimates of Section 2 and the pair bounds of Section 12 as inputs. It does not certify the rest of the paper or resolve the Lonely Runner Conjecture.

## Order of proof

Sections 18 and 23 cite one another. Their individual claims admit the following order of proof.

1. The interval and linear-form estimates at the start of Section 18 require no comparison of the actual and independent laws.
2. These estimates and Sections 13, 17 and 19–22 give the **unweighted** comparison in Section 23. The induction decreases the number of boxes plus the number of free coordinates. A common divisor can be removed here because this step uses only unweighted time.
3. Under independent phases, a specified horizontal matrix in a compact chart of row dimension $r$ has probability $`O(N^{-r})`$. Two integral completions differ by an integer combination of the first $r-1$ columns. The possible phases modulo one have widths $O(1/N)$ along free entries and $`O(1/(NL_i))`$ along ordinary entries. Their product gives the claimed bound since $`\prod_i L_i=N`$. Applying it after recombining the nonnegative function pays the chart constant once.
4. This supplies the remaining hypothesis of the conditional first moment in Section 18. The other inputs come from Sections 13, 16 and 17. The weighted comparison then applies to the original columns and the original centre selection.

## Arithmetic and limiting operations

For the divided times $(t+ba)/p$, the input period includes every selected prime. Each sample is uniform modulo $b$. The congruence for the last column uses the difference $`\ell-ba[E\mid A]W`$ before division by $p$. In the opposite operation, multiplication of time can destroy a retained centre when a slower row becomes integral. The proof bounds this loss by averaging over all numerators on an enlarged period. Coprimality of the prime and the speed is unnecessary.

In the colour replacement, opposite target rows use one joint sign law. Each nonconstant monomial consequently contains at most one row from each unoriented pair. The probability estimate first caps the sum over lists. This allows a single frame replacement before the prime determinant sieve. In the cases using that sieve, the number of annihilating columns for one list is $g=o(P)$, so $`2^g`$ times the number of lists remains smaller than the exponential saving in $P$. The central slice with one ordinary axis uses the direct linear-form bound. The table limit in this estimate is taken at fixed prime sets. The approximation order and tolerance may depend on the selected finite lists.

## Application to the near cover

For a fixed prefix in Section 24, low additive energy implies that only $o(N)$ rows of $X$ have a bounded rational representation in its boxes. Omitting those summands costs at most $`2/N`$ each, while the slowest row at every centre is still selected in all of $X$. The complete frame enforces the denominator congruence in each represented hit. The weighted comparison gives a covariance with a single union indicator, without assuming independence of all hits.

Shrinking both groups by $`\lambda`$ multiplies each common-centre overlap by $`\lambda`$. The resulting covariance estimate bounds their summed lengths by $`\lambda^2+o_\lambda(1)`$. Taking the table limit first proves the common-centre estimate. Finally, for fixed $`b\gt 1`$, a direction in a fixed prefix has reduced pair heights $`O_j(N)\lt N^b`$ eventually. The sparse-pair hypothesis makes each direction negligible. The absolute avoidance constant of Section 2 survives passage from fixed prefixes to the full structured part. This gives the positive avoidance limit used to deduce $`\lim \mathbb E U_X\ge1`$.
