# What remains after optimizing all columns

**Relative obstruction.** Fix any polynomial-width input table on the full fractional family. Use the table of [equation (11)](construction.md), with $K\ge8s$ chosen before the observation and labels. It has width $O(r+s^2)$ from original width $r$. Use [the low-rank fiber experiment](../overlapping-columns/fiber.md) at `d7fe044e5952f3a7bb0bf08daf3a3dd2079c81f5` with active side $s$. Choose the block side $b=\Theta(s)$ sufficiently small, at most $s/16$. Write $T\ge s/2$ for the number of tested selectors and $p=Tb$. The observation can have rank up to a sufficiently small constant times $s^2$. The argument applies to **every** experiment with the following properties.

* The shared matrix $X$ is a uniform choice from a set indexed by distinct $h=s^2$ bit strings. Its entropy in bits is at least $h-0.005 b^2$. Each entry differs from $1+(\delta/2)\sigma_e$ by at most $`2^{-20}\delta`$ for its sign $\sigma_e$.
* The selector symbols $A$ are independent of $X$. Independently at each of the $T$ selectors choose the special empty symbol with probability one half, otherwise a uniform subset of its $b$ active left labels. Write $`U_{ia}`$ for the indicators of membership, with all bits zero for the special symbol. The blocks can differ by selector. On internal edges of a block pay the right end for left labels in the subset and the left end otherwise. Crossings pay outside the block. Thus
```math
         b_{ia}=(1-U_{ia})\sum_{j\ \mathrm{in\ the\ right\ block}} X_{aj}.      \qquad (12)
```
The remaining totals may be chosen jointly in any way allowed by the experiment. Only this law and (12) enter the proof. The geometric fiber construction supplies such a test at **one value** of the observation even for an observation chosen after the table. In that construction retain at least half the selectors in each of the three groups before fixing the block size. This application uses the geometric assertion (20)–(25) alone. The numerical estimates (26) and (31) and their separate review are outside this proof.

Allow any finite deterministic label $\Gamma$ satisfying, in bits,

```math
           \mathcal H(\Gamma\mid A)+\mathcal H(\Gamma\mid X)\le p/2048 .        \qquad (13)
```

This includes $\mathcal H(\Gamma\mid A)\le c_0 b^2$ for sufficiently small $c_0$ and $\mathcal H(\Gamma\mid X)=o(s/\log^4 s)$, also after converting from nats. The same proof works if only $\mathcal H(\Gamma)\le p/2048$ is known. In each class even allow $\lfloor p/256\rfloor$ additional arbitrary row functions shared across all word columns. New columns can use nonnegative combinations of the resulting rows. The extra rows may be different in different classes, a relaxation of one table. If realized as additional nonnegative products in a table, each is charged.

**Claim.** When the remaining shift $d$ is common across words, the minimum unconditional mean in [the simultaneous subtraction problem (3)](cone.md) is at least $Kb/4096$. This lower bound holds uniformly over all translations per class and even with arbitrary new columns in that class. For the plain embedding version any choice of the minimizing completions in [the segment example](construction.md#coexistence-with-all-ordered-tied-completions) works. In particular the bound holds for the minimizing translation of mean deficit in (27) of [the predecessor](../minimizing-completions/means.md), with or without extra nonnegative slack from its Jensen comparison.

There is a stronger version. For each class, tested selector $i$ and omitted right label $j$, allow a different translation, a different signed shift $`d_{ij}`$ on samples of the class and different nonnegative column vectors after subtraction. Require the shifted losses to be represented on the same rows for **strictly more than half** the left subsets $S$ at that pair, fixed throughout the class. Use the word with selector $i$ alone, left subset $S$ and all active right labels except $j$. Then

```math
               \mathbb E\,\frac1{Tb}\sum_{ij}(d_{ij})_+\ \ge\ Kb/4096 .        \qquad (14)
```

This bounds any clipped payment which dominates the positive shift. In fact at the true unshifted tie the original loss is zero. With ordinary coordinatewise offsets the payment of the clipped column is at least its signed payment after subtraction, and also nonnegative. All offsets permitted in the common subtraction problem yield a nonnegative common residual by the fixed winning word. Thus (14) implies the claim. Any coincidence restrictions on the new columns only shrink the available choices.

## Many classes have both kinds of variation

Independence and determinism give $\mathcal H(\Gamma)\le\mathcal H(\Gamma\mid A)+\mathcal H(\Gamma\mid X)$ by nonnegativity of the conditional mutual information of $A,X$ given $\Gamma$. Let $q=\lfloor p/64\rfloor$. In a class call a reading biased if its minority probability is less than $1/32$. By [the reading count (7)](readings.md), $q$ biased readings force a sign entropy deficit of at least $q/2$. For all sufficiently large sizes $q\ge p/65$ and $q\ge\sqrt h$. The expected conditional deficit obeys

```math
     h-\mathcal H(X\mid\Gamma)\le0.005 b^2+p/2048\le p/800
```

since $b/T\le1/8$. Thus classes with at least $q$ biased readings have probability at most $130/800$.

On the other hand $\mathcal H(U\mid X)\ge p/2$ by conditioning also on the special indicators. Consequently $\mathcal H(U\mid X,\Gamma)\ge p/2-p/2048$. The class values $\mathcal H(U\mid X,\Gamma=\gamma)$ lie in $[0,p]$. Those at least $p/4$ therefore have probability at least $(1/4-1/2048)/(3/4)$. Intersecting gives probability at least $1/8$ for classes with both this property and fewer than $q$ biased readings.

## A direction that detects the loss

Fix such a class, with conditional probability vector $\mu$. Choose a single matrix value $`X_*`$ in it having at least $`2^{p/4}`$ distinct subset patterns in the class, by the entropy bound. Restrict attention temporarily to samples with that matrix. Keep the linear space spanned there by

1. the constant function,
2. the normalized original row functions $f_i$ of all biased readings, evaluated at the actual selected prices,
3. all the additional row functions allowed above.

Its dimension is at most $q+\lfloor p/256\rfloor$. This holds even if the extra functions are selected after seeing all the data.

By the Sandwich Theorem the subset patterns shatter at least $\lfloor p/32\rfloor$ coordinates. Indeed if they did not, their number would be at most $`\sum_{j\le p/32}{p\choose j}\le2^{H_2(1/32)p}\lt2^{p/4}`$. Here shattering means that all patterns occur on the specified coordinates. Among these shattered coordinates at most the dimension of the space can be approximated in sup norm by its functions with error strictly below $1/2$. Otherwise center the approximants by subtracting $1/2$. A nonzero dependence among the centered functions would contradict realization of the pattern matching the signs of its coefficients. Every nonzero term in that relation would be positive there.

For large $p$ this leaves at least $p/128$ coordinates at distance at least $1/2$, hence at least $T/128$ selectors containing such a coordinate. For each such selector take one of these left labels $a$. By finite-dimensional separation in the sup norm there is a signed vector $\alpha$ on the fixed-matrix samples, extended by zero to the class, annihilating the indicated space with $`\|\alpha\|_1=1`$ and $`|\alpha\cdot U_{ia}|\ge1/2`$. Equivalently take a norming functional on the quotient by the space and lift it. There is no inverse probability cost for this slice. Its arbitrary signed vector will only be evaluated on the paid rows.

## Nonnegativity on all the actual rows

We verify (5). Every function of $X$ alone is killed by $\alpha$, as are the extra functions. Thus in (11) the only rows to check are $`M D_{\ell t}+f_\ell`$ for unbiased readings. Their conditional expectations are at least $M/32=2KB$, using $B$ here for the uniform row bound in the construction. Their absolute pairings with $\alpha$ are at most that uniform bound by the unit norm. Hence $\mu/2\pm K\alpha$ are nonnegative on all the paid rows. They need not be nonnegative on individual samples.

For each $j$ the allowed majority of subsets contains two differing at precisely $a$, by pairing all subsets along that coordinate. The loss difference, up to orientation, is $`b_{ia}-\sum_{j'\ne j}X_{aj'}`$ with the sum over the right block. Its pairing with $\alpha$ has absolute value at least $(1-\delta)b/2$ by (12) at $`X_*`$. Either original loss is between zero and $(1+\delta)b^2$ because only crossing payments inside the active block can contribute. Formula (6) now forces

```math
          \mathbb E_\mu d_{ij}\ \ge\ K(1-\delta)b/2-(1+\delta)b^2\space
                                        \ \ge\ Kb/4                    \qquad (15)
```

since $K\ge8s$. For the positive part this applies at every omission at at least $1/128$ of the selectors, on classes of probability at least $1/8$. This proves (14). The directions and words used to certify the inequality may depend on the selector and class. The row functions, readings and added support are fixed before those choices.
