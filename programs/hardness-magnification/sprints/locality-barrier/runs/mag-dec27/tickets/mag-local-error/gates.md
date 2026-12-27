# Gate cost with shared preprocessing

Let $`m=2^w`$, $`b=2w`$, $`N=bm`$, $`k=\lceil\log_2 K\rceil`$ polynomial in $w$, and $`p=k+3`$. Every seed must reject every distinct list. Each colliding list has a separate bound on its probability of a miss over seeds. Write $K$ for an upper bound on the number of attainable accepted images per seed. For each seed the entire map is computed by one circuit. AND and OR have fan-in two. NOT and constants also cost one each, inputs and fan-out are free. No locality assumption is needed. The result applies to any fixed choice of implementations after fixing the seed.

For sufficiently large $w$, if every distinct list is rejected at every seed and each collision is missed with probability at most $`m^{-3}`$, the gate count $G$ satisfies
```math
 \Pr[G\ge N-k-1]\ge 1-\frac1{2\sqrt m}.
```
The [exact argument](https://github.com/amcnamara/research-complexity/blob/6c541067a98033c7425e02d6a9352ecb87347b35/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-local-reverse/gates.md) used exponentially many correctly classified settings on designed pairs. An error concentrated on those settings could defeat that proof. Here the input distribution for a designated comparison will be close to a single uniform planted pair, even when many other comparisons have been prepared.

## The seed and its components

For an unordered pair $e$ let $`\nu_e`$ be the law of independent uniform words except that the two words at $e$ are copies of one uniform word. Write $`\eta_e`$ for its miss probability at a given seed. Markov's inequality applied to $`\sum_e\eta_e`$ shows that except for probability at most $`1/(2\sqrt m)`$ we have
```math
 \sum_e\eta_e\le\eta=m^{-1/2}.
```
Fix any such seed. In particular **every** $`\nu_e`$ has error at most $`\eta`$. No conditioning on the event that the list has only one repetition is necessary.

Start with each raw bit in its own component. Join components whenever the next gate uses inputs with ancestors in different components. A gate causes at most one join. Constant-only wires need no component. At the end each nonconstant output is assigned to one component and depends only on its inputs. Write $c$ for the number of components, so $`G\ge N-c`$. In any cut into unions of components, the output splits into two tuples, one computable on each side, plus constants.

We show there is at most one component touching more than $p$ slots. A slot is touched if it contains any bit of the component.

## A cut that would transmit too many bits

Write $`A,B`$ for the sets of input positions on the two sides of a cut. We use $`p+1`$ disjoint groups of slots, numbered from zero through $p$. Each group provides a pair of slots and a selected bit in the first slot belonging to $A$. Pair choices will be independent across groups. Let $J$ be the set of within-word bit indices belonging to $A$ in **both** slots of the pair.

We will use either of the following designs.

1. There are at least $`p+1`$ touched and at least $`p+1`$ untouched slots on side $A$. Pair them disjointly, touched first. Then $J$ is empty.
2. There are at least $`m/2`$ split slots, meaning both sides occur in each. On at least $`m/4`$ of them the same side, renamed $A$ if necessary, has between one and $w$ bits. By pigeonhole at least $`m/(8w)`$ of these slots share an index in $A$. Use this as the selected bit. Form $`p+1`$ disjoint groups among these slots, each of size $`s=\lfloor m/(8w(p+1))\rfloor`$, discarding leftovers. Choose a uniform unordered pair in each, orienting by slot order. Now $`|J|\le w`$ and the selected index is common.

Sample the $A$ bits uniformly subject to equality within each pair at the indices in $J$. In groups $`1,\dots,p`$ overwrite the selected bit in the first slot by its old value plus an independent fair bit $`x_i`$ modulo two. Do not do this in group zero. Equivalently, for $J$ containing the selected index the first selected bit is its mate plus $`x_i`$. In design 1 the selected position in the first slot starts with an independent uniform base bit $`u_i`$, so its final value is $`u_i+x_i`$ modulo two, with $`x_0=0`$. All bits outside the groups are free. The choices other than $`x=(x_1,\ldots,x_p)`$ are shared across the $`2^p`$ settings. Take the reference $B$ bits independently uniform. Call the combined list $X$.

## Why the unused groups are almost uniform

This step is only needed in design 2. After averaging over $x$, the constraints in a variable group are equality on $J$ minus the selected index. Group zero keeps all of $J$. Write $`J_e'`$ for the remaining index set of pair $e$. Relative to independent uniform $A$ bits in the group, the mixture has density
```math
 W=\frac{1}{\binom s2}\sum_e 2^{|J_e'|}\mathbf1[\text{the two words agree on }J_e'] .
```
Each summand has mean one and second moment at most $`2^w=m`$. Distinct summands are uncorrelated. For pairs sharing a slot, condition on that slot. The two conditional means are still one and the remaining slots independent. Consequently $`\mathbb E(W-1)^2\le m/\binom s2`$. The total variation distance is at most half the square root by Cauchy–Schwarz.

By independence, even summing over all groups costs at most
```math
 \delta=\frac{p+1}{2}\sqrt{\frac{m}{\binom s2}}
       =O\left(\frac{w(p+1)^2}{\sqrt m}\right).
```
Use $`\delta=0`$ in design 1. This bound also applies to the untouched groups when one group has its own pair specified and its own switch fixed. The unlabeled input law matters here. Revealing all the other pair locations before measuring the distance would invalidate this estimate.

## Reading one bit at a time

For each $i$ build a separate assignment to $B$ leaving $A$ unchanged. Keep the reference bits except in pair $i$. Fill the $B$ bits there so the two words agree exactly when $`x_i=0`$, with $`x_0`$ defined as zero. Where both positions are in $B$, use one fresh common fair bit. Where just one position is in $A$, copy it to its mate. In design 1 the sole exception is the selected index. Always copy the **zero-setting** value $`u_i`$ to its mate. In design 2 the selected index lies in $J$, so the switch itself makes the two words differ there. These contexts do not depend on $x$. Let the resulting list be $`X^{(i)}`$.

Conditional on the chosen pair in group $i$ and $`x_i=0`$, the list $`X^{(i)}`$ is within $`\delta`$ of $`\nu_e`$ for this pair $e$. The common label is uniform, all other positions in that group are unrestricted, and only the other groups contribute to the distance. This also holds in group zero. For $`i\ge1`$ and $`x_i=1`$ the comparison law has a uniform pair differing just at the selected bit with all other words independent. In particular the probability of a collision involving either modified word in this case is at most $`2(m-2)/m^2+\delta`$.

The reference $X$ is distinct with probability at least $`1-\binom m2/m^2-\delta`$. On this event a repeated word in a modified list must involve a modified slot. A union bound shows that with probability at least
```math
 1-\binom m2/m^2-\delta
  -(p+1)(\eta+\delta)-p(2/m+\delta)\ \gt\ 1/4
```
the context in group zero is accepted and all contexts in the variable groups are accepted exactly on the zero switch settings. The bound uses only the individual comparison laws and the shared reference. It does not charge $p$ independent opportunities for an accidental collision elsewhere in the list.

Fix all randomness except $x$ so more than $`2^{p-2}`$ settings succeed. Their $A$-side output tuples must be different. For two settings differing at $i$, the $B$ tuple of context $i$ is the same in both, yet the decisions differ. Thus the fixed context zero gives more than $`2^k`$ different accepted images, impossible. This rules out both designs.

## Counting the remaining components

If a component touches at least $`p+1`$ slots, it leaves at most $p$ untouched, by design 1. If two such components existed, the cut separating the first from the rest would split at least $`m-2p`$ slots, contradicting design 2.

For a component touching $`h\le p`$ slots choose one of its bits. Plant a copy of its word in any untouched slot. The component inputs have the uniform product law. First sample the $h$ touched words. Except with probability at most $`[\binom h2+h]/m^2`$ they are distinct and the flipped word avoids all other touched words. Conditional on such values, with probability at least $`1/3`$ over the untouched words the flip gives a distinct list. Indeed the union bound for all other pairs after the flip is at most $`\binom m2/m^2`$ since the two copies now differ, all fixed labels are distinct and each remaining pair has equality probability at most $`1/m^2`$. If the component tuple did not change, every such completion would yield a miss before the flip. Thus the uniform probability that the tuple stays fixed is at most
```math
 e=3\eta+(\binom p2+p)/m^2.
```
Pairing assignments under the flip bounds the probability of any specified tuple by $`(1+e)/2`$.

Finally fix two whole words equal in a fresh uniform planted experiment. At most $2b$ components are touched by these words. The $u$ untouched small components have independent tuples, so $`1-\eta\le K((1+e)/2)^u`$. Hence $`u=O(k+1)`$ and $`c=O(k+w)`$. There must now be one large component, with at least two slots touched by no small component since $`(c-1)p\lt m-1`$. Plant on those two slots. All $`c-1`$ small tuples are independent and retain their uniform input law. Hence
```math
 c-1\le \log_2 K+(c-1)\log_2(1+e)-\log_2(1-\eta)
 \le k+o(1).
```
Integrality gives $`c\le k+1`$. This proves the gate bound. [Recovery.lean](Recovery.lean) verifies the context count and the pairing bound from their finite hypotheses. The argument is about a circuit producing the whole encoding. A new circuit producing only the decision need not have these components.
