# When the threshold reads internal gates

The [raw test argument](proof.md) does not directly handle a threshold of arbitrary positive signals. A **port** is one Boolean input to the comparison. It can depend on all raw inputs, and its function can be chosen after seeing the entire substituted circuit. Here what matters is how many raw bits suffice to certify a port's value.

## Statement

Keep the exact single-bit model in [the first statement](statement.md). Allow two kinds of tests in the same grid or the same parallel computation.

* A signed real affine comparison on raw bits.
* A threshold with **nonnegative** real weights on any finite set of increasing ports. Ties count as one. For $`b=0,1`$ let $`d_b`$ be the largest, over **all** ports of the second kind and all their inputs giving $b$, of the minimum number of raw coordinates whose values force the answer $b$ at that port. Round each maximum up to at least one.

Each port may be a different internal wire or an arbitrary new function. For the obstruction the tests get even these functions free. Charge positive gates in the masks, branches and output, including those same functions if used there, once jointly. In a standard circuit or an actual reduction to majority all gates, including the ports and comparisons, must be paid for.

Fix $`0\lt\delta\le1`$ and $`C\ge1`$. Impose the following condition on an offered computation on $N$ raw inputs,

```math
d_0 d_1\le C(N+1)^{1-\delta}.
```

**Claim.** The universal polynomial existence of corrected cells even with these choices is equivalent to polynomial positive deletion. The same holds for polynomial size positive outer circuits with parallel total increasing signals, each selecting between two positive branches by such a test. For this version charge one unit per signal in addition to the joint binary gates. An arbitrary positive circuit is included. Under the [separate price premise](price-statement.md), the near-quadratic lower bound holds in both models with this extension. Use the padded source specified below for the assertion about lists.

The two maxima are taken separately over the whole computation. A product bound for each individual port with no bound on the product of the two maxima is a different hypothesis.

## Choosing a split after seeing all the random choices

Take $n$ independent blocks, each with $a$ rows and $b$ columns. These letters denote block dimensions in this note. Decode each by OR of row ANDs. Use the [single variable position construction](price.md#a-single-variable-position-per-block). Choose a uniform independent row and column per block. Their intersection carries the original bit. The rest of the row is one and the rest of the column zero. Fill all other positions by zero at the lower representation and by one at the upper representation. Thus the lower image of the all-one word consists of the selected rows and the upper image of the all-zero word misses only the selected columns. Both representations decode to the original input.

For one test of the second kind build a binary tree fixing some of the original bits, with no repetition along a path. Use the lower representation on fixed blocks in **both** trials. This fixes every raw bit of those blocks. On the remaining blocks try the lower and upper representations. If the maximum lower score is at most the minimum upper score, stop. One trial makes the comparison constant throughout this face, as in [the freezing argument](proof.md#3-freezing-a-test-between-the-two-representations). Otherwise split on any remaining bit and recurse on both answers. At a fully fixed input the scores agree.

Let $H$ be the **minimum possible maximum depth**, given all the row and column choices. Put $`\rho=2(d_0/a+d_1/b)`$. For every integer $`h\ge0`$,

```math
\Pr[H\ge h]\le \rho^h .
\qquad (21)
```

This bound holds starting with any restriction of whole blocks to constants, sampling independently in the rest. Certificates of both kinds remain available under a restriction. Extend an input to the fixed values, obtain its certificate, then erase the fixed coordinates.

**Proof by induction on $h$.** Height zero has the trivial bound. At the start of a subproblem drop constant ports, absorbing them into the cutoff, and ignore zero weights. Let $W$ be the sum of remaining weights. If $W=0$ or no blocks remain, no split is needed. For each remaining port take zero and one certificates at all zeros and all ones respectively of the remaining inputs. Make these choices before sampling the remaining rows and columns.

A zero-certificate coordinate has a **hit** if its row is selected. A one-certificate coordinate has a hit if its column is selected. The first event has probability $`1/a`$ and the second $`1/b`$. For each port, a one at the maximum lower word requires at least one hit in its zero certificate. A zero at the minimum upper word requires at least one hit in its one certificate. Since all ports are increasing and all weights nonnegative, those two words attain the respective extrema of the score. If the stopping condition fails then

```math
\sum_j w_j\big(g_j(\mathrm{lower}(\mathbf1))
                   +1-g_j(\mathrm{upper}(\mathbf0))\big)\gt W,
```

where $`g_j`$ is a port of weight $`w_j`$. Thus the total weight of hits, charging the port's weight for **each** such coordinate, exceeds $W$.

If $`H\ge h+1`$, the stopping condition fails and for **every** possible first split some child has minimum depth at least $h$. For a particular certificate coordinate, expose only the row and column of its block. If it hits, consider the split on that block. For each of the two children, all other choices are still independent, and the induction hypothesis applies with this block fixed. The probability of a hit together with at least one such deep child is at most the hit probability times $`2\rho^h`$. We condition only on that one block, never on the failure of the stopping condition.

On $`H\ge h+1`$ the weight of hits with a deep child is greater than $W$. Taking expectations gives

```math
W\Pr[H\ge h+1]\le W(d_0/a+d_1/b)\,2\rho^h,
```

as required. The tree may depend on all the choices. There is no assumption of independence among ports, or among tests.

For $`\rho\le1/4`$ we get

```math
\mathbb E 2^H
=1+\sum_{h\ge1}2^{h-1}\Pr[H\ge h]
\le 1+\frac{\rho}{1-2\rho}\le\frac32 .
\qquad (22)
```

Each leaf uses one frozen branch and each internal node two positive gates by [the merge argument](proof.md#4-positive-recombination-and-sharing), now with the split variable chosen separately at each node. A tree of depth $H$ has at most $`2^H`$ leaves. The expected cost for branch bound $u$ is thus at most $`(3/2)(u+2)`$. This only uses that the signal is increasing on the full cube. Its positive branches need no order.

Signed **raw** tests can coexist with these port tests. For $`a,b\ge32`$, the [weight argument](proof.md#2-keeping-the-cost-of-conditioning-small) is unchanged, since the expected absolute mass in the chosen row plus column is $`(1/a+1/b)W_i\le W_i/16`$. At each position the lower map is bounded by its row indicator and the upper map dominates the indicator of being outside the column. These are exactly the requirements in (7). Thus with the same common choices we may use the cost bound $`2(u+2)`$ for either kind of test. Linearity of expectation proves (1) with these rectangular blocks whenever $`a,b\ge32`$ and $`\rho\le1/4`$.

## Choosing the aspect ratio after seeing the circuit

The larger of the two certificate bounds might be on either side. Choosing a single aspect ratio in advance could lose the product bound. Instead use $`L=2^v`$ and give **each** original variable $`v+1`$ disjoint rectangular arrays of area $L$, one for each row count $`2^j`$, $`0\le j\le v`$. Replace this variable by the OR of the $`v+1`$ rectangular decoders, feeding the result to all its old consumers. Use only one copy of the given source. The resulting source on $`N=n(v+1)L`$ raw inputs has size at most $`s+n((v+1)L-1)`$, with unchanged NOT count.

Now inspect the offered computation on all $N$ inputs. Suppose $`L\ge2048 d_0d_1`$. Take the smallest power of two $`a\ge32 d_0`$. Then $`a\lt64d_0`$ and $`b=L/a\ge32d_1`$. Set every array of every other shape to zero. This one restriction works for **all** tests, the output restricts to the rectangular substitution, and neither certificate bound increases. Both kinds of tests and total monotonicity survive. Thus (1) applies. If using a corrected grid, first form the parallel signals on the entire input as in [the cell proof](proof.md#5-corrected-cells-give-the-parallel-signals), then restrict. Even ordered corrections can first be [moved into the masks](normalize.md).

For the universal claim discard unused original inputs so $`1\le n\le s+1`$, handling constants directly. Choose $v$ so $L$ is the first power of two at least $`(s+2)^{2/\delta}`$. The input count and source size are polynomial in $`s+1`$ and

```math
\frac{C(N+1)^{1-\delta}}{L}
\le C\big(2(s+1)(v+1)\big)^{1-\delta}L^{-\delta}
=o(1).
```

For all sufficiently large $s$ the shape therefore exists. Smaller $s$ have bounded positive cost by expansion on the used inputs. Under a universal polynomial hypothesis, even charging the full branch network for every signal in (1) still gives a polynomial in $`s+1`$. The converse uses one positive rewrite as both masks or as the entire computation.

In particular a parallel reduction to **total** increasing majority computations via positive encodings is covered if the encoded bits on the raw cube satisfy the product bound. Compose the positive branches with the encodings and use one unit weight per port. The signals are increasing by composition. This implication does not require the guards or encodings to be fixed across instances.

## Keeping the joint price

For the [earlier price premise](price-statement.md) let $`n=s^{o(1)}`$ and choose $L$ the first power of two at least $`s^{1-\delta/2}`$. Use the multiple shapes above, then [padding (8)](price.md#1-avoiding-every-listed-support) with $s$ pairs in each bank. Now $`N=n(v+1)L+4s=\Theta(s)`$, and the source size is $`O(s)`$. For a grid on this source choose the padding restriction to remove fewer than $`2^s`$ distinct valid correction words. For an arbitrary parallel computation use any one-hot padding restriction. Set

```math
\lambda=\sqrt{\frac{L}{2d_0d_1}}.
```

This is at least a constant times $`s^{\delta/4}`$. Choose the first power of two $`a\ge\lambda d_0`$ and put $`b=L/a`$. Then $`b\ge\lambda d_1`$. Retain this shape as before. For port comparisons $`\rho\le4/\lambda`$. For signed raw comparisons the probability of a mark in [the joint DAG proof](price.md#a-single-variable-position-per-block) is now at most

```math
\eta=2(1/a+1/b)+8n/L .
```

Indeed a position lies in the chosen row or column with probability at most $`1/a+1/b`$ and is the pivot with probability $`1/L`$. Both $`\rho,\eta`$ are at most $`s^{-\delta/4+o(1)}`$.

Suppose $`1\le q\le s^2`$. Choose $`k=\lceil8/\delta\rceil`$. By (21) and the union bound for the signed tests, the probability that **some** port test needs depth above $k$ or some signed test has more than $k$ marks is at most

```math
q\left(\rho^{k+1}+\binom n{k+1}\eta^{k+1}\right)=o(1).
```

Fix one successful choice. Use the $`2m`$ common fillings for signed tests in [the joint argument](price.md#a-small-common-set-of-constant-fillings), with $`m=\lceil(16/3)\ln(2q)\rceil`$. For the port tests use just the two endpoint fillings, with all fixed blocks at their lower representations for both. Every tree leaf specifies a set of at most $k$ fixed bits and their values. Its positive branch is available in a copy of the shared network for that face and filling. Different orders leading to the same face need no extra copies. Writing $`R=\sum_{j=0}^k2^j\binom nj`$ gives

```math
S_0(f)\le c+\big(1+(2m+2)R\big)U+2(2^k-1)q.
\qquad (23)
```

Here $c$ is the outer size and $U$ the full joint positive branch cost, including direct positive side outputs. The extra copy at the lower endpoint suffices for those outputs. The case $`q=0`$ uses just a restriction, and $`q\gt s^2`$ already pays the desired price. Thus $`c+U+q\ge s^{2-o(1)}`$. The same argument giving [(13) and (14)](price.md#3-a-near-quadratic-obstruction) gives the corresponding grid bounds, with $`nL`$ surviving raw inputs in the wire count. In particular $`nL=s^{1-\delta/2+o(1)}`$ still suffices for the conclusion about near-linear mask cost.

## Limits and verification

On a single $a$ by $b$ array the decoder itself has $`d_0=a,d_1=b`$. Every zero needs a missing bit from each row and every one a full row. As a single port it reverses the stopping inequality for every choice of row and column. For the threshold on one such port per original variable accepting only when all decode to one, following the all-ones path forces every variable to be fixed in this trial procedure. Arbitrary preprocessing can also compute the supplied guard outright. These controls concern the procedure. They give no hardness for the output, nor a conclusion for unrestricted positive maps.

[Contacts.lean](Contacts.lean) checks the counting induction and (22) given finite incidences. For integer weights take $`l=ab`$ and $`r=2(d_0 b+d_1 a)`$ in `Rare`. At height $`h+1`$ take any subset of the adverse configurations as rows. Columns specify a port with integer multiplicity, one certificate coordinate, one matching choice of row and column in its block, and one child value. There are at most $`rW`$ columns. A row has a one for each matching hit with that child deep. At least $W$ entries are one. Within one column deletion of the already specified block is injective and gives a subset of the adverse child configurations. This supplies the recursive premise with the remaining sample size divided by $l$. At height zero take the entire sample as an upper bound, and use the empty case if no adverse configurations remain. The theorem `tail` gives (21). For `charge` use the numbers of configurations of minimum depth at least $h$. With $k$ the number of blocks the bill is the sum of $`2^H-1`$ over the sample, by counting each configuration in the tails it reaches. This last identification, the circuit interpretation and the probability estimates for signed comparisons are hand arguments. The real-weight proof of (21) itself uses expectations directly.
