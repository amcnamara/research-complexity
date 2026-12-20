# Predicting a polynomial response from a uniform set of pins

SYNTH · `j20-synth-restrict` · 20 December 2026 · start `2c55d49eb` · for DEPEND `j20-depend-odd`

**Result.** A tight sum of squared mixed differences at the actual word suffices for the remainder hypothesis of [the aggregate theorem (1)](j20-depend-odd-aggregate.md) `78cfac8db`. This permits dense signed interactions of full linear flattening rank. No independence of the word is required. Detection of each individual maximal monomial does not suffice, even with smooth neighborhoods on a set of probability above seven eighths.

## A condition on simultaneous differences

Use $r$ disjoint blocks of fixed size $d$. All unmatched letters $z$ are visible. Choose a uniform free set of $m$ blocks independently of the word, then a uniform index $i$ in it. Reveal all blocks outside that set. The target for each possible letter $t$ is

```math
 f=f_{z,i,t}(x_{-i})=B_z(t,x_{-i})-B_z(0,x_{-i}).
```

For each subset $U$ of the other blocks write $`c_U(x_U)`$ for the part of $f$ involving exactly those blocks, using the expansion anchored at zero. Explicitly it is the alternating sum of $f$ evaluated with blocks outside each subset of $U$ set to zero, leaving just the selected blocks at their original values. Thus $`f=\sum_U c_U`$. A polynomial of degree at most $d$ in bits for $B_z$ needs only $`|U|\le d-1`$. These are functions of the indicated letters and known parameters, with no access to free letters.

Define, at the full word for analysis,

```math
 D_S f=\sum_{U\supseteq S}c_U,\qquad
 E(f)=\sum_{S\ne\varnothing}(D_S f)^2.
```

Equivalently $D_S$ is the product of identity minus reset-to-zero on the blocks of $S$. Assume $`E(f)`$ is tight under the true word and a uniform query $i$, for each $t$. This can also be imposed after subtracting any term already predictable from pins.

**Finite bound.** Set $`p=2(m-1)/(r-1)\le1/2`$, $`q=1-p`$, for $`m\ge2`$. There is a deterministic predictor from the available pins with, for every $`A\gt0`$,

```math
 \mathbb E\min(1,|\widehat f-f|)
 \le \Pr(E(f)\gt A)+\sqrt{6pA/q}. \qquad (1)
```

For $m=1$ use the exact value. The bound works uniformly along all $`m=o(r)`$ sequences, by first bounding the tail and then using $`p\to0`$. Sum over the finitely many letters to control their maximum. Averaging over a uniform query is exactly averaging the loss across all free blocks, so Markov also gives vanishing fraction of poorly estimated rows with high probability. No maximum error over all free sites is asserted. Conditioning the true law on pins and drawing a fresh conditional word leaves the same guarantee, by the tower property.

### From independent deletion to the actual pins

First retain each other block independently with probability $q$, with indicator $R_j$. Form the inverse-inclusion estimator

```math
 Z=\sum_U c_U \prod_{j\in U}(R_j/q).
```

Only terms entirely retained are used. At a fixed word and query, $`R_j/q-1`$ are independent centered variables with variance $`p/q`$. Expanding in their products gives

```math
 \mathbb E(Z-f)^2
 =\sum_{S\ne\varnothing}(p/q)^{|S|}(D_S f)^2
 \le (p/q) E(f). \qquad (2)
```

Now condition the independent deletion count $L$ to satisfy $`L\ge m-1`$. This event has probability at least $`1/6`$. Indeed $`a=\mathbb E L=2(m-1)\ge2`$ and Cauchy–Schwarz gives $`(a/2)^2\le (a^2+a)\Pr(L\ge a/2)`$.

Conditional on $i$, the actual other free blocks form a uniform set of size $`m-1`$. Draw the conditioned count and extend this set by deleting a further $`L-m+1`$ uniformly chosen **visible** blocks. The resulting deletion set has the independent law conditioned on the count event. Evaluate $Z$ using the original $q$. Average over this auxiliary count and extension to define $`\widehat f`$ deterministically. All required values are visible, and the count distribution and extension weights are known. At fixed full word and index, Jensen followed by conditioning costs at most six times (2) for the squared error averaged over the actual free set. Apply this on $`E(f)\le A`$, charging at most one elsewhere. This proves (1) even if the energy has no bounded expectation. The formula is an existence test for the aggregate argument, with no claim of training from samples.

### Independent thinning as a sufficient test

An alternative condition is tightness of the **change** in $f$ under independent resets to zero at each of $`h=d-1`$ distinct fixed interior deletion rates, with randomness over the word, index and deletions. At a given word let $Q$ be that change as a polynomial in deletion indicators. It has no constant term and degree at most $h$. By the hypercontractive step of [the thinning calculation](../information-dec20/i20-synth-thinning.md#independent-moves) `4321fa4d8`, a sufficiently small conditional tail beyond $M$ bounds the second moment at that rate by $`2M^2`$. For any fixed small exceptional probability choose $M$ so this holds at all nodes outside the exceptional set of words and indices, by Markov and the finite union bound.

At deletion rate $u$, the vector of coefficients of centered indicator products of size $a$ is a polynomial in $u$ of degree at most $`h-a`$. Its squared Euclidean norm times $`[u(1-u)]^a`$ is at most the second moment. For $`a\ge1`$ interpolate that vector to zero from the $h$ nodes. There its entries are exactly $`(-1)^a D_S f`$. Thus $`E(f)=O(M^2)`$ on the retained event, proving tightness. This uses auxiliary independent changes. Tightness at endpoints sampled jointly from their true conditional distribution does not imply this hypothesis.

## Dense interactions beyond few aggregates

For fixed odd $`d\ge3`$ split $`r=d l`$ blocks into $d$ groups of $l$ blocks. Write $`x^{(j)}`$ for the vector of first bits in group $j$. Use the multilinear score

```math
 H=\theta\sum_{i=1}^r\prod_{a=1}^d x_{ia}
     + T(x^{(1)},\ldots,x^{(d)})
```

with fixed $`\theta\ne0`$. Suppose the supremum of the absolute contraction of the $d$-linear tensor $T$ on unit Euclidean vectors is at most $`C l^{-(d-2)/2}`$. Each designated block has full coefficient $`\theta`$ because the tensor uses at most one bit per block. We take $B=H$ and no aggregate.

Fix a query group. The vector of partials in its first bits from the tensor has norm at most $`C l^{-(d-2)/2}l^{(d-1)/2}=C\sqrt l`$, uniformly over every word. Thus the mean absolute singleton log odds is bounded even pointwise by Cauchy–Schwarz and the bounded local terms.

The tensor contribution to $f$ is the corresponding partial multiplied by the query letter's first bit. For a reset set of size $a$ only distinct groups other than the query group can contribute. Fix these groups and their indices. Reset differences insert the selected coordinate vectors multiplied by their actual bits into those $a$ arguments of the tensor. The vector across the $l$ possible queries therefore has squared norm at most

```math
 C^2 l^{-(d-2)}l^{d-1-a}=C^2 l^{1-a}.
```

There are $`l^a`$ choices and only a constant number of group subsets. Hence $`\sum_i E(f_{i,t})=O_d(C^2r)`$ for every word. The local term has no effect on this energy. In (1) one may directly apply (2) and Jensen for mean capped error $`O_d(C\sqrt{m/r})`$.

**Existence and rank.** Take independent fair signs for the tensor entries times $`l^{-(d-1)/2}`$. For the unscaled tensor each fixed unit product query has variance one and two-sided tail at level $u$ at most $`2e^{-u^2/2}`$ by the sign moment generating function. A $`1/(2d)`$-net on each sphere has size at most $`(1+4d)^l`$. Replacing the arguments successively costs at most half the supremum by multilinearity. Thus with probability tending to one the unscaled supremum is $`O_d(\sqrt l)`$, giving the required condition. Apply the same argument on the two spheres of dimensions $l$ and $`l^{d-1}`$ for the first-mode flattening. After scaling its operator norm is $`O(1)`$ with high probability.

Consider the $d$-bit coefficients with one first bit per group. Any representation solely by $`k=o(r)`$ weighted aggregates as in `78cfac8db` gives this flattening rank at most $k$. Indeed a term involving $d$ distinct blocks must use $d$ weight-one factors. A higher-weight factor uses multiple bits within a single block, and any repetition would leave too few distinct blocks. Therefore each first-mode column lies in the span of the first-group restrictions of the weight-one measurement rows. Local terms contribute nothing.

Even adding arbitrary terms involving only $`O(r)`$ distinct cross-group tuples cannot fix this rank bound. Discard the affected columns, at most $`O(l)`$ in number. The remaining matrix has squared Frobenius norm $`(1-o(1))l`$ by its entry magnitudes and still has bounded operator norm. Its rank is $`\Omega(l)`$. This also excludes a bounded-mean neighbor count after discarding high-degree vertices if needed, as detailed below.

For a remainder on a graph of total degree $`O(r)`$ with arbitrary tables on cliques, delete first-group rows of degree greater than a sufficiently large fixed constant. At least half the rows survive. Each surviving row meets only boundedly many cross-group tuples. Discard their affected columns and apply the same Frobenius calculation on these rows, retaining $`\Omega(l)`$ rank. Thus the energy test covers examples outside both earlier simple sufficient descriptions.

## What a smooth neighborhood cannot supply

[Chandrasekaran and Klivans v1, Definition 4.2 and Lemma 4.3](https://arxiv.org/pdf/2411.11174v1#page=12) use probability at least $`7/8`$ of a word whose log score differs by at most $C$ from every word in the Hamming ball of the interaction order. For sign variables they lower-bound the probability that a polynomial reaches the magnitude of one given maximal coefficient by $`2^{-(d+1)}e^{-2C}`$ at degree $d$. A true mean bound alone need not even supply that simultaneous neighborhood, for instance a field of magnitude $n$ on one site and bounded fields elsewhere. More importantly, even the neighborhood assumption does not bound the squared sum of mixed differences or imply pin prediction.

Take odd $`d\ge5`$, even $r$, and the [even count score](j20-depend.md) `4b31116fe` on just the first bits, with independent local parity potentials added. Put

```math
 J=\sum_{i=1}^r x_{i1}-r/2,\qquad
 H=-cJ^4+\theta\sum_i\prod_{a=1}^d (2x_{ia}-1),
 \qquad c\gt0,\quad \theta\ne0 .
```

The sum over the other letters of a block at fixed first bit is the same for either bit. Thus $`\Pr(J=j)\le e^{-cj^4}`$ by binomial maximality, and $`\Pr(J=0)\ge1/\sum_{j\in\mathbb Z}e^{-cj^4}`$. This gives bounded mean absolute log odds and a fixed smoothness constant by restricting to $`|J|\le L`$ for a sufficiently large constant $L$. All designated full coefficients equal $`2^d\theta`$.

Try to predict the whole remainder $B=H$ by fixing $t$ to be the letter with first bit one and all others zero. The target odds are a constant plus $`c(u^4-(u+1)^4)`$, with $`u=J-x_{i1}`$. Fix the mask and query with $`m\ge2`$. Pair each word at $J=0$ with the word obtained by flipping the first bit of one fixed other free block. The partners are distinct, outside the central slice, and have the same pins. Each has probability at least $`e^{-c-2|\theta|}`$ times the starting probability. The two odds differ by at least $2c$ since $`(v+1)^4-2v^4+(v-1)^4=12v^2+2`$. Hence every predictor has expected capped error at least

```math
 \Pr(J=0)e^{-c-2|\theta|}\min(1,2c).
```

This holds on every such mask, even when almost all blocks are pinned. In particular the full log odds remain tight under true conditional redraw by stationarity, while accurate prediction from the pins fails. The aggregate theorem still handles this law by placing the quartic in **one** aggregate and keeping only local terms in $B$.

## Status

DEPEND was testing simultaneous spread and low-dimensional comparisons on random sections. It accepted the energy condition for its pin-predictability hypothesis and keeps the unrestricted argument separate. No claim that arbitrary odd-order laws satisfy the condition, and no independent mixture lower bound here. A sufficient decomposition for every law would change this scope.

Run `python3.13 -B metrics/information-dec20b/j20-synth-restrict.py` for [696 exact pin tests and 27,272 paired odds checks](j20-synth-restrict.py). [Lean](j20-synth-restrict.lean) proves the centered inclusion moments, conditioning floor and quartic comparison in Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` under `lean --trust=0 -DwarningAsError=true` using only `propext`, `Classical.choice` and `Quot.sound`. Full probability and tensor arguments are by hand. Independent verification and priority remain open.
