# Sharp limit of the pair argument

[The graph bound](pairs.md) finds many disjoint pairs. One bit per pair intercepts all variation when prescribed outside controls are fixed and the answers are known. How far can this fact take a counting argument if one also keeps the order of the intercepts?

## A relaxation

In each block allow $`o(B)`$ specified raw positions to be read directly and partition the remaining positions into a **fixed ordered matching**. Supply $Q$ arbitrary Boolean answers on all the data. At each pair read just one bit, a function of the pair, the directly read positions, the answers and the earlier readings. All computation of these functions and subsequent processing of the readings is free in this relaxation. Require the full local projection indices or absence on every input as well as the decision. Only the final local lists count toward the $`d=o(N)`$ observations. We will only use local queries to produce each local list.

The optimal answer count here is

```math
\Theta(T\log\log n).
\qquad (8)
```

The lower bound is immediate from [the slice argument (7)](pairs.md#making-one-endpoint-fully-variable). In this model all but $`o(N)`$ rows already form pairs, there are no outside control requirements and the background can be zero. For the selected $P$ pairs give their readings and all answers. The readings on other pairs are determined inductively since their inputs are fixed. The same applies to an interleaving across blocks. The circuit proof only requires a common cut for each subcollection of the successful pairs. We make no assertion that every original circuit literally has one distinct reading per pair. In the example here every subcollection has that same cut property, even with a fixed matching throughout and one causal reading per pair.

We prove the upper bound for **any** nonempty catalog $`\mathcal A\subseteq\{0,1\}^B`$ of log size at most $`h_0=C n^2\log n`$ with constant $C$. This includes each local projection by counting ordered lists of $s$ gates with two references and an output. Work in one block. For words outside the catalog report absence using one query. Until the last step suppose that the true word $x$ is in the catalog.

## Direct positions and pair order

Take $`b=\lceil B/\log n\rceil`$ direct positions so that words agreeing there differ in at most $`R=\lceil 4 h_0\log n\rceil`$ coordinates. A random sample without replacement misses the difference of any more distant pair with probability at most $`\exp(-bR/B)`$. Take a union bound over at most $`2^{2h_0}`$ pairs.

Randomly order the remaining positions and read them in consecutive pairs until between $b$ and $`b+1`$ remain. Those last positions are also read directly, but do not use them for prediction. At each step consider the uniform law on the words agreeing with $x$ at the first direct sample and all **previously decoded pairs**. The true word always belongs to this set. For each remaining position define the prediction as its majority bit with fixed tie rule, and call it uncertain if its minority probability is at least $`\tau=n^{-1/4}`$.

At every history the number of uncertain positions among all remaining ones is at most $`R/\tau`$. Indeed the sum of their mismatch probabilities against the fixed true word over all remaining coordinates is at most $R$, since the initial cell has diameter at most $R$. Each uncertain position contributes at least $`\tau`$.

For fixed $x$, expose the order one pair at a time, using the true prefix. The conditional probability of an uncertain pair, meaning both positions uncertain, is at most

```math
\left(\frac{R}{\tau b}\right)^2
=O(n^{-7/2}\log^4 n).
```

The estimate holds because the still unexposed positions are uniformly ordered. It is essential that the unused direct tail is ignored. For $`J=\lceil C_1 n^2\rceil`$ the probability of at least $J$ such pairs for this word is at most

```math
\binom{B}{J}\left(\frac{R}{\tau b}\right)^{2J}
\le \left(\frac{eB}{J}\left(\frac{R}{\tau b}\right)^2\right)^J
\le n^{-J}
```

eventually, by multiplying conditional bounds on any prescribed steps. For $`C_1\gt C+1`$ a union bound over $x$ gives one fixed order with fewer than $J$ uncertain pairs on **every** true word.

## One answer to the pair and a short record of mistakes

At an uncertain pair report its first raw bit. Give the other bit in an advice stream of $J$ bits, in encounter order and padded with zeros.

At every other pair report a **single OR** of disagreement with the two predictions. The signs are computed from the earlier decoded history. On reporting zero the decoder knows both values. Number the one reports in order. Each such report means an actual mistake in at least one prediction. The conditional fraction of candidates having the actual pair is then at most $`1/2`$. The product of all actual pair fractions is at least $`2^{-h_0}`$, by telescoping candidate counts. Thus at most $`\lfloor h_0\rfloor`$ one reports occur.

At least one position in each of these pairs has minority probability below $`\tau`$. If the other position is uncertain, normally interpret the one report as a mistake on the uncertain position alone. All exceptions, including every one report when neither position is uncertain, involve a mistake on a position of minority probability below $`\tau`$. Such a step has actual pair fraction below $`\tau`$. The same telescoping bound shows there are at most

```math
K=\left\lceil\frac{h_0}{\log_2(1/\tau)}\right\rceil=O(n^2)
```

exceptions. Give their indices **among one reports**, together with the two actual bits there. This needs at most

```math
\left\lceil\log_2\sum_{i=0}^{K}\binom{\lfloor h_0\rfloor}{i}4^i\right\rceil
=O(n^2\log\log n)
```

bits, by the binomial upper bound and $`h_0/K=O(\log n)`$. Indexing exceptions among all $B$ positions would lose the improvement.

Each advice bit is an arbitrary Boolean function of the block, so one local query can give it. The encoder can form the entire record using the true prefix. The decoder recovers the prefix successively with the record, so its choice of pair function agrees at every step. The directly read tail completes the word. The free processor can now form its fixed projection code. On the absence flag bypass the decoding and give the reserved failure symbol. This gives the required local list everywhere, with total width $`O(Lh_0)=o(N)`$. The exact decision is determined by these lists. One can even reserve a separate global query for the decision if unbounded arity is allowed. All local advice queries have arity $B$ and can be simultaneous. This proves (8).

The gap in this upper bound as an implementation is specific. Computing the conditional majorities and applying the advice as the history changes, forming the projection codes and decoding the final decision were free. Their ordinary gates cannot be omitted from the hybrid model. The relaxation shows that **the one-bit intercept and its causal order alone** cannot force $`\Omega(H)`$ answers, even when projection recovery on the full product is required.
