# Unbounded AND and OR on the graph still face a limit

**Strengthening of [the tree obstruction](tree.md).** For prefix (7), let a tree position be any constant word or a whole source word, with arbitrary repetitions. Permutations of positions preserving the seed are allowed too. At every sufficiently large length use a polynomial positive decoder with one wrapped response and the same exact OR objective. Let $`t_e`$ be the number of distinct essential source bits of the graph data bit at physical edge $e$. Each of the following two hypotheses **separately** implies

```math
rm\le (D/2+2\lceil\sqrt D\rceil+10)m+Q/4+o(Q). \qquad (9)
```

* Each edge can be an arbitrary increasing function with $`\sum_e t_e^2=o(Q\log m)`$. In particular, dependence on $`o(\sqrt{\log m})`$ raw bits per edge suffices.
* Each edge can be a conjunction or a disjunction of any subset of all source bits, or constant. The choice may differ at every edge. There is **no** support bound in this case. Even one common bit in every disjunction can make the mixed-coordinate term of (8) maximal.

The hypothesis concerns the functions realized on query data. Depth and sharing in their positive circuits are unrestricted. In both cases $`r\le D+o(D)`$ at the crossing lengths of [the length calculation](tree.md#lengths-and-scope). The positive construction for the old score uses only wires. Thus allowing all these extra operations in the graph still does not give it a guarantee for every cheap prefix.

## A graph problem extracted from K3

Take the charged set $I$ from [the proof of (8)](tree.md#how-many-words-can-use-the-trees). Here $`E=0`$ and $`|I|\le D/2+2\lceil\sqrt D\rceil+10`$. Pin those words to zero. On the remaining $`b=r-|I|`$ words, consider any one word with all others set to **arbitrary losing inputs**. Both trees have their base answers throughout this probe. Indeed any rise on the isolated word would occur with its answer one. In the upper bound defining $I$, it would still occur at any losing word of weight at least $`\lceil k/2\rceil`$, since every copy reaches its threshold there. Such a word exists by the product law in [the seed estimate](essential.md#separation-estimate). Other losing inputs leave all their copies false. This argument also works for separate positive transformations of individual words that preserve their seed answers and start below threshold, provided for each source one losing word simultaneously activates the thresholds of all its copies.

Hence on each such probe the decoder is a polynomial positive computation around **one graph answer** on that probe. This is precisely the cofactor form (4) for $h$, with the other words fixed. It suffices to prove $`bm\le Q/4+o(Q)`$ in this graph problem alone. We may fix any further words to losing values. Work by contradiction on a subsequence with $`bm\ge(1/4+\delta)Q`$ for fixed $`\delta\gt0`$.

## Controlling all edges that could witness a change

A word's degree counts incident **nonconstant edge functions** with at least one essential bit in that word. In the first case the sum of degrees is at most $`\sum_e t_e=o(Q\log m)`$. Fix words of degree greater than $`m(\log m)^2`$ to zero. This removes $`o(Q)`$ bits.

For the AND and OR case first make some words constant. Choose $p$ in the separation estimate additionally below $`\delta/16`$. Independently select each word with a small constant probability $`\epsilon`$ and fix selected words to independent product sets of density $p$ from [the separation estimate](essential.md#separation-estimate). With probability $`1-o(1)`$ all selected words lose together. The union bound costs at most $`b2^{-k}=o(1)`$ since $`k/\log n\to\infty`$. Each edge involving $s$ different words remains nonconstant with probability at most $`(1-\epsilon p)^s`$, by testing one bit in each word. A fixed one suffices for an OR and a fixed zero for an AND, since $`p\le1/2`$. Thus the expected remaining total degree is at most $`Q\max_{s\ge1}s(1-\epsilon p)^s=O_\epsilon(Q)`$. With probability $`1-o(1)`$ no remaining edge involves more than $`C_\epsilon\log n`$ words, for a sufficiently large constant. Markov's inequality applied separately with factor four to remaining degree and to the number of selected words gives a fixing with both bounds, all losses and at most $`4\epsilon bm`$ bits removed. Take $`\epsilon`$ small relative to $`\delta`$, using $`bm\le 2Dm\le Q`$. Fix the remaining words of degree above $`m(\log m)^2`$ to zero as well. This removes another $`o(Q)`$ bits.

In either case there remain $`N\ge(1/4+\delta/2)Q`$ bits in complete words of degree at most $`m(\log m)^2`$. An edge is **usable** if it is nonconstant after these fixings and is in a $`K`$-clique at some setting with at most $`m^4`$ remaining words nonzero. The fixed words stay fixed. This includes arbitrary settings of those few words. Every nonconstant edge vanishes at the new zero setting by monotonicity. Thus at most $`m^5(\log m)^2=o(w)`$ nonconstant edges can be on in such a probe.

For each usable edge take one witnessing clique. Remove one endpoint of every other usable edge inside it, preserving the endpoints of the chosen one. The complement of the remainder has size at most $`w-K+\lceil m^5(\log m)^2\rceil`$. Exactly as in [the set-pair argument](tree.md#what-the-graph-must-supply), the set $`\mathcal E`$ of usable edges therefore satisfies

```math
|\mathcal E|\le \binom{w-K+2+\lceil m^5(\log m)^2\rceil}{2}
               =(1/4+o(1))Q . \qquad (10)
```

This counts **all** usable edges, with no choice of a dedicated location for each source bit. On any comparable pair of probes within that word limit, a rise of HC requires some usable edge to rise. Take the upper clique to see this.

## A pivotal edge with prescribed neighbors

For the one-bit graph representation of $h$ on one word, take all its invertible affine transforms $`t\mapsto at+b`$ over the prime field, acting on positions. They preserve the seed by postcomposing its witnessing polynomials. For a product mask $R$ of density $p$, with probability $`1-o(1)`$ there is a common interval $`[R,R\cup Y]`$ as in [the cofactor lemma](essential.md#a-common-interval-and-a-pivotal-edge), for all these transforms, with $`|Y|\le k`$. In detail, the AND of all upper cofactors accepts $R$ with probability $`1-o(1)`$ by (6). For all but $`o(1)`$ of the masks the conditional chance of $`h(R\cup R')=1`$ on an independent second mask is at most $`2^{-k/2}`$ by Markov's inequality. In fact a fresh independent polynomial sample $Y$ passes $h$ and the OR of the lower cofactors rejects $`R\cup Y`$ with probability at least $`2/3-o(1)`$. Apply the output-label estimate in the proof of (6) to this OR with $R$ inserted. A constant-one label is impossible by the conditional bound. Any other label accepts $Y$ with probability at most $`1/3`$ up to the approximation error. All estimates are uniform at a fixed polynomial cost. They therefore apply for any fixed losing values of other words.

Fix a coordinate $j$ in this word and prescribe a pattern of zeros and ones on a set $T$ of $`o(\log m)`$ other positions. We can require the graph answer to have a pivotal edge at $j$ **with that pattern**. For each possible changed position $`a_0`$ on the common interval consider maps

```math
\phi(t)=j+s(t-a_0),\qquad s\in\mathbb F_m^\times .
```

There is a sublist of at least $`(m-1)/\max(1,|T|^2)`$ maps with disjoint preimages of $T$. Each used multiplier excludes at most $`|T|^2`$ via ratios of nonzero differences from $j$. For a fixed map the pattern on $`\phi(R)`$ has probability at least $`\min(p,1-p)^{|T|}=m^{-o(1)}`$. The events on the sublist are independent. A binomial lower-tail bound and a union bound over $`a_0`$ give more than $k$ matches for **each** $`a_0`$ with probability $`1-o(1)`$. Enlarging $R$ by $Y$ can spoil at most $k$ matches per sublist. For $T$ empty the assertion is immediate. Now choose the actual pivot step on the common interval. All transformed graph answers change on that step, so a surviving map gives the required edge at $j$.

## Arbitrary gates of small total squared support

Take a chain adding the $N$ bits one at a time. Along this chain each usable edge function changes at most once. At least $`N-|\mathcal E|=\Omega(Q)`$ steps are invisible to every usable edge. The chain is used only to find local assignments. It need not itself be a probe with few nonzero words.

For a coordinate count all other coordinates in the supports of usable edges that depend on it. The sum of these counts is at most $`\sum_e t_e^2`$. Some invisible step therefore adds a coordinate $j$ with $`o(\log m)`$ neighbors. Fix the neighbors in other words to their settings at that step, leaving the rest of those words and all other free words zero. These are losing settings since fewer than $`k/2`$ bits are specified. On the varying word take the pivotal edge at $j$ with exactly the remaining neighbor pattern, as proved above. Every usable edge has identical values before and after the step by the choice of pattern. Only $`1+o(\log m)`$ words could be nonzero. This contradicts the necessary graph rise in (10).

## Any mixture of AND and OR edges, of unlimited support

Call a step adding $j$ **invisible** if every usable edge is unchanged. Equivalently each incident usable OR has some other input already one, and each incident usable AND has some other input still zero. Call these the companion conditions. Here each $j$ denotes a source coordinate, in a particular word.

**A change of density.** We claim there is a $j$ for which all the companion conditions hold together with probability at least a constant $`\gamma\gt0`$ on independent density-$`p`$ bits. Moreover $j$ can be taken incident to only $`O(\log m)`$ usable edges of size at most $`C\log m`$, for any fixed large $C$. Constants may depend on $`\delta,p,C`$. A single raw wire would preclude invisibility at its own coordinate.

Give the $N$ coordinates independent uniform priorities in $`[0,1]`$ and add them in increasing order. Each usable edge changes once. Every chain has at least $`N-|\mathcal E|\ge\delta Q/3`$ invisible steps eventually. The expected number of positions with priority below $p$ is $`Np\le pQ`$. Small edges contribute at most $`C Q\log m`$ incidences. Excluding coordinates with more than $`16C(\log m)/\delta`$ such incidences removes at most $`\delta Q/16`$ steps.

For a step of priority $`t\ge p`$, each incident usable OR of arity $s$ has $H$ earlier companions. Conditional on $t$ this number has distribution $`\mathrm{Bin}(s-1,t)`$. Assign the charge

```math
\psi(0)=0,\qquad \psi(H)=-\log_2(1-(1-p)^H)\quad(H\ge1).
```

This is at most a fixed multiple of $`(1-p)^H`$ for all $H$, hence its conditional expectation is $`O_p((1-p^2)^{s-1})`$. The expected sum of all charges over all eligible steps is $`O_p(Q)`$ because $`s(1-p^2)^{s-1}`$ is bounded. Discard steps of total charge greater than a sufficiently large fixed constant $`C_0`$ to lose at most $`\delta Q/16`$ more steps in expectation. The expected surviving invisible count is still $`\Omega(Q)`$. Some fixed $j$ therefore has probability bounded away from zero of being such a step.

Conditional on $`t\ge p`$, thin the earlier set by retaining each member independently with probability $`p/t`$. Before imposing invisibility or the charge bound, this gives the product law of density $p$ on the other bits. For each surviving invisible realization, all AND conditions persist. Every incident OR has $`H\ge1`$. By positive association on the independent retention bits, the probability of retaining a hit on every one of these ORs is at least

```math
\prod_{\text{incident ORs}}(1-(1-p)^H)\ge 2^{-C_0}.
```

Positive association here follows by conditioning on the last bit, using induction within each condition and nonnegative covariance of two increasing functions of one bit. Iterate for the conjunction. Integrating over priorities proves the claim. In particular we did not assume independence after conditioning on an invisible step.

**Using the change of density.** Fix this $j$, in word $i$. Only other words sharing a usable edge with $i$ need enter a probe. There are at most $`m(\log m)^2 C_\epsilon\log n\lt m^4-1`$ such other words eventually. Sample independent density-$`p`$ masks on them and on $i$, leaving all other remaining words zero. The other sampled words lose together with probability $`1-o(1)`$. With probability bounded away from zero over the other sampled words the conditional chance of all **small** companion conditions on the mask in $i$ is at least $`\gamma/2`$, by averaging.

For such other words, the small conditions involve at most $`O((\log m)^2)`$ positions of $i$ besides $j$. For each $`a_0`$ use the disjoint-preimage sublist on those positions. Each map has probability at least $`\gamma/2`$ of meeting all small conditions. As before, with probability $`1-o(1)`$ over the mask $R$ in $i$ each $`a_0`$ has more than $k$ successful maps. Enlarging to $`R\cup Y`$ can spoil at most $k$ of them. An empty position set needs no amplification.

For the **large** edges take an unconditional union bound over all affine maps and incident usable edges. Under a given map, lack of an OR hit among $`u=\lfloor C\log m\rfloor`$ other inputs at the lower endpoint has probability $`(1-p)^u`$. For an AND it suffices to keep at least one of these inputs zero at the **upper** endpoint. The probability of all being one there is at most $`(p+k/m)^u`$. Indeed sample the independent random polynomial image $Y$ before any conditioning. Assign each of the $u$ positions either to its product mask or to the translated image, and sum the probabilities over the assignments. Positions in other words have only the first option. A prescribed set of at most $`u\le c`$ positions in the image has the inclusion bound in [the seed proof](essential.md#separation-estimate). Thus the total failure probability is at most

```math
m^2\cdot m(\log m)^2
  \big((1-p)^u+(p+k/m)^u\big)=o(1)
```

by taking $C$ large enough. This bound does not condition on any of the small hits or cofactor comparisons.

Together these estimates give a joint choice. First the other words lose and have the stated conditional small-test probability, an event of probability bounded below. Given these words, with probability $`1-o(1)`$ the mask in $i$ has the small-test sublists and satisfies the common-interval estimates. A fresh $Y$ then gives the common interval with probability bounded below. Remove the unconditional large-test failures of probability $`o(1)`$. Choose the map for the pivot $`a_0`$ on this interval. The graph answer must rise when $j$ changes, yet every incident usable edge is constant there by its companion condition. This contradicts (10), proving (9).

**Where the argument ends.** A general positive gate with many inputs need not become constant after forcing one other input to a prescribed value. The density argument uses precisely this property of AND and OR. A tree encoder may also combine several source words in each physical seed. The reduction to one graph answer after fixing other words to arbitrary losses used the stated tree hypothesis. These results concern the rank in (7), a single call and the decoder's external access to its response.
