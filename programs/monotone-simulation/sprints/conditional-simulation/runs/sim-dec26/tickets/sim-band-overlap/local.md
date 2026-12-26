# Positive preprocessing with short certificates

**BAND · sim-band-overlap · [reuse](../../../../../../OBLIGATIONS.md)**. Keep [the ordered maps (1)](order.md#interface-and-independence), the [same signed K3 premise](order.md) and the cost in (2). We strengthen the test beyond raw data. Throughout, $`k=\Theta(n/\log n)`$ and $`n^\alpha\le m\le n`$ for a fixed $`\alpha\gt0`$. The necessity proof does not use the existence of a small circuit.

## Claim

At **any one** requested middle-third weight of the smaller K3 there is a test with $`a=\lfloor m^{1/5}\rfloor`$ logical bits. For each realized map, restrict each of its $n$ output bits to this test. Suppose every restricted bit has certificate complexity at most $`r=\lfloor a^{1/5}\rfloor`$. That is, at every logical word, some set of at most $r$ of its values forces that output among **all** logical words. The set may change with the word and the output. This includes every output depending on at most $r$ logical bits. It also permits adaptive choice among a much larger set of bits. Depth, gate sharing and the cost of determining the certificates are unrestricted.

Two necessary conditions follow.

* In the [rise test (3)](order.md#one-remembered-bit), the total debit must be $`\Omega(ka/r)`$ under independent labels per pivot. Hence placements of the nonconstant functions selected using earlier draws cannot work, even if tied positions use future draws. The reversed test gives the corresponding conclusion for future draws.
* In the [information test (5)](routing.md#result), a description fixing the possible yes images as specified below must on average have $`\Omega(a/r)`$ more bits of uncertainty given the no image than given the yes image. This condition uses only the two marginal laws per map. The [schedule bound (9)](routing.md#a-bound-for-a-whole-schedule) also holds with the charges below.

The first conclusion for outputs on at most $r$ variables has an elementary proof. The more general certificate and information conclusions below use the DNF estimate in [Razborov, Theorem 1, page 2](https://people.cs.uchicago.edu/~razborov/files/bazzi.pdf#page=2). Neither conclusion assumes that positive preprocessing is itself a projection.

## An embedded test

Set $`t=\lceil\sqrt a\rceil`$ and $`b=\lceil2t\log_2(2a)\rceil`$. Take a subspace $`C\subseteq\{0,1\}^a`$ of dimension $b$ over the binary field, containing no word of weight one, whose uniform distribution is uniform on any $t$ coordinates. For existence take $b$ independent uniform rows of length $a$. The probability that some nonempty row sum has weight zero or one is at most $`2^b(a+1)2^{-a}`$. The probability that some nonempty set of at most $t$ columns sums to zero is at most $`(2a)^t2^{-b}`$. Their sum is below one eventually. Full column rank on each chosen subset gives the uniform projection. Its complement law, uniform on words outside $C$, also has uniform projections of these sizes by subtraction. Call the two laws $Y$ and $Z$ respectively, and write $U$ for a uniform logical word. The maps must preserve their labels after the following placement.

Embed membership in $C$ into the graph at the smaller root of [Kardeş v1, (6)](https://arxiv.org/pdf/2612.00464v1#page=7), keeping the children at opposite endpoints and the original seed parameters. An ordinary Boolean circuit of size $`O(a^2)`$ suffices by testing a basis of linear equations defining $C$, using constant-sized binary gate expressions for parity of two bits. Use the [local-record graph](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/layers.md#keeping-one-edge-per-bit) with **two** flag edges per input.

* Separate parts represent the two choices for each input, the consistent assignments at each gate, a demand for output one and an anchor. Cross edges enforce agreement on shared wires. No edges lie within a part.
* At input $j$ exactly the edge from the anchor to the chosen value $`x_j`$ is present. Thus each logical word sets precisely $a$ flags high. The two flags are data of the test word. No map is supplied with a free gate for complementing a physical input.
* With $`v=\lfloor\sqrt{m/8}\rfloor`$, there are $`O(a^2)=o(v)`$ vertices. Add fully joined singleton parts to reach $`\lceil v/2\rceil`$ parts and isolate the remaining vertices. This fits eventually. A clique at the required threshold is exactly a transversal carrying the unique prescribed input and an accepting consistent evaluation. The number of graph ones is fixed, so the [same padding calculation](order.md#a-balanced-raw-law-in-the-actual-smaller-target) uses one common ignored filling.

This defines a word $`x\mapsto w(x)`$ in the small K3 cube with the stated label. It need not be increasing on logical words. Maps in (1) must be positive on physical inputs. We grant arbitrary Boolean functions on the encoded words subject to the certificate restriction.

## Sensitivity and balance

Fix any realized map. Write $`F(x)=M(w(x))`$ and $`f_s`$ for its bit at position $s$. Write $`x^j`$ for $x$ with bit $j$ toggled. For every $`x\in C`$ and every $j$, the word $`x^j`$ is outside $C$. Thus $`F(x)\ne F(x^j)`$ by the common target label. Let $`J(x)`$ count the indices $j$ on which this change occurs.

If each output depends on a fixed set of at most $r$ bits, then both label laws give its exact uniform mean. Its expected number of sensitive indices is also the same under $Y$ and $U$, since this count is a function of just those bits. Summing those counts over outputs on $Y$ gives at least $a$, even when several outputs change together. Thus the first argument below, up to (11), applies with zero error in this case. It needs no estimate of $`J(U)`$.

For general certificates, each bit has a DNF of width at most $r$ by taking its one-certificates. For fixed $j$, the event $`F(x)\ne F(x^j)`$ is a DNF of width at most $`2r`$. Indeed at any such $x$ choose one changed output and certificates at both words. Fix $x$ on the union of their supports. The first evaluation stays fixed and the evaluation after toggling $j$ stays fixed at the opposite bit. The union of these terms gives the event exactly. There are at most $`(2a+1)^{2r}`$ distinct terms, irrespective of the number of outputs.

[Bazzi's theorem](https://doi.org/10.1137/070691954) in [Razborov's formulation](https://doi.org/10.1145/1490270.1490273) bounds the absolute bias of a DNF with $N$ terms under $t$-wise uniformity by $`N^{O(1)}\exp(-\Omega(\sqrt t))`$. Since $`r\log a=o(\sqrt t)`$, one bound $`\epsilon=\exp(-\Omega(a^{1/4}))`$ holds for every such test. Thus both label means of each bit differ from its uniform mean by at most $`\epsilon`$. Applying the estimate to the change event for each $j$ under $Y$ gives

```math
\mathbb E J(U)\ge a(1-\epsilon). \qquad (10)
```

## Price in the two tests

**Rises.** Write $`p_s=\Pr[f_s(U)=1]`$. Every sensitive index lies in every certificate at that word, so each word has at most $r$ such indices for this bit. Count the changing edges from both ends. The expected number of sensitive indices for this output is bounded by

```math
2r\min(p_s,1-p_s)\le 4r p_s(1-p_s).
```

The probability that this bit rises within a pivot is at least $`p_s(1-p_s)-2\epsilon`$ by conditional independence of the two draws given the map. Sum over every physical output and use (10), or the elementary sum for fixed supports. Apply [the memory identity (3)](order.md#one-remembered-bit) to obtain

```math
\frac{ka(1-\epsilon)}{4r}
 \le L+d-1+\Delta+2kn\epsilon . \qquad (11)
```

In the earlier-draw model, the previous memory is a function of the other draws and independent advice. Conditioning on them leaves the current pivot law unchanged. Thus $`\Delta\le2kn\epsilon`$ by the two mean bounds, including at positions with a tied constant. This contradicts (11) at the stated scale since $`a/r=\Theta(m^{4/25})`$, $`ka/(rn)\to\infty`$ and $`kn\epsilon=o(1)`$. Reversing the order and complementing as in (3) gives the future-draw case with the same bias error. For the elementary case set $`\epsilon=0`$ throughout (11).

**Information.** For each fixed map the output entropy under $U$ satisfies

```math
H(F(U))\ge \mathbb E J(U)/r . \qquad (12)
```

This is the random-order argument of [Paturi, Pudlák and Zane, Lemma 2](https://cseweb.ucsd.edu/~paturi/myPapers/pubs/PaturiPudlakZane_1999_cjtcs.pdf#page=9) applied to the fibers. Here is the entropy proof. Reveal the input bits in a uniformly random order with the output vector given. At a word $x$ and an index $j$ counted by $`J(x)`$, fix a changing output and a certificate for its value at $`x^j`$. This certificate must contain $j$. With probability at least $`1/r`$, that index is last in the certificate. Then the earlier bits and the output force its actual value. The other value would give the opposite output by the certificate. The choices witnessing this fact need never be revealed. Conditional entropy on such a prefix and output is zero, and at most one otherwise. The chain rule averaged over orders gives $`H(U\mid F(U))\le a-\mathbb E J(U)/r`$. The output is a deterministic function, which proves (12).

Let $`\lambda=2^{b-a}`$. Splitting $U$ by membership in $C$ costs at most one bit and the code component has entropy $b$. Hence for each realized map

```math
H(F(Z))\ \ge\ a(1-\epsilon)/r-1-\lambda b = h. \qquad (13)
```

Indeed $`H(F(U))\le1+\lambda b+(1-\lambda)H(F(Z))`$. For a description $`P_i`$ one can take the list of positions where the output varies on the test and the **set** of restricted yes images on these positions. All remaining values are determined by the no image. This gives $`l=b`$ in [the within-stage inequality (8)](routing.md#proof-for-general-maps). Any coarser description with the same list bound is sufficient. In particular a menu of the nonconstant functions and their locations suffices. Giving each wire a separate multiplicity or paying for the constant values is unnecessary.

The only balance adjustment needed in [the information proof](routing.md#proof-for-general-maps) is to increase the upper bound $`d-1`$ on the expected number of bridge increases by $`2kn\epsilon`$. Indeed subtract the total expected difference $`\sum_i\mathbb E(|B_i|-|A_i|)`$ from the endpoint difference in (6), and bound its absolute value by this much. Thus (5) and (9) apply with

```math
h-l=\Omega(a/r),\qquad E'=E+2kn\epsilon\log_2 k, \qquad (14)
```

since $`b=O(\sqrt a\log a)=o(a/r)`$. In particular $`E'=o(ka/r)`$. This proves the information requirement for hidden choices. Even a description highly uncertain on both labels cannot help if the **difference** in uncertainty is too small.

## Why the sampling model matters

The support test can apply even when the law originally used for extraction gives these words very little mass. Suppose the $k$ pairs are independent with a full-support law on smaller yes/no pairs, all maps are functions of the **other** pairs and independent advice, and labels and bridges hold almost surely. Freeze the design for that law. There are finitely many possible tuples. Outside a null set of advice the properties hold on every tuple. Feeding this same design independent pairs from the present test preserves them, as well as the condition that the current map is chosen without its pivot. The same reasoning works for the raw graph test. Thus a full-support scheme with those structural restrictions cannot evade the obstruction simply by assigning the adverse tuples tiny probability. A past-dependent selection rule must still be past-dependent after restriction, and a menu bound must concern the possible choices, or be checked again under the new law.

This step is unavailable for an arbitrary coupling in which the map merely has the right conditional marginals. It also need not hold for approximate bridges. At the other extreme, a test-specific proof can dispatch the code law directly. With both input flags present, the defining linear equations can be evaluated positively on the test by propagating both values at each gate. The result rules out the stated rules for supplying maps. It leaves open a conversion using unrestricted preprocessing, sufficient hidden placement information or a different treatment of the tested laws. It neither establishes nor contradicts a growing saving for the fixed K3 family from ordinary size alone.

## Verification and comparison

[Local.lean](Local.lean) checks the certificate inclusion, change-event term and forced-value implication. [Order.lean](Order.lean) includes the integer bound from directed edge counts to pair counts. At trust zero in Lean 4.19.0 these results use only subsets of `propext`, `Classical.choice` and `Quot.sound`. [local.py](local.py) checks all 65,536 four-input truth tables. Of 678 with certificate complexity at most two, 608 depend on more than two inputs. For all 678 it checks the sensitive-edge inequalities, the forced-value condition and (12). A second control takes the 16 affine binary words on eight positions, of strength three. Neighboring cyclic differences preserve the membership label between the two supports. The 3,840 independent pairs give 7,680 rises. Output entropies on the full cube, code and complement are $7$, $3$ and $`\log_2 120`$ bits respectively. The finite controls do not test the asymptotic DNF estimate. Embedding, probabilistic method, transfer of sensitivity, entropy and size bounds are hand arguments.

This test combines the [ordered comparisons and incidence precedents](order.md#verification-and-scope) with the short certificates, the classical DNF bound and the random-order coding argument above. The latter is used as an information inequality for a fixed map. The graph construction adapts [LIMIT](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/layers.md#keeping-one-edge-per-bit) and [CHECK's one-edge analysis](https://github.com/amcnamara/research-complexity/blob/431647dec11bdb30d7b8823c15a903dfa3833dff/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-layers/review.md). Here two mutually exclusive flags force a prescribed logical word. No increasingness of membership is assumed on the logical cube.

I checked the program index and historical searches for overlapping copies, ordered comparisons, entropy and coding, with some stale historical vectors. The academic index covers arXiv through 25 December 2026, S2AG CS through 10 November and Crossref links through July. Reference and citation searches included the Razborov and Bazzi DOIs, [the earlier coding lemma](https://doi.org/10.1109/SFCS.1997.646146), arXiv 2608.07611 and 2612.00464 and the Fathi DOI. Citation coverage is partial, with missing recent links and an unrelated S2AG title for 2608.07611. I checked the actual Sheshadri v2 and Kardeş v1 preprints and Fathi working paper against the [ledger digests](https://github.com/amcnamara/research-complexity/blob/1ab3c05579bf27d0278ff0c39805a40fb34cb174/metrics/2026-12-25-circuits/documents.tsv), and used the primary PDFs linked above for the DNF and fiber arguments. Later revisions, priority and independent review of the combined argument remain open.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-overlap
python3 -B "$dir/local.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Local.lean")
node graph/github_math.cjs "$dir/local.md"
```
