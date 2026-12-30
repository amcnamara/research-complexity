# A cost on the minimized support under arbitrary redesign

**Author deduction from the simultaneous numerical test.** Even a large completion system cannot take over the numerical lower bound if the resulting minimum is almost affine on each fiber of a low-rank observation. The bound here concerns the original width $r$ on the retained prices. It is separate from the $g_0$ extra factors one must budget to [actually transfer the table](transfer.md).

Let $w$ range over $K_s$ with fixed positive contrast. Allow any convex graph of legal pairs $(w,v)$ over this domain, including arbitrary convex lifts projected down. Write $F(w)=\inf h_Q(v)$ over its fiber and assume finiteness. At every $w$ select a retained completion $v(w)$ preserving all word losses by fixed embedding or fixed convex combinations as in (9). No continuity, optimality or uniqueness is needed. Write $e(w)=h_Q(v(w))-F(w)\ge0$. Use one table (7) of width $r$, with arbitrary $Q$. There is no requirement on the validity of other legal prices. If using the slack corrections of (9), use $r+g_0$ in place of $r$ throughout.

Choose any linear reading of **smaller prices** of rank at most $cs^2$, for sufficiently small $c$. There is a fixed finite experiment on one fiber of that reading, chosen before seeing the completions or added support, with the following property. Let $A$ be its selector symbols and $X$ its weight matrix. Let $\Gamma$ be any finite deterministic label on the experiment, even one computed after the completions. Use entropy in nats and put

```math
 J_F(\Gamma)=\mathbb E F(w)-\mathbb E F\big(\mathbb E[w\mid\Gamma]\big),\qquad\space
 L=\ln(2s).
```

For sufficiently small $c_0\gt0$, the condition $\mathcal H(\Gamma\mid A)\le c_0s^2$ implies

```math
  r\left(1+\mathcal H(\Gamma\mid X)+L^3\big(\mathbb E e+J_F(\Gamma)\big)\right)\space
            \ \ge\ c_1 s^3/L^3 .                                      \qquad (24)
```

Both constants can depend on the fixed proportions and contrast. A constant label always works. The expectation uses just this one test law, with no search for a favorable mixture after seeing the table. In particular the law need not be diffuse. A diffuse measure estimate by itself does not bound $\mathbb E e$ here.

## Why the original rows pay

Use [(21) of the fiber construction](../overlapping-columns/fiber.md) and [(26), (31) of the numerical argument](../overlapping-columns/adaptive.md) at `d7fe044e5952f3a7bb0bf08daf3a3dd2079c81f5` on the active family. Partition its selectors into three fixed linear-sized groups. The ordinary block size there is $\Theta(s)$. Recall the finite law.

* Uniformly sample a common set of sign matrices with entropy deficit at most $0.005$ times the square of the block size in bits. The actual weights are the specified small perturbations of $1+(\delta/2)\sigma$.
* At each tested selector independently choose the special empty symbol with probability one half, otherwise an independent uniform subset of its left block. Pay active edges to the right on those subset rows and left elsewhere. Use the simultaneous complementary fillings in that fiber. Use fixed choices everywhere, so this is a finite law with $A$ independent of $X$.

For each realized label choose one $z_\Gamma\in Q$ maximizing at $\mathbb E[v\mid\Gamma]$, even if this mean is outside the retained set. For every tested word use its fixed embedded column at this same translation for the label. Thus at the selected larger row the scalar entries are

```math
                L_w(c)+h_Q(v)-v\cdot z_\Gamma.                         \qquad (25)
```

This is precisely where losing translations matter. No row pays for a different selection of a completion for each word. The column may be a fixed convex combination. With slack corrections append $S$ and $a_c$ only.

Here are the details justifying use of the numerical proof on this partial-domain table.

1. The physical width is already at least $s^2$. Fix any single translation for all rows. Subtract the no-selector column with just payload pair $a,j$ from the no-selector empty column. The difference of their entries is $`X_{aj}`$. These $s^2$ functions are independent on the full active box. This supplies the initial dimension bound used in [the numerical proof](../overlapping-columns/rank.md#why-the-cell-still-gives-a-numerical-bound) even though only selected larger rows are used.
2. On the finite experiment take zero offsets. At the true unshifted ties (25) is just $h_Q(v)-v\cdot z_\Gamma$. At a special empty selector against subset $S'$ and omission $j$ the entry equals $`\sum_{a\in S'}X_{aj}`$ plus this same shift. These are exactly the identities for the conditional mass and sign calculations in (29)–(31). At fixed label the column functions are fixed across all the prices used there. Those calculations use no other property of the larger prices, and the conditional entropy bound on the sign cells is unchanged. In particular no claim that (7) has already transferred to every smaller translation is needed.
3. Each physical row's weak order of column maxima is a deterministic function of $\Gamma$. Its mutual information with $A$ given $X$ is at most $\mathcal H(\Gamma\mid X)$. Thus the summed information in (31) is at most $r\mathcal H(\Gamma\mid X)$. For a constant label (26) suffices.

Finally, the average residual in (31) is **exactly**

```math
 \begin{aligned}
 d&=\mathbb E h_Q(v)-\mathbb E h_Q\big(\mathbb E[v\mid\Gamma]\big)\\[0pt]
  &\le\mathbb E e+J_F(\Gamma).\space
 \end{aligned}                                                       \qquad (26)
```

The identity is linearity at the chosen translation in each class. For the inequality the conditional mean pair is legal by convexity. The expectation outside the support is essential. Combining the three steps gives (24). The common-point loss identity is related to [the earlier mixture argument](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/small-defect/mixtures.md#why-integer-averages-are-sufficient) at `452cfbe541bef72b3225ee5e2f5cf9a73078505a`. Here we use fixed conditional laws and bound their loss by the minimized value and the excess, without exchanging a worst case and a mixture.

## Subtracting contributions that already have their own factors

There is a stronger version on the very same experiment. At each $z_\Gamma$ chosen above let $g_\Gamma(c)$ be the actual column vector used in (25), including corrections if any. Put $`o_{\Gamma,\ell}=\min_c g_{\Gamma,\ell}(c)`$ over all smaller words, and write $f$ for the actual row, also including any corrections. Then (24) holds with $\mathbb E e+J_F(\Gamma)$ replaced by

```math
         \mathbb E e+J_F(\Gamma)-\mathbb E[f^\top o_\Gamma].           \qquad (27)
```

Indeed the offset works on every word simultaneously. Its payment is at most the unshifted deficit by testing a zero-loss word. After subtracting it the common shift in (25) stays nonnegative and (26) drops by exactly the mean offset payment on the left. The weak orders remain functions of the label, so the same argument proves the claim.

Even the coordinatewise minimum can be improved if the same rows admit new nonnegative columns. At fixed label one can use any common payment vector $o_\Gamma\ge0$ for which the scalar entries (25) minus $f^\top o_\Gamma$ have nonnegative representations on the same rows by fixed columns across that class. This follows by using those columns directly in the three steps above. For this test one can restrict such refactorizations to preserve a single choice at equal sums. No extra columns indexed by the individual sample within a class are allowed.

For example an added deficit implemented by a separate group of products with identical columns across these words can be subtracted in full, irrespective of its coefficient scale. The improvement prices the shift actually left in this representation. An abstract splitting of the height with no such nonnegative representations gives no subtraction.

## Consequences and first gap

* If all selected completions minimize, and $F$ is affine on each reading fiber, then $r=\Omega(s^3/L^3)$ regardless of the number of legal inequalities. For uniform approximation by an affine function on each fiber to error $b$ use $J_F\le2b$ for the constant label. If one also tolerates bounded retained excess this forces $\Omega(s^3/L^6)$ width. The affine functions may depend on the reading.
* With exact minimizers, if a polynomial list of affine pieces suffices on the test fiber in the sense that each label class lies in a convex set on which $F$ is affine, then $r=\Omega(s^3/L^4)$. A label depending only on $X$ with entropy at most $c_0s^2$ costs no order term even for much longer lists.
* At $r=O(s^2 L)$, whenever $\mathcal H(\Gamma\mid X)=o(s/L^4)$ and the other entropy condition holds, $\mathbb E e+J_F(\Gamma)=\Omega(s/L^7)$. In particular with exact transfer this much nonlinearity must remain in the minimum after such a partition. Even the subcubic target $r=O(s^\nu L^2)$ of the chord construction, $\nu=(3+\log_2 7)/2$, requires $`\Omega(s^{3-\nu}/L^8)`$ for the constant label.

There is a two-price consequence with a logarithmic loss. Let $B$ bound all midpoint deficits of $F$ in the reading fiber. On a chord its deficit from linear interpolation is concave and vanishes at both ends, so it is at most $2B$ at every mixing weight. For each class express the mean of $(w,F(w))$ using at most $D_s+2$ support points, where $D_s=3s(3s+1)/2$. This follows by eliminating affine dependences from the positive weights. Merge their masses by a binary tree of height at most $\lceil\log_2(D_s+2)\rceil$. Each level costs at most $2B$ after weighting by the node masses. Consequently $J_F(\Gamma)\le 2B\lceil\log_2(D_s+2)\rceil$. For example at counting cost with exact minimizers, one chord of this active fiber has midpoint deficit $\Omega(s/L^8)$.

There is no upper bound on the raw deficits from width alone. A cheap segment can be scaled arbitrarily. A useful next test would bound the remainder in (27) by exploiting all simultaneous representations of the same rows. The inequality does not count a large Jensen deficit as a new factor.
