# Pay the conditional survival product only in the erased blocks

Use [the supervisor's high-group comparison at dba267d51, (1)–(3)](https://github.com/amcnamara/research-complexity/blob/dba267d51c68418f8320fc62b7e5bc662e732fc4/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/high_group.md) and [the positive block construction](blocks.md). This is a candidate sufficient coverage mechanism for the same fixed filling. It allows all dummy and reserve negatives, and up to $`D\,2^{O(\sqrt{\log r})}`$ negative requests in partially read zero groups under the conditions below. The conclusion supplies a **new** entry with zero negative cost. The hypothetical ordinary HC bound remains the standing premise. The conversion here uses just the supplied signed entry and positive gates.

## Premise on a successful event

Keep (1), the exact upper rejection at $q$, and any distribution on true old words of weight $a$. Suppose a signed entry of polynomial size $S$ has an event of probability $`\rho\ge N^{-L_0}`$ on the random lifts, with one accepting proof per lift in the event. Fix a menu of polynomially many sets $J$ of old indices before the draw. The sets may be large. Write $`z_i`$ for the distinct negative data labels actually used in group $i$. Require on each success, for fixed constants $`A,C`$ and a choice of $`J\cap x=\varnothing`$ from this menu and $`c\in x`$,

```math
\frac{\binom{d-1-z_c}{g}}{\binom{d-1}g}\ge N^{-C},
\qquad
\lambda_i=-\ln(1-z_i/d)\quad(i\notin x\cup J).
\qquad (21)
```

Put $`\lambda_i=0`$ elsewhere. The displayed logarithms must be finite. With $`L=\log_2 r`$, assume

```math
\sum_i\lambda_i\le W=2^{A\sqrt L},\qquad
\max_{|I|\le g}\sum_{i\in I}\lambda_i\le C\ln N .
\qquad (22)
```

There are no other negative limits, even on the remaining high groups. The fixed menu can include all subsets of any fixed constant cardinality or less. Every guess and mask operation is paid below. We do not require the proof to work on the whole low layer, or this event to have probability close to one.

### Comparison to the supervisor product

The earlier (3) with a bounded number of guessed zero groups and inverse-polynomial value implies (21)–(22). The earlier distinguished high group carries more marks, so retaining just $g$ of them only improves survival. The full product over the unguessed zero groups there gives a logarithmic bound on their entire sum. Here the logarithmic bound is required on just the largest $g$ penalties. For example take $`\lfloor 2^{\sqrt L}\rfloor`$ old zero groups each using $`\lfloor d/2\rfloor`$ negatives, with the high group untouched. The original product is superpolynomially small after any bounded number of individual exceptions. The new conditions hold even with $`J=\varnothing`$. This separates conditions on a proof. Such a profile can be forced on chosen lifts by ANDing into a valid positive answer tests for at least $`\lfloor d/2\rfloor`$ negative labels in each designated zero group, using the prefix threshold recurrence. This example makes no claim that the extra requests are necessary for the function.

## A partition common to many successful lifts

The marked high group and the proof and menu choices are now fixed functions of the lift alone. Independently assign each old index uniformly to one of $`B=\lceil 4W^2\rceil`$ blocks. For a fixed successful lift the expected sum

```math
\mathbb E\sum_{i\ne j}\lambda_i\lambda_j
  [i,j\text{ in the same block}]
\le W^2/B\le 1/4
```

counts ordered pairs. With probability at least $`3/4`$ the actual sum is at most one. Call this a good lift for this partition. In a block of total weight $u$ and maximum $m$ (zero for the empty block), the within-block sum is at least $`u^2-mu`$. Thus $`u\le m+1`$. On a good lift, **every** union $E$ of at most $g$ blocks satisfies

```math
\sum_{i\in E}\lambda_i\le C\ln N+g .
\qquad (23)
```

Fix a partition for which the joint probability of success and goodness is at least $`\rho/2`$. The old words for which this conditional probability on lifts is at least $`\rho/4`$ have mass at least $`\rho/4`$. Call these words retained. This averaging takes place before the AND over erasures. [Load.lean](Load.lean) checks the block, sum and extraction inequalities.

## The test for a given erasure

Allow both signs of the old bits outside $E$ and only positive signs inside, as in (14). For each guessed $c,J$ with $`c\notin J`$ require

```math
y_c=1,\qquad |y\setminus J|\ge a .
\qquad (24)
```

These are positive guards. Draw one copy as follows, independently of $y$.

* At $c$ choose $`d+1`$ uniform highs and $g$ uniform marks among the $`d-1`$ zeros. Give those marks rails $`(0,0)`$.
* At every $`i\in J`$ choose $d$ uniform highs and fix the group genuinely.
* At every other index choose one uniform live position and $d$ uniform other highs. The live rails are $`(y_i,0)`$ inside $E$ and **both** supplied signs outside. Fix all other rails genuinely.

Keep the dummies, reserve and all other fixed positions as in the original lift. Charge the AND of the guards and the copied entry. On genuine outside signs with guards passing, the old word represented by positive positions is $`y\setminus J`$. If $y$ is false of weight at most $`a+g`$, this word is false by containment. Its weight is between $a$ and $`a+g`$, regardless of the cardinality of $J$. Raise $`a+g-|y\setminus J|`$ marks at $c$ to get a genuine false graph of weight $q$. The supplied rails are dominated by the genuine ones there. Every such copy rejects. The extra weight guard in (24) permits the larger menu sets and the shorter marked sample.

On a retained true $x$, any compatible choice of $`c,J`$ presents the exact lift distribution. Given a successful good lift for which that choice was selected, the conditional probability of retaining its proof in this copy is

```math
\frac{\binom{d-1-z_c}{g}}{\binom{d-1}g}
\prod_{i\in E\setminus(x\cup J)}(1-z_i/d)
\ \ge\ N^{-2C}e^{-g}.
\qquad (25)
```

Only the erased zero groups can lose a live negative. Conditional on the lift their live positions are independent uniform zeros. The other possible loss is at $c$, where the sample is independent given the lift. This is precisely the product calculation of the supervisor with the index set of the product reduced by stable signs.

## A simultaneous circuit at one polynomial price

Use a uniform guess among the $P$ pairs in the menu with $`c\notin J`$. Sum (25) first on the lifts assigned to each compatible pair, then over the pairs. Incompatible guesses need no success claim. For each retained $x$ and **each** erasure, a copy with its guards accepts with probability at least

```math
\theta=\frac{\rho N^{-2C}e^{-g}}{4P}.
\qquad (26)
```

This bound uses the same retained set for all erasures. OR at most $`\lceil (r+1+\ln Q)/\theta\rceil`$ independent copies per erasure, where $`Q=(B+1)^g`$ as in (15). Since $`2^r Q e^{-(r+1+\ln Q)}\lt1`$, some simultaneous choices serve every retained word at every erasure. For (16) take the local price to be at most that many times $`S+O(r^2+1)`$ including the OR and the guards. The resulting positive answer on old words has polynomial size because $`Q=N^{O(1)}`$ and $`\theta^{-1}=N^{O(1)}`$. No run-time substitution or search over proofs is needed.

Finally apply [the zero-price reverse lift](reserve.md#in-the-other-direction), including (13) of [the earlier decoder](https://github.com/amcnamara/research-complexity/blob/09cc567bc1357a7ca59983b40f09c85052048c43/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-terminal/decoder.md#substitute-without-changing-proof-prices) for all positive access if desired. The new entry wins at least $`\rho/4`$ on the original lifted law. This would meet the adversarial test if the stated proof profiles could be supplied for every subfamily with the same exponents. The ordinary premise alone has not produced them.

## Compatibility with the witness obstruction

Consider (5). Even allowing (21)–(22), a conversion which must maintain polynomially many pools of size $`s\le n^{1-\delta}`$ for fixed $`\delta\gt0`$ still fails. Here impose the pool condition on **all** selected surviving origins, independent of their total price, and require only some clique in the originating graph. No claim that the forced word necessarily contains a clique at arbitrary price is needed.

Indeed keep the same physical filling. On an inverse-polynomial successful event satisfying (21)–(22), with probability at least half the event's mass, the selected $J$ contains at most a fixed number $j$ of host edges. Every host edge of $J$ must be a deletion. For any fixed $`j+1`$ specified host edges the chance all occur in a uniform matching of $g$ edges is zero for intersecting edges and otherwise at most

```math
\left(g\big/\binom{n-2j}{2}\right)^{j+1}.
```

Expose specified positions in an ordered matching and union over their indices. Choose $j$ a sufficiently large constant for the polynomial menu size and the inverse success exponent. A union bound over one fixed $`(j+1)`$-subset of each large menu intersection proves the assertion.

On such a lift choose $j$ of the missing edges including all those in $J$ to remain low. Restore the other $`g-j`$ by one random zero each. Put $j$ additional marks at the selected high group $c$ instead of using outside fillers. The chance of preserving the proof is at least $`N^{-2C}`$ by (21) and the **top** bound in (22), since $`j\le g`$. No other high, dummy or reserve group is touched.

For the upper bound union over the $`\binom gj`$ index choices and the $r$ possibilities for $c$. For each fixed choice first perform the restorations, then sample the $j$ extra zeros at $c$ if its group is now above threshold. The operation after restoration depends only on the presented upper word. It preserves the conditional independence in (6), even though we only count compatible origins for success. This gives, with $J_0$ bounding expected pool count in these experiments,

```math
\rho N^{-2C}/2\le r\binom gj J_0\,\pi_{g-j}(s).
\qquad (27)
```

The right side is smaller than any inverse polynomial at polynomial $`J_0`$. This also tests the supervisor's (3) by taking its bounded exception menu and the corresponding bounds in (21)–(22). In contrast, the decision (11) has all penalties zero and meets (25) with probability one on compatible choices. The additional witness requirement is material.

[Finite product and concentration tests](product.py)
