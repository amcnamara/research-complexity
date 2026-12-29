# When a different assignment of the bits changes the cost

Use [the two-level masking construction](redesign.md) and [the new laws](law.md). All lower statements here are about specified representations. The upper transfers allow the decoder to discard every auxiliary value.

## How many masks does the parity identity use?

The price $`2^{d+1}-1`$ for independent coordinate masks for all binary polynomials of degree at most $d$ is exact, when the dimension and balance permit the construction. In this assertion a mask retains a fixed proper subset and sets the rest to zero. The output is the XOR of the resulting evaluations. No restriction is placed on how the retention sets are found.

Indeed cancel repetitions and add the full subset. On input all ones the sum of evaluations is now zero modulo two for every monomial of degree at most $d$. Any nonempty family of distinct sets with this property has at least $`2^{d+1}`$ members. At degree zero its size is positive and even. Otherwise split at a coordinate on which two members differ. The part containing this coordinate annihilates every monomial of degree at most $d-1$ in the other variables, by including that coordinate in the test. The other part does too by subtraction. Induction doubles the bound. This is the elementary dual-distance argument for binary Reed–Muller codes, compare [Abbe, Shpilka and Ye, Table I](https://arxiv.org/pdf/2002.03317#page=6). It does not prove optimality of a list designed for just one fixed function, or of the $2d$ site allowance for arbitrary paired labels.

In particular one may still try the original regrouping into $2r$ classes for a term on $r$ sites. Use all $`\binom{2r}{r}`$ unions of $r$ classes. Each term lies in one and, when the list of terms is available, can be assigned uniquely. This includes $r=4$ with 70 unions. If $r$ grows, a naive enumeration of the terms themselves can lose every fixed exponent. The $`2^{r+1}-1`$ kernel evaluations in [the redesign](redesign.md#reproducing-a-bit-without-knowing-its-interactions) need only an evaluator for the function. Four sites give 31 evaluations. Increasing $r$ beyond $`\ell`$ already exceeds the linear score-length budget for a universal list of this kind.

## A lower cost for the actual tree products, even with arbitrary local functions

Suppose each output used by the decoder comes from some balanced physical cut with **one possible record on positives**. Use the full records defined in [the information calculation](records.md#physical-observation), allowing the same omissions. Suppose the decision on the two supports is affine over the binary field in these output bits. This includes XOR of the count parities. The coefficients may even depend on the fixed unmarked input. For every sufficiently large available dyadic scale $q$ in the layout, the number of **distinct marked partitions** needed is at least

```math
                              2^{\Omega(q)}.                           \qquad (9)
```

Thus some fixed positive power of $P$ is required at the largest scale. There is no bound on the number of outputs using each partition or the degree of their local functions. Simply reassigning terms to different gates, changing the order of the two options, or supplying a different monotone description of the same outputs cannot bypass (9) at these records. For this argument take polynomially many implemented outputs or use no omissions, so the simultaneous reply bound applies.

For each fixed dense side of a cut, a random tree attempt at scale $q$ misses the opportunity to put a whole pair inside that side with probability $`\exp(-\Omega(q))`$. To see this, sample the ordered pair at **every** block before the stationary walk, whether visited or not. The fraction of blocks where the pair lies in the side is bounded below by a positive constant except with exponentially small probability in $P$, by independence and the qualifying-block estimate. The walk avoids this set with probability $`\exp(-\Omega(q))`$ by the visit estimate. Revisited blocks use the same pair.

For fewer than $`2^{\delta q}`$ partitions at small fixed $`\delta\gt0`$, a union bound covers **both sides** of every one. The distinct-block and earlier-collision bounds of the [sampling proof](law.md#sampling-a-layout) leave a fixed positive success probability per attempt, even after all earlier choices. Hence some layout after modal conditioning has at least **two** such retained trees, with omitted replies constant on every label word. Indeed the probability before modal conditioning of fewer than two successes is at most $`\exp(-\Omega(P2^{-q}))`$, and the modal conditioning loses at most a polynomial factor.

Hold the second tree at all ones and leave all labels of the first tree free. Fix all other labels. Every side of every cut has the same local input as on **some positive**. It misses both alternatives of a label of the second tree, whose product can be toggled from one to zero to correct the sign. As a result its local computation with the fixed positive records gives precisely its prescribed outgoing records. Apply this separately to the two sides, which may use different positive completions. Their predictions agree at every crossing. Deterministic gate induction proves they are the actual records everywhere on the first tree's cube. This step is why constancy only on positives is sufficient.

Now each bit is a function just of data on its output side, so omits an entire label of the first tree. Its sum modulo two over that cube is zero by pairing the two settings of the missing label. The claimed affine output therefore sums to zero, while the required sign bit is the full product or its complement, whose sum is one. This proves (9). The tree construction and [the masks](redesign.md#checking-the-two-installations) have $`2^{O(q_{\max})}`$ placements on the legal labels. In this sense the exponential dependence is necessary for affine readout on these growing supports.

## Defeating a degree-only interpretation

A nonlinear decoder can beat the preceding parity-list price. Here are two mechanisms, both on the full off-law accounting of (7). In (8) one can replace $p$ by **any** sum of positive bits with integer weights totaling at most $K$, provided on legal inputs its integer value determines the required bit by one fixed table. The same proof works, with the last radix $K+1$. No arbitrary table needs to be implemented for free. The diagonal labels impose the order condition, and [the packed conversion](conflicts.md) prices its positive cuts and signed selection.

**A growing number of arbitrarily large products.** Suppose the legal answer is the parity of a part obtained with $`K_0`$ local masks and up to $j$ additional products of positive label literals. They may have arbitrary lengths, locations and order, determined by unmarked data. Use the six unions of two classes to assign each **label pair** of the long products to a union containing it. For each product and each union emit one bit saying all its assigned literals are true, with empty conjunction true. Use the appropriate local rail even if the literal is reversed. Force one designated output to zero for a padded absent term. These tests use only the unmarked conditions in both polarities and local marks. On a legal word the sum of the six tests is six exactly for a true product. The order of the factors is immaterial. The same procedure works for any fixed number of local tests per long product.

Let $p_0$ be the earlier mask sum, $s_i$ these six-bit totals, and take

```math
              p=p_0+(K_0+1)\sum_{i=0}^{j-1}7^i s_i,\qquad
              K=(K_0+1)7^j-1.                                        \qquad (10)
```

Each power is a fan-out weight. The table recovers all the digits and hence the answer. There are just $`K_0+6j`$ local outputs before repetition, with constant crossing records. The legal polynomial may now have **linear degree**, with $`\Theta(\ell)`$ additional products on $`\Theta(P/\ell)`$ sites apiece, or a single linear-size term among them. More generally a fixed decoder of these digits and the smaller mask sum suffices. Unmarked data needed for any extra choice at the decoder would have to be encoded too. The layout and positive full-band computation are still required. For serial permission paths the same positive relation calculation works at all lengths.

For a direct physical example use the data block graph of [the law](law.md#installation), partition a spanning tree into connected pieces of size between $r$ and $`(\Delta+1)r`$ by the same trimming rule, using the block graph degree bound $`\Delta`$ in place of three. Select $`r=\Theta(P/\ell)`$ for order $`\ell`$ pieces with as small a leading constant as needed. Take arbitrary rooted spanning trees of these pieces with the same two permission choices and contour computation. One can instead trim a connected subtree of small fixed linear size up to a bounded factor, then partition the remaining connected tree into further pieces. A single spanning tree also gives one linear term. Unmarked syntax can admit **all** legal forests with at most $j$ trees by counting roots. No assertion about the sampling estimate for the other laws is needed in this example.

**A bounded number of possible records per independent placement.** When legal products come from a catalogue of $r$ fixed lists of required raw one rails, activate an entry by any unmarked bit computed on the band. Put all unmarked data on the output side of a bisection. AND the required raw rails on the other side locally and send that one bit. Combine it with the remaining rails and the activation bit. Different entries can use arbitrary different bisections. The parity count now has $K=r$ even at unbounded term lengths. Multiple active terms can overlap. No term may require an unpriced computation of its remote list from the unmarked data. More generally a bounded list of remote options per output costs that many messages, one per option. Local reordering and choice on the unmarked side are free of communication and charged as gates. This example uses bounded log range, unlike the single-record assumption of (9).

These two mechanisms explain why neither the maximum arity nor the price of reproducing every product separately can be charged to general score orders. The first failure of (9) for (10) is the affine final combination. With an actual crossing bit the constancy step itself can fail.

## Actual gates and saving at growing parameters

Fix any balance fraction strictly below one half for the counterexamples. The masks give half up to $o(P)$ marks, with no assertion of exact equality when rounding would matter. In the lower tests literal bisections are allowed whenever they exist.

* For a bank with $`T=O(P)`$, use $`K=o(P)`$ in (7) or (10). The full gate bound including unrestricted count tables and fusion is

```math
             2s+O\big((K+1)P^4+P^{7/2}+(T+K+1)^2\big).
```

  All-order admissibility at the literal cap holds for $`s=o(P^8)`$, or with room for the explicit copying and lower order terms. If $`s=P^8`$ there is no automatic slack. More generally use $`s=o(P^a)`$ at any fixed $`a\ge5`$. The extra term at degree five is little-oh because $K=o(P)$. For smaller degrees compare with the displayed sum, without rounding a leading constant away.
* With $`m_0=\Theta(P/\ell)`$ regional indices the NOT count is at most $`\lceil\log_2(m_0+2R+O(K+1))\rceil`$. Thus if $`R=O(P/g)`$ for **any** $`1\ll g\le\ell`$, $`K=O(P/g)`$ preserves $`\ell-\log_2 g+O(1)`$. For (10) with $`K_0=2^b-1`$ this allows

```math
            b+j\log_2 7\le\ell-\log_2 g+O(1).
```

  In particular the right side is $`\ell-L/2+O(1)`$ or $`\ell-L+O(1)`$ at the two upper targets. Take $b=d+1$ for blocks, $b=2d+1$ for arbitrary pairs, or use the span condition directly. For example $`b\le\ell/4`$ and $`j\le\ell/(4\log_2 7)`$ leave room for both. At any $`K=o(P)`$ and $`R=o(P)`$ one still preserves a diverging saving of at least $`\log_2(P/(m_0+R+K+1))-O(1)`$. This includes smaller scales such as $`\log_2 L`$. A subsequence hypothesis gives only that subsequence.
* For a raw signed decision of size $`s_0`$ and $k$ NOTs, first extract [the actual comparisons](conflicts.md#the-actual-signed-source). The resulting joint bound in (7) starts with $`4\cdot2^k(s_0+O(1))`$. This pays for the real duplication across words, even with all gates within a cone shared. In particular $`s_0=O(P^7)`$ with $`2^k=o(P)`$ suffices at eight. At $`s_0=P^8`$ the same hypothesis only gives degree nine here. If a joint bank already exists at lower price use that price. For an individual old comparison, masking adds only $`O(P^4)`$ gates on its own cut. The resulting bank generally has a different score difference and need not be the actual comparison bank of any signed source.
* Apply this to [the reviewed width seven decision](../l3-review-windows/review.md#application-with-the-graph-fixed). Its $`O(P^6)`$ gates and $`k\le\lceil\ell\rceil-17`$ give a **concrete full circuit** by this path at $`O(P^7)`$ gates with constant records on the new laws for each producer, including after the off-law masking. There is no growing NOT improvement in this example. The width eight control on $`2^{j-1}\lt v\le(75/128)2^j`$ has $`O(P^7)`$ original gates and $`k\le\lceil\ell\rceil-18`$. Multiplication by a linear number of comparison words there gives $`O(P^8)`$, with no automatic literal-cap conclusion for the transformed circuit. The original circuit itself retains its reviewed guarantee.

No small-conflict bank was assumed proved by applying (7). The implication is a limitation on attempts to rule one out using these laws. In particular a rule excluding even a weaker unbounded improvement on all separately masked banks at eight would also exclude it on arbitrary old $`o(P^8)`$ banks and on arbitrary signed $`O(P^7)`$ sources at that saving, if the mask allowance above is respected. It would need a new argument going beyond individual communication on the supports.
