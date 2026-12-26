# How much can be extracted from the supplied native supports?

The width $`O(n/\log n)`$ in the [moving-window theorem](windows.md) is sharp in order for retaining a constant fraction **on the supplied supports**. This obstruction allows arbitrary reweighting, even mixing words from different original positions. We also give a separate single-weight construction without the support restriction.

## Claim and quantifiers

Use native HALF-CLIQUE on $`n=\binom v2`$ bits with clique threshold $`k=\lceil v/2\rceil`$. Logs are binary. Test size in (1) counts binary AND and OR gates in an unrestricted nonuniform DAG with free constants and fan-out. The only external hardness input here is the [sparse matching premise of the native report, (3)](https://github.com/amcnamara/research-complexity/blob/52886880b8b6d04e0892db7ddfc3bb50532a714f/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native/panels.md#seed-premise). We do not assume ordinary size for HALF-CLIQUE.

Fix any $`A\ge4`$ and $`B\ge2`$, however large. At every sufficiently large triangular length there are invariant hard lists of $`K=\Theta_{A,B}(n/\log n)`$ yes/no pairs with **one weight per law**, price $`s=\lfloor n^A\rfloor`$ and gap at most $`n^{-B}`$. Invariance means under all vertex permutations.

Moreover for every positive integer schedule $`W=o(n/\log n)`$ there are **other** invariant hard lists of $K$ pairs, with the same price and accuracy, with just two weights per position. All their words are central. Write $X$ for the union of their supports at this length. Then

* For any set of at most $`\lfloor\log n\rfloor`$ blocks defined below, fixing their weight choices consistently across the whole list keeps the same gap bound at the same price. This gives a consecutive run of $`\Omega_{A,B}(W+\log n)`$ positions with singleton weights.
* Every alternating list supported on $X$ with one interval of at most $W$ consecutive weights per position, even at price only $`n^4`$ with gap at most $`n^{-2}`$, has at most $`O_{A,B}(W+\log n)`$ positions. The intervals need not be ordered in advance. The new laws need not be invariant. They may repeat, skip or change the original supports arbitrarily inside $X$.
* Conditioning **only one** interior position on either of its weights while keeping its two neighbours unchanged creates a directed drop of at least $`1/2`$. This last failure by itself would be much weaker than the bound for arbitrary reweighting.

Thus making the original fixed polynomial price or inverse gap arbitrarily large does not repair a narrower extraction rule. The support restriction matters. This says nothing against picking unrelated hard inputs.

## A pair with fixed weights

For every sufficiently large $h$ the premise gives a bipartite host on $h$ vertices per shore, maximum degree three, with positive size greater than $`2^{\lfloor3h/c_*\rfloor}`$ for the perfect matching bit on a subset of its edges. The constant $`c_*`$ is fixed. Use only its $e$ actual edges. Omitting unused slots preserves the bound and $`h\le e\le3h`$, since an empty yes class would contradict the bound. Take

```math
h=\lceil C_{A,B}\log n\rceil
```

for a sufficiently large constant. Then there are probability laws $Y$ on yes inputs and $Z$ on no inputs at individual weights $y$ and $z$, respectively, such that

```math
d_s(Y,Z)\le n^{-B}/4,\qquad y\le z .
\qquad (13)
```

Indeed, if every pair of weights failed, for each pair use (3) of [the implication proof](windows.md#positive-tests-and-implications) with $m=2$, arity $e$, and $`b=4n^B`$. The one internal test separates **every** yes at the first weight from **every** no at the second. For each yes weight take the AND over no weights. Take the OR over yes weights. This positive circuit is exact on the host cube. It costs at most $`(e+1)^2(Rs+2R^2+2)`$ where $`R=\lceil 128(2e+1)n^{2B}\rceil`$. Its exponent is bounded in terms of $`A,B`$ alone, so choosing $`3C_{A,B}/c_*\gt A+4B+6`$ suffices for a contradiction eventually. A weight threshold of size at most $`2e^2`$ rules out $`y\gt z`$.

## Packing and the first list

Use a smaller constant fraction of the [selector construction at 5d1ccff69](https://github.com/amcnamara/research-complexity/blob/5d1ccff69f6fcab1de43f0f854a6f3cd1ed408cc/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-density/stars.md#one-finite-restriction).

```math
a=\lfloor v/1024\rfloor,\quad t=\lfloor v/(3072h)\rfloor,\quad
K=at,\quad \ell=a+te,\quad c=k-h-1+\ell .
\qquad (14)
```

In the core of order $c$ put $a$ independent selectors, $t$ panels of $e$ leaves and $`k-h-1`$ added vertices completely joined to the core. A leaf is labelled by a host edge. Join two leaves exactly when they are in one panel and their edges differ in both endpoints. The edges from one selector to one panel are the $e$ flags of one slot. The $K$ slots have disjoint sets of input positions. The core has a $k$-clique precisely when some slot passes. A clique needs every added vertex, one selector and $h$ mutually compatible leaves. For $`h\ge2`$ these leaves all belong to the same panel. Every passing slot supplies this choice.

Draw independent $`Y_i,Z_i`$ from (13) for slots $`0\le i\lt K`$. At the two positions $`2i,2i+1`$ use $`Z_j`$ for $`j\lt i`$, zeros for $`j\gt i`$ and respectively $`Y_i,Z_i`$ at $i$. This is the [directed product comparison of Sheshadri v2, Theorem 17](https://arxiv.org/pdf/2608.07611v2#page=30) in the native slots. With every outside vertex isolated this already gives the first assertion. Each law has fixed weight. Freeze the earlier no slots. Any positive graph test restricts to a positive test of the same or smaller size on the active slot. The forward gap is bounded by (13), and moving from a no to the next yes only raises bits. Average over all vertex permutations at every position. Each relabelled test has the original price.

## Auxiliary vertices for the second list

We now use the same core but add invariantly readable information. All the following choices are part of the **input laws**. Each positive test used to read them will be charged. Define

```math
p=\min(K,\lfloor n/(4096 W)\rfloor),\qquad
q=\lceil K/p\rceil,\qquad D=W+(3h+2)q .
\qquad (15)
```

Here $`p/\log n\to\infty`$. Partition the ordered slots into $p$ consecutive nonempty blocks of sizes differing by at most one. A message is assigned a binary vector $`\beta`$ of length $p$. It will be fixed throughout a trajectory of $`2K`$ words.

Number the $`\ell`$ selectors and leaves as data vertices $`d_i`$, $`0\le i\lt\ell`$. Designate $`\ell`$ outside vertices $`z_i`$ as markers and call the other outsiders the pool. Among the added core vertices choose distinct addresses $`a_i`$, a hub, $`\lfloor v/4\rfloor`$ fillers and at least two untouched vertices.

* Join the hub to all pool vertices and no markers. Join each marker $`z_i`$ to $`a_i,d_i`$ and to no other core vertex. Set
  $`b_i=\lfloor4v/5\rfloor+2i`$. Join $`a_i`$ to precisely $`b_i-c`$ pool vertices, giving degree $`b_i`$.
* Use $`2p`$ distinct pairs among the markers. For coordinate $j$ put just the edge corresponding to $`\beta_j`$ high in its pair of positions. Give the pool no internal edges and no edges to markers.
* Join each filler to the first $`\lfloor v/5\rfloor`$ pool vertices. Its edges to the next $`\lfloor v/40\rfloor`$ are optional. Order all optional positions. In slot $i$ of block $j$, using zero-based indices and sign position $`\sigma=0,1`$ for yes, no respectively, set the first
  $`2i+\sigma+D(2j+\beta_j)`$ optional positions high. Leave all other unspecified edges absent.

No outside vertex can change the answer. A pool vertex has at most $`k-2`$ neighbours in a core clique since two of the $k$ parts are unavailable, and the pool is independent. A clique meeting markers uses at most $`\ell+2\lt k`$ vertices since a single marker has just two core neighbours.

**Capacity.** Eventually $`\ell\le v/512`$, $`\ell=\Theta(v)`$, $`c\le0.503v`$ and the pool has at least $`0.49v`$ vertices. Thus the addresses and all other designated vertices fit. The marker pairs fit since $`K=O(n/\log n)`$ and $`\binom\ell2=\Theta(n)`$. The optional prefix fits because

```math
2K+2pD\le 2K+n/2048+4(3h+2)K
\le \lfloor v/4\rfloor\lfloor v/40\rfloor .
\qquad (16)
```

The last inequality follows from $`K\le v^2/(3\cdot1024^2 h)`$. The number of ones is at least $`\binom{k-h-1}2+\lfloor v/4\rfloor\lfloor v/5\rfloor=(0.35+o(1))n`$. It is at most $`\binom c2+v(\ell+1)+\ell+K+\lfloor v/4\rfloor(\lfloor v/5\rfloor+\lfloor v/40\rfloor)\lt0.4n`$ eventually. This leaves all weights in the middle third.

**Weights.** With a constant offset $C$ including the $p$ high marker edges, weights are

```math
C+iz+(1-\sigma)y+\sigma z+2i+\sigma+D(2j+\beta_j).
\qquad (17)
```

Within each block and bit choice, the consecutive differences are $`z-y+1`$ and $`y+1`$. The span is at most $`(3h+2)q`$. The two choices at that block are translates by $D$. Across different blocks the unshifted weights are already strictly increasing and the shift rises by at least $D$. Therefore distinct block and bit choices are separated by at least $W$ in weight. Each weight on the entire support determines a single position and sign. An interval of $W$ consecutive integer weights sees at most one block and bit choice, and that choice has at most $`2q`$ distinct weights.

## Positive invariant tests on these words

For each vertex $x$ compute every degree threshold. The hub has degree $`v-\ell-1\gt b_{\ell-1}+2`$. The $`a_i`$ have the specified increasing degrees. All others are below $`b_0`$. In particular a filler has degree at most $`c-1+\lfloor v/5\rfloor+\lfloor v/40\rfloor`$, a data vertex has degree at most $c$ and a marker at most $`\ell+1`$. The hub is recognized by the top threshold. Recognize address $i$ at $x$ by

```math
[\deg(x)\ge b_i]\ \land
[\,\#\{y\ne x:\deg(y)\ge b_i+2\}\ge\ell-i\,].
\qquad (18)
```

The global number passing the higher threshold is exactly $`\ell-i`$, so this leaves just $`a_i`$. Excluding a position in a count uses a fixed omission of its wire.

Mark each vertex in the closed neighbourhood of the hub by a positive OR using the hub indicators. There are exactly $`v-\ell`$ such vertices. To recognize a marker at $x$, require at least $`v-\ell`$ of the **other** indicators high. Among markers the one adjacent to address $i$ is exactly $`z_i`$. Finally recognize $`d_i`$ at $x$ by requiring that $x$ lies in the closed neighbourhood, is adjacent to $`z_i`$ and that address $i$ occurs at a vertex other than $x$. This excludes the other core neighbour of $`z_i`$ and all marker neighbours. All tests use positive gates.

For any two specified identities take the OR over all ordered pairs of distinct physical vertices of the conjunction of the two identification bits and their edge. Thus one can read every flag and both indicators for each message coordinate. All these tests together cost $`O(v^4)`$ gates. For (18) there are at most $`v^2`$ threshold tables of cost $`2v^2`$ each. The other identifications and edge readouts fit the same bound with binary ORs and ANDs. No hidden permutation is given to a circuit. The identities need be accurate only on the support, and each readout is a total positive circuit.

## Many hard links and a short list of consistent messages

Use $`M=2\lceil n^{A+2B+4}\rceil`$ messages and let

```math
r_0=\lfloor\log n\rfloor,\qquad r_1=\lceil\log M\rceil+3 .
```

Fix a table of $M$ binary vectors of length $p$ with these three properties.

1. The vectors occur in complementary pairs.
2. Any prescribed bits on at most $`r_0`$ coordinates agree with at least $`M/(2n)`$ messages.
3. Any prescribed bits on $`r_1`$ coordinates agree with at most $p$ messages.

Take $`M/2`$ independent uniform vectors and their complements. For a nonempty specification on $r$ coordinates, at most one member per pair can agree. The count has a binomial law of mean $`M2^{-r}`$. For $`r\le r_0`$ the lower-tail failure probability is at most $`\exp(-M/(8n))`$. For $`r=r_1`$ a union bound over $`p+1`$ messages gives at most $`M^{p+1}2^{-r_1(p+1)}\le8^{-(p+1)}`$ since any selection containing a complementary pair is impossible. There are at most $`3^p`$ specifications altogether. These failures sum to less than one eventually. Here $`p\gg\log n`$ in the sense $`p/\log n\to\infty`$.

For each message independently sample **one** tuple of the slot pairs from (13), fixing its full trajectory. Use uniform messages, then average over vertex permutations. We claim that one such fixed table of trajectories gives the desired gaps even after conditioning the message uniformly on **any** specification in item 2.

Before fixing the tuples, for any particular message the expected directed difference of a test across a yes-to-no link is at most $`n^{-B}/4`$. Freeze the earlier slots and the permutation. All auxiliary bits except the optional prefix stay the same across the link. The prefix only increases, so comparing both inputs with the earlier prefix bounds the directed drop from above by (13). The no-to-yes step is increasing even with the tuples fixed. These arguments use the exact native interpretation of the core.

For any specified group, link and test, the permutation-averaged differences are independent across sampled messages and lie in $`[-1,1]`$. There are at least $`M/(2n)`$ messages. Hoeffding gives failure probability at most $`\exp(-c_0 M n^{-1-2B})`$ for an absolute $`c_0\gt0`$. There are at most $`3^p`$ groups, $`2K-1`$ links and $`2^{O_A(n^A\log n)}`$ tests, the last by listing each gate and its two earlier inputs. A union bound gives one choice working throughout. The permutation average is external randomness of the laws. Only the original test gates are charged. Every such conditioned list is a **single** full shared list.

The unconditional list has exactly two weights at each position by (17) and complement pairing. If just one interior position is conditioned on one weight, its bit indicator has expectation one there and one half at its unconditioned successor. The complementary indicator drops by one half on the previous link. Both are positive by (18). Conditioning all positions on consistent values for the first $`r_0`$ blocks keeps the full list hard and gives at least $`2r_0\lfloor K/p\rfloor`$ consecutive singleton positions. By (14)–(15) this is $`\Omega_{A,B}(W+\log n)`$.

## Why no long reweighting works on this support

Now forget the supplied law probabilities. Suppose any alternating list from $X$ has gap at most $`n^{-2}`$ at price $`n^4`$ and each law lies on some interval of $W$ weights. Consider first the prefix of length at most $`n+2`$. It admits strictly increasing occupied weights. Indeed choose the smallest such weight at position zero. At each following position choose the smallest support weight at least the previous choice. If the previous upper tail at its choice had probability at least $`1-i n^{-2}`$, the weight threshold forces at least $`1-(i+1)n^{-2}\gt0`$ at the next position, and moving to the chosen weight loses none of that mass. Equality of successive choices is impossible since a weight has a unique sign on $X$. Thus $`n+2`$ positions would already be impossible. Write $m$ for the whole list length, now at most $`n+1`$.

By (17) each position fixes one block and one bit there, and a given block occurs at most $`4q`$ times. Suppose the list visits at least $`r_1`$ distinct blocks. Choose one position in each of $`r_1`$ of them and record its forced bit. At that position the **opposite** indicator has probability zero. Summing its directed gaps from the first law to that position bounds its first-law probability by $`(m-1)n^{-2}`$. A union bound over the chosen positions shows that the first law lies with probability at least

```math
1-r_1(m-1)n^{-2}=1-o(1)
```

on words of the at most $p$ messages satisfying the recorded bits. This argument bounds the probability of the **union of the corresponding orbits**. It requires no unique decoding of the message index.

There is a single cheap positive test that accepts every yes word of those messages and rejects **all** no words in $X$. For each of their at most $`pK`$ yes positions fix the $h$ flags of a witnessing matching in its passing slot. Take the OR of these conjunctions on the decoded flags. Each is a sufficient yes certificate throughout the support. The price, including all decoders, is $`O(v^4+pKh)\lt n^4`$ eventually. These fixed witnesses need no circuit for choosing them. The first link now has gap $`1-o(1)`$, a contradiction. Therefore

```math
m\le4q(r_1-1)=O_{A,B}(W+\log n)=o(K).
\qquad (19)
```

For the middle estimate use $`q=O(1+KW/n)`$, $`K=\Theta_{A,B}(n/\log n)`$. All costs are structural. The sampled table may depend on the price, accuracy and length. In particular we never infer a hard list against unbounded prices at one length.

## Verification

Run these checks from the ticket directory.

```sh
python3 -B markers.py
~/.elan/bin/lean +leanprover/lean4:v4.19.0 --trust=0 -DwarningAsError=true Markers.lean
```

[Marker replay](markers.py) uses 1,024 relabelled 128-vertex graphs with synthetic flags and tag edges. A bare degree threshold is ambiguous in 5,120 address tests. Omitting the closed-neighbourhood condition admits extra candidates in 4,608 data identifications. The complete readouts recover every flag and tag. The replay checks 2,160 capacity choices, 19,656 weight schedules and 1,376 nonempty restrictions on a toy binary table with peak list size four. These small instances test the wiring and inequalities separately from the asymptotic hardness premise.

[Markers.lean](Markers.lean) checks the exclusion-by-count identity, within-slot and branch spacing inequalities, the strict path through occupied weights and the backward probability bound in integer units. All five axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. The graph realization, real tail and distribution arguments, probabilistic choices, test sizes and asymptotic comparisons are hand proofs. No independent review or priority claim is made.
