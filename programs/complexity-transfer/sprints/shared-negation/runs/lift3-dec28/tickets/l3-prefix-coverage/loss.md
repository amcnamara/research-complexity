# How short can a prefix repair be?

**STRESS · gadget · two different obstructions.** The [pinned coverage argument](coverage.md) spends a square root of a logarithm on possible projection losses. Is even that much needed? Write $`P=16v`$, $`\ell=\log_2 P`$, $`M=16P`$, $`16\le g\le\ell`$ and put
```math
                      k=\lfloor\sqrt\ell\rfloor-3 .
```
Work at sufficiently large orders, so $`k\ge4`$. Use [the literal middle-mask problem](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md#the-sufficient-statement).

* For the common uniform projection, a total of at most $`2^{k-1}`$ auxiliary coefficient words across lists makes a faithful trial **lose the marked name permanently** on a fixed positive of weight $M$, with probability $`1-P^{-\omega(1)}`$. This covers every such positive and every order fixed before the projection. The repeated trial with the original label safeguards and shortened lists actually rejects with high probability.
* Even abandoning that distribution, **no polynomial bank** of prespecified scans can guarantee full surjectivity along a good scan for each positive if the missing equations plus the auxiliary dimension are always below $k$. Different orders and arbitrary matrices for each prefix and count are allowed. This second statement obstructs a sufficient condition. A particular right side can still be reachable through proper images.

Both arguments concern the exact path. A loss on a skipped enabled position of a lower anchor could leave an independent route. At size $M$ no lower anchor exists.

## Erasing the target from all lists

Use any fixed positive of weight $M$, for instance [the distinguished block](extreme.md#a-saturated-member) after omitting $`g-1`$ spares. Count just enabled positions in a fixed order. The first
```math
                         B_0=M/32-1
```
columns are independent jointly with the mark by the augmented support premise. Appending further equations to the original system preserves this independence. Take the pinned common matrix of independent fair projection rows. Through those $`B_0`$ rows, the projected columns at these positions and the projected mark are independent uniform bit strings. Thus at enabled count $w$ the prefix rectangle on the real positions is the leading square of order $w$ in one fair array. The projected target is an independent column.

Allow any auxiliary lists independent of that array and target, fixed before their exposure. They need not be independent of one another. At a tested state let their widths $`d_j`$ satisfy $`\sum_j2^{d_j}\le2^{k-1}`$. They can differ by count. For equal width this means $`d+\log_2 p\le k-1`$ with $p$ lists. Faithfulness here needs only the absence of a marked record whenever the projected marked fiber of that list is empty.

Divide the first $`B_0`$ positions into disjoint consecutive groups of length $`b+k`$ with $`b=\lceil\ell\rceil`$. Ignore a remainder. At any group start $s$ the chance of rank loss greater than $b$ of the leading square is at most $`4\cdot2^{-b^2}`$ by [rectangle counting](extreme.md#a-saturated-member). Consider any exposed leading square with loss at most $b$ and any previous target values.

1. Extend the first $s$ columns by $b$ fresh rows. They become independent with probability at least $`1/4`$. Indeed the fresh array restricted to the old kernel has at least as many rows as its dimension. Full column rank has probability at least $`\prod_{i\ge1}(1-2^{-i})\ge1/4`$. Adding the next $b$ columns makes the square at $`s+b`$ invertible with conditional probability at least $`1/4`$ by the same product on the quotient.
2. Extend these independent columns down another $k$ rows. At $`w=s+b+k`$, the next $k$ fresh columns all lie in their span with probability $`2^{-k^2}`$. The real image is then a graph of a map from the first $`s+b`$ row values to the last $k$ values. In each fixed auxiliary list and for each coefficient word, fixing the earlier target coordinates allows **just one** last string, since the square above is invertible. The last $k$ target bits are still independent uniform. Their chance of avoiding every list is at least $`1/2`$.

Given the past, the probability of this erasure is therefore at least $`2^{-k^2}/32`$ at every start without excessive loss. Stop on either a large loss at a start or an erasure. Bounding the former separately, the probability of no erasure anywhere is at most
```math
 4 B_0 2^{-b^2}+
 \exp\left(-\lfloor B_0/(b+k)\rfloor 2^{-k^2}/32\right)
                      =P^{-\omega(1)} .
```
Indeed $`\ell-k^2\ge6\sqrt\ell-9`$. This proof uses a conditional estimate at a fresh block, without independence between successive leading minors.

At an erasure the marked presence is zero at every list and label of a faithful table. Skipping a disabled position cannot create one. Each enabled inclusion needs the previous marked name as the first term, even if there are repeated names, and every routed bit requires complete presence. At this weight skipping an enabled position has a dead source for the true destination count. Thus the marked presence stays absent through the last position regardless of later choices and collisions. No final list, labeling or vote within this trial can recover. A polynomial bank of draws fails to contain even one faithful surviving trial with probability $`1-P^{-\omega(1)}`$ by a union bound, allowing correlation between trials.

For an actual test, shorten only the lists in the pin to widths satisfying this inequality, keeping $`p=16u+1`$ lists and the original maps and label length, with $`u=\lceil\log_2(2M+2)\rceil`$. The [upper argument](coverage.md#a-high-negative-requires-upper-bounds-everywhere-it-can-reach) applies equally on this positive. Shorter lists only reduce the kernel dimension bound from the real rank estimate. Thus faithfulness fails with probability at most $`2^{2u}(4\cdot2^{-20u}+p2^{-2p})`$, independently of any need for surjectivity. Even after summing this error over the $`4M+1`$ pinned trials it tends to zero. With high probability **all** of those trials reject this one input. This rules out the proposed shortening with the same sampling proof. It cannot exclude exceptional hand-chosen projections, target-aware lists or a representation that creates the marked name afresh.

## Deficits against arbitrary predetermined scans

Now let one scan choose an arbitrary order. At prefix $i$ of true count $w$ give it **any** prescribed array of $w$ rows on the ordinary columns. It need not come from the original matrix or agree with earlier arrays. For the present argument it is fixed given $`i,w`$ and the scan. Call a prefix bad if the real rank is at most $`w-k`$ immediately before an enabled position. If the scan uses $`w-c`$ equations there, pad by $c$ zero rows. With $`c+d\lt k`$, no list of $d$ additional columns can make the actual $`w-c`$ equations onto at a bad prefix. The list could even be chosen after the input. We will force one such prefix **in every scan of the bank on the same positive**. This covers the use of a different guess, column order, projection and row schedule for each trial.

### A local counting bound

Take $`N=16k2^k`$ columns in dimension $t$, $`2k\le t\le6k`$. They are completely arbitrary, including repetitions. Choose $t$ distinct positions uniformly, exposing $`s=t-k`$ of them first in random order. For any space of dimension $s$ containing fewer than $`8k`$ of the $N$ positions, the chance all these first positions lie there is at most $`(8k/N)^s`$. There are at most $`4\cdot2^{ks}`$ such spaces of dimension $s$ in total. With probability at least $`1-4\cdot2^{-s}\ge1/2`$, every space of dimension $s$ containing the sample therefore has at least $`8k`$ positions. Extend the span of the sample to any one such space. As the last $k$ positions are exposed, at least $`8k-t\ge2k`$ remain there. The chance all $t$ selected columns span dimension at most $`t-k`$ is at least
```math
                        \tfrac12(2k/N)^k=2^{-k^2-3k-1}.              \qquad (C)
```
The exposure order is solely for this count. It imposes no change of the scan.

### One fixed population with many positive masks

Let $`\theta=2^{-k-2}`$, $`W=\lfloor(P+1)\theta\rfloor`$. Take $P$ variable positions and $`M-W`$ fixed enabled positions. Exactly $W$ variables will be enabled. Here is one legal matrix with a fraction at least $`2^{-9g}`$ of the uniform choices of size $W$ giving promised positives.

Use $`K=15P`$ common units in the top summand. In the bottom use $`7g`$ fixed zero positions and $`P-W-7g`$ fixed independent directions including one special direction $a$. Reserve one further independent direction $`a'`$ as an optional replacement. This leaves dimension $`W+9g-1`$. In this remainder take all variable columns independently uniform and a uniform vector $z$ for the mark with bottom $`a+z`$. For a fixed subset of size $W$ the projected variable columns are independent except with probability at most $`2^{1-9g}`$. Conditional on independence, $z$ is in their span with probability $`2^{1-9g}`$. Averaging fixes one choice with the claimed fraction. On those masks the rank gives nullity exactly $`7g`$. Replacing $a$ by $`a'`$ gives negatives of identical weight and nullity, since the mark requires $a$. Use the [same uniform nonunit tops and free column argument](extreme.md#a-saturated-member) with $`F=2M-(M-W)-P-1\ge14P`$ to fix a lift meeting all three augmented conditions simultaneously. This choice is before any bank. For a fully specified member take the first choices in column order satisfying the respective counts.

### A mask meeting every scan

Temporarily choose the variable positions independently with probability $`\theta`$. For one scan, group just the variable positions in its order into groups of $`N+1`$. Each group ends with a designated variable. Use the prefix immediately **before** that last position, including all fixed enabled positions encountered so far. Discard a final incomplete group.

Conditional on all earlier groups, the number $t$ selected in the first $N$ positions of this group has mean $`4k`$ and variance at most $`4k`$. Hence $`2k\le t\le6k`$ with probability at least one half by Chebyshev. Conditional on this count the selected set is uniform. The prefix index and total $w$ are now fixed. The other enabled columns number $`w-t`$. Enlarge their span arbitrarily to dimension $`w-t`$ and pass to the quotient of dimension $t$. The array of $N$ projected variable columns is fixed before seeing the selected subset. By (C) the whole real rank is at most $`w-k`$ with conditional probability at least $`2^{-k^2-3k-1}`$. Require also that the designated last position is enabled. The chance of a bad prefix in this group, conditional on earlier groups, is at least
```math
             \tfrac12\theta\,2^{-k^2-3k-1}=2^{-k^2-4k-4}.
```
For counts above $M$ in this temporary experiment extend arrays arbitrarily. Such counts disappear under the conditioning below.

The chance that one scan avoids every bad prefix is at most
```math
    \exp(-Z),\qquad
    Z=\lfloor P/(N+1)\rfloor\,2^{-k^2-4k-4}
         \ \ge\ \frac{2^{\ell-k^2-5k}}{576k}.
```
This eventually dominates any constant times $`\log P`$ in the exponent because $`\ell-k^2-5k\ge\sqrt\ell+6`$. The binomial mass at its mode $W$ is at least $`1/(P+1)`$. Given that total the subset is uniform. Consequently, even a bank of $J$ scans cannot cover all the indicated positives by scans avoiding bad prefixes if
```math
                         J(P+1)\exp(-Z)\lt 2^{-9g}.
```
This includes every fixed polynomial number of scans, simultaneously as a statement about every bank. The bad mask can depend on the bank. The proof spends only one probability union over its actual scans. There is no union over possible circuits or need to sample a new matrix after seeing them.

## Boundary

Real deficiency of order $`\sqrt{\ell}`$ is therefore a genuine obstruction to replacing the full onto test by one using only a smaller dimension budget, even for many deterministic permutations. Allowing the rank test to look at the input and select arbitrary new columns for the **real** array, piecing together different scans adaptively, or merely requiring joint coverage of particular terms changes the quantifiers. [The common-list control](lists.md) shows why bounded tuple checks alone cannot justify the unchanged update. It does not turn this rank obstruction into a general circuit lower bound. Enumerating all auxiliary words in the assigned architecture pays for the dimension. A different encoding could also change that cost. The [upper construction](width.md) escapes with the larger dimension and obtains the required fixed-exponent decision.
