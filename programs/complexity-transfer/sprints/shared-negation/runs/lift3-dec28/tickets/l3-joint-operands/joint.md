# How much of a completely fused request can the prefix supply?

Use [the binary matrix, masks and joint terms](matrix.md). Even an adaptive order can be tested. The result concerns only the **one sum** (2) of a real solution. No list of individual future names is charged.

## What the basis must represent

A scan chooses a fresh physical position from those still unread, learns its permission, and continues. Allow arbitrary computation and memory of this history, the fixed matrix, the test family, and the layer. When discussing this test we may remove the fixed positions and scan the $`2n`$ option positions. They have the same data as in the physical order. We even allow a change of order after every permission. At a cut after $k$ inspections let $p$ denote the resulting history, and $h$ the projection of (2) onto tags and checks.

A menu entry assigns a list $`\mathcal L(p)`$ of possibilities for $h$ to each such history. Its contents can be any function of the prefix. Selection from the list, or choice among different scans or different entries, may use **the entire mask**, without a charge for finding the selection. Examples include the following.

* Any pool of real preimages whose total span has dimension $D$ gives at most $`2^D`$ possibilities after every linear evaluation, including the old column map. An affine offset is free. Basis changes, row permutations, re-encoding at skips, and arbitrary reuse within this span are allowed. A family of such pools may also be chosen separately after the mask, counting the union of their lists. If different pools cooperate on one sum, allow the entire sum of their spaces instead.
* One may store images instead of coefficients. If a compression need only return a projected image, a fiber of dimension $u$ **on the real prefix space** costs at most another $u$ bits when lifting back to actual images. For example if $Q$ is the compression and the real space is $S$, this means $`\dim(S\cap\ker Q)\le u`$. Projecting afterwards to tags and checks cannot increase the count. Include all allowed extra translations in the budget. This tests the joint object, without requiring that $Q$ hit any other name.
* One may use $b$ future-dependent bits to move the basis or revise the representation, with a factor $`2^b`$ in the list bound by taking all possibilities. The same enumeration works if these bits influence the order. More generally a decoder with only $b$ bits from the future and unrestricted prefix data gives such a list. This includes nonlinear decoding.

Let $`0\lt\eta`$ be a sufficiently small absolute constant. For all large orders, all the menus with a total of at most $`2^{\eta n}`$ possibilities per cut, **summed across the offered scans**, can fail simultaneously on a single positive at every cut

```math
                       |k-n|\le n/1000 .                              \qquad (5)
```

More precisely for **any one** such bank fixed before the draw, with probability $`1-2^{-\Omega(n)}`$ the actual $h$ is missing from every offered list at every cut (5). The same data can serve every layer, including unrelated banks at different layers. This shows why an arbitrary change of basis even on every skip does not by itself solve representation of the joint requests. It also shows why it matters whether a new representation can read the rest of the input for free.

## A comparison of laws for adaptive inspections

First take independent uniform bits $`y_i`$ and independent indicators of $W$ of mean $`1/4`$. Call this the product law. Generate permissions by the same rule, whether or not the checks hold. The desired law is obtained by conditioning on $`Ay=0`$ and independently on
```math
               G=\{|W|=r-1,\ A_W\text{ injective}\}.
```
We have $`\Pr(G)\ge1/(8(n+1))`$. The mode $r$ of the binomial has probability at least $`1/(n+1)`$, the preceding mass is at least half of it by the ratio, and at least a quarter of those sets are independent. These polynomial factors will be harmless.

Call the first inspection of a pair a fresh visit. Its chosen option is the early option. The other one is late, even if it is never inspected by the current time. Extend a scan to read all positions. For its first $`n-r`$ fresh visits count
* $H$, the number with early permission one,
* $J$, the number with the late option used by $y$ **and** both permissions one.

At a fresh visit the early option is fixed before the new values are revealed. Under the product law the two counts are individually binomial with success probabilities $`5/8`$ and $`1/8`$. The choices of later inspections can use previous answers arbitrarily. Hence except with probability exponentially small in $n$,
```math
                     H\ge 0.45 n,\qquad J\ge 0.08 n.                    \qquad (6)
```
Here and below for independent bits of mean $p$ the probability of a fixed downward deviation of the empirical mean is exponentially small. For a threshold $`p-\delta`$ apply Markov to the negative exponential of the sum. The per-draw factor $`e^{t(p-\delta)}(1-p+pe^{-t})`$ equals one at zero and has derivative $`-\delta`$ there, so is strictly below one at some fixed $`t\gt0`$.

For (6) the change of law costs at most $`8(n+1)2^d`$, where $`d=\lceil3\sqrt n\rceil`$. To see this, expose both hidden values of each visited position to the analyst on the first $`n-r`$ fresh visits. At each leaf of this exposure the remaining $r$ columns have rank at least $`r-d`$ by the simultaneous rank condition. The product probability of $`Ay=0`$ there is at most $`2^{-r+d}`$, compared to $`2^{-r}`$ overall. The adaptive path leading to the leaf has imposed no restriction on those unseen bits. This proves the bound including the subsequent conditioning by $G$.

We will also use that the first $`\lfloor0.49n\rfloor`$ fresh visits see at least $`0.10n`$ members of $W$ except with exponentially small probability. This follows either by the same reasoning or by conditioning on all $y$ first, using independence of each fresh membership before conditioning by $G$.

## Guessing a single aggregate

Fix a scan, time in (5) and a guess $`\hat h(p)`$. Partition the indices into $C$ with both options read, $`B_1`$ with only the early option read and its permission one, $`B_0`$ with that permission zero, and $Z$ still unseen. Locally write $`c=|C|`$, $`z=|Z|`$, $`b_1=|B_1|`$, $`a=|C\cap W|`$. We have
```math
        |c-z|\le n/1000,\qquad
        h=\sum_{i\in C} v_i(y)+\sum_{i\in B_1:\ y_i\ {\rm early}}v_i(y) .  \qquad (7)
```

On $`B_0`$ the used option is late. On $`B_1`$ the guess determines the used option by its tag. Let $l$ be the number in $`B_1`$ guessed late. Discard impossible tag patterns. Conditional on a history under the product law the restrictions factor by index, even adaptively, since fixing all the answers on the path fixes all the inspections. Compute three successive probabilities.

1. On $`B_1`$, after a one the probabilities for early and late use are $`4/5`$ and $`1/5`$. The probability of the guessed split terms is $`(4/5)^{b_1}4^{-l}`$.
2. Given those terms, the check part of the guess specifies $`A_{C\cap W} y_{C\cap W}`$. The bits there are still independent fair bits. When $`a\gt r-1`$ the history is already excluded by $G$. Otherwise this equality has probability at most $`2^{-a+d}`$ by the rank condition.
3. Even after fixing the used options at every visited index, $`Ay=0`$ has probability at most $`2^{-\min(z,r)+d}`$ from the unseen coordinates.

These are bounds from the product law before imposing $G$. For a successful guess $l$ is the actual number of late uses among $`B_1`$. Since $`(5/4)^{10}\gt 2^3`$, dividing by the probability of the desired conditioning gives an upper bound on successful typical guesses of

```math
     8(n+1)2^{2d-E},\qquad
     E=a+0.30 b_1+2l-\max(0,r-z),                                    \qquad (8)
```

using a lower bound for $E$ uniform on histories admitting such a guess. There is no additional factor for the number of histories. The estimates are averaged with their **product** probabilities, and a history admitting no typical success contributes zero.

If $`z\ge r`$, at least $`\lfloor0.49n\rfloor`$ indices have been visited by (5). Every visited member of $W$ is in $`C\cap W`$ or $`B_1`$. Thus $`E\ge0.03n`$ on typical histories.

If $`z\lt r`$, the first $`n-r`$ fresh visits have occurred. Now
```math
           b_1\ge H-c,\qquad l+a\ge J,\qquad a\le c.
```
In particular $`a+2l\ge\max(J,2J-c)`$. Also $`r-z\le r-c+0.001 n`$. Substituting in (8),
```math
 E\ge 0.30(0.45n-c)+\max(0.08n,0.16n-c)-0.251n+c
     \ge 0.020n .                                                     \qquad (9)
```
The minimum of the displayed piecewise linear bound is at $`c=0.08n`$.

Thus a single guess has exponentially small success. The atypical events also cost exponentially little. Choose $`\eta`$ smaller than the resulting exponent and union over all list entries, scans, times and layers, padding shorter lists by repetition. This proves (5). Private randomness fixed independently of the mask can also be averaged out. In particular the same law rules out a success probability bounded away from zero on every input for randomized scans with these budgets.

## Necessity and simultaneity

For a single prefix policy one may take the list of the $`2^{\lfloor\eta n\rfloor}`$ most likely projected sums conditional on each observed history. Even that list misses with overwhelming probability. There are therefore histories with exponentially many distinct genuine demands from compatible completions of the **same observed prefix**, spanning dimension $`\Omega(n)`$, since an affine space of dimension $D$ has $`2^D`$ elements. On one full positive the demand at each fixed cut is unique. We have not added demands belonging to different completions to infer that a single full solution uses all of them at that cut.

On one full positive there is also a sequence of linearly independent indispensable sums even if the order is selected with hindsight. After each inspection that meets a used option, record the running projected prefix sum. Its new tag did not occur at any earlier time. These $n$ sums are independent. For the order reading each group together, each such term becomes available just as its group finishes, and the next one has a fresh tag. This latter observation alone would allow a different one-dimensional space at each cut. It is the conditional estimate (8) that charges the offered spaces even when they can change.
