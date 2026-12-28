# One matrix meets both costs

**CHECK · compare · confirmed for the assigned statement.** For every sufficiently large integer $w$, let $`L=\lceil\log_2 w\rceil`$, $`r=2^{17}wL`$ and $`p=2^{50}wr`$. The pinned proof supplies a single binary matrix $A$ of rank $r$ and size $`r\times p`$. Its transpose has an acyclic linear circuit of absolute bounded degree with $`O(p)`$ vertices plus wires on all inputs. Exact full row rank of the enabled columns on all $p$ independent Boolean inputs costs **strictly more** than $`2^w`$ physical binary AND or OR gates. Both statements allow nonuniformity.

## Which proof I checked

The post-freeze assignment specifies `l2-rank-source` at `71465bd935efcdfcddaec5341b0a74065b52b81e`. I read both files with `git show` and checked their SHA-256 digests against the complete default pin.

| Source | SHA-256 | Scope |
| --- | --- | --- |
| [rank.md](https://github.com/amcnamara/research-complexity/blob/71465bd935efcdfcddaec5341b0a74065b52b81e/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-rank-source/rank.md#L3-L70) | `d709433096d23500d7e09c5fb4c2c1aca015b06fe183079d60241f7508e3837c` | Both assigned clauses |
| [bases.md](https://github.com/amcnamara/research-complexity/blob/71465bd935efcdfcddaec5341b0a74065b52b81e/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-rank-source/bases.md) | `0f9c4b44b28c0043d4db8727ec9e5d1261d2152731fb4314378a0301458d0665` | Separate claims, unused |

I froze the adverse test and exposure at 00:43:17 UTC on 28 December 2026. Earlier reviews had exposed me to the binary Reed–Solomon lower bound, its basis and wire accounting, one-witness projections, rank and slope arguments, and several related comparisons. The [review record](../../results/l2-check-rank.json) gives the full disclosure. I had not opened the parent proof when selecting the test. After freezing I read the deferred material, saw public information about the two issues of encoding and compression, and consulted the literature, including Sheshadri. The prior exposure was substantial. I derived [a different encoder](doubling.md) and [a separate gate argument](compression.md) before opening the pinned files. The two proofs share ideas from the literature.

## Encoder and rank · confirmed

**External input.** [Drucker and Li, arXiv:2402.00378v1, pp. 4, 8 and Corollary 3.14 on p. 16](https://arxiv.org/pdf/2402.00378v1#page=16) supply a binary XOR circuit on $p$ inputs with $`32p`$ outputs, weight at least $`4p`$ on every nonzero input and $`O(p)`$ wires. I checked the model and conclusion in the PDF with SHA-256 `e1b38e87610f70746adee0cf86309a39e30778520208c491d3bc4021c342fe5b`. I take the construction theorem as given. Unbounded degree in that theorem is harmless here because it bounds wires. Its depth guarantee is unused.

**Same matrix.** For the fixed encoder, sample one of its coordinates uniformly with replacement for each new output and independently retain it with probability one half, writing zero otherwise. On any fixed nonzero input the sampled bit has probability in $`[1/16,1/2]`$ of being one. The extra coin matters even on an all-one codeword. Distinct draws are independent before fixing this circuit, including the possibility of repeated samples.

Write $`B=T_pJ`$ with $J$ the padding and $`H=T_r`$ with independent sampling. Then $B$ and $`H^{\mathsf T}`$ both have shape $`p\times r`$. For $`A^{\mathsf T}=B+H^{\mathsf T}`$ there are two bad events.

1. Given $H$, each nonzero $z$ sees independent bits of $`Bz`$ with a fixed vector added. Their success probabilities after the flips are still at least $`1/16`$. If the resulting weight is $U$, Markov's inequality on $`2^{-U}`$ charges at most $`2^{p/256}(31/32)^p`$ for $`U\le p/256`$. Since $`(31/32)^{32}\lt1/2`$, summing gives at most $`2^{r-7p/256}`$. Outside this event $`A^{\mathsf T}`$ is injective and every nonzero row combination has weight above $`p/256`$.
2. Given $B$, for nonzero $y$ of weight at most $`404w`$ the equation $`Ay=0`$ asks $`Hy`$ to equal a fixed vector. Its probability is at most $`(15/16)^r\le2^{-r/16}`$. The number of such $y$ is bounded by $`p^{404w+1}`$. With $`L\ge4`$ the exponent margin satisfies

```math
 r/16-(404w+1)\log_2 p
 \ge w\big(8192L-405(67+3L)\big)
 \ge 773w .
```

The bounds hold for every value of their respective conditioning variables. Average each separately and add. Their sum tends to zero. This resolves the main competing explanation that cheap encoding forces short dependencies, or that the two properties might hold only for different matrices. Once a successful sample is fixed, every set of at most $`404w`$ labelled columns is independent. In particular no zero column, repetition or four-column parallelogram survives.

**All sites and wires.** Give each output its own wire and terminal before transposing. For any input and output pair the coefficient is the parity of directed paths, by induction on the XOR circuit. Reversal with summation at each vertex preserves these path counts with endpoints exchanged, even at a shared gate. Repeated draws on the same site contribute separate incidences. Prune unused sites. Isolated zero outputs can use distinct zeros at unit cost. Splitting a sum or a branch of degree $a$ costs $`O(a)`$ vertices and wires, so summing over incidences, separating incoming sums from outgoing branches and subdividing parallel wires still costs $`O(p)`$. Include two copies of the encoder, input sites, padding, samples, all copies and zeros, $p$ final XORs and $p$ separate terminals. This gives binary fan-in and fan-out and an absolute linear bound. The two arms are acyclic and meet only at the final sums after copying the source bits. The fixed circuit computes the map on every $z$.

## Exact monotone gate bound · confirmed

**External input.** [Sheshadri, arXiv:2608.07611v2, Lemma 14, p. 24](https://arxiv.org/pdf/2608.07611v2#page=24) applies with integer $`k=w`$ and $`R=2^{25}w`$, meeting the stated threshold with equality. For each family of $i$-sets, $`1\le i\le 2w`$, it supplies covering terms of size at most $i$, at most $`\binom{i}{j}R^j`$ of size $j$. For each unbiased $`404w`$-wise independent law the gain event for **the whole layer** has mass at most $`2^{-90w}`$. I checked the statement and rederived this case below. The distributions in [Cavalar et al., v1, Definition 4.7 and nearby lemmas](https://arxiv.org/pdf/2512.19515v1#page=25) and the gate argument in [Sheshadri, Section 8](https://arxiv.org/pdf/2608.07611v2#page=26) are methodological antecedents. Their final lower bounds are not premises here.

**Two laws.** Follow the parent's notation. A uniform set $Y$ of $`h=256r`$ labels need not span. Rank failure puts all $h$ selected labels in the kernel of some nonzero functional, whose support among the columns has size greater than $`p/256`$. Sampling without replacement bounds the failure probability by $`2^r(1-1/256)^h\le(2/e)^r\lt1/2`$ for these dimensions. For a fixed $j$-set its inclusion probability is zero for $`j\gt h`$ and otherwise at most $`(h/p)^j`$ by multiplying successive probabilities. No conditioning on success enters this bound.

For $Z$, keep the zero functional in a uniform draw from $`\mathbb F_2^r`$. Evaluation on any $`j\le404w`$ distinct columns is a surjective linear map to $`\mathbb F_2^j`$. Its bits, and hence the indicators of vanishing, are jointly fair and independent there. Only the zero functional gives full rank, with probability $`2^{-r}`$. Dropping it would invalidate the exact fair marginals, as [the finite controls](checks.md) illustrate.

**Propagation and strictness.** When $`w\ge2`$, each variable has width below $w$. Use the empty family for false and the empty term for true. Union of terms for OR and pairwise set union for AND give width at most $`2w-2`$, even with repeated wires. Remove duplicates, keep the empty term, cover each nonempty layer and discard terms of size at least $w$. On $Y$, before deletion the covering terms can only add acceptance. The loss at one gate is at most

```math
 \sum_{i=1}^{2w}\sum_{j=w}^{i}\binom ij(Rh/p)^j
 \le 2^{-17w}\sum_{i=1}^{2w}2^i
 \le 2^{1-15w}
```

since $`Rh/p=2^{-17}`$. On $Z$, deletion can only reduce gains. Union over at most $`2w`$ layers costs $`2w\,2^{-90w}`$ per gate. A separate miss estimate per core would not justify this bound.

Fix one approximation at each physical gate before drawing either input. If the true output is one but its approximation is zero, follow a loss to an earlier gate unless it is local. The analogous argument for gains reverses the order. Monotonicity gives both statements and the topological level decreases. Exact input and constant nodes terminate without error. Thus arbitrary sharing, depth, fan-out and free wires cost no extra events. [Shared.lean](Shared.lean) formalizes the two steps of this argument.

With at most $`2^w`$ gates the final DNF accepts $Y$ with probability at least $`1/2-2^{1-14w}\gt0`$. It has a term of size at most $`w-1`$. On $Z$ this forces acceptance with probability at least $`2^{1-w}`$, even for an empty term. Yet exactness gives the upper bound

```math
 2^{-r} + 2^w(2w)2^{-90w}
 \le 2^{-2w}+2^{-88w}\lt 2^{1-w},
```

using $`2w\le 2^w`$. Hence equality at the stated cap is impossible. The laws test a total exact circuit. They give no claim for a circuit allowed errors on individual inputs.

## Rechecking the simultaneous estimate

Here is a check of the cited Lemma 14 at exactly the spread required by the parent. It uses Sheshadri's tight sets and [the fair-bit comparison](comparison.md). The independent proof in [compression.md](compression.md) has a larger spread budget. Its choice of $`2^{14}/R`$ per trial at this smaller $R$ would exceed the product sampling budget across the trials.

In a layer of distinct $i$-sets take an inclusion-maximal subfamily subject to at most $`R^{i-|S|}`$ members containing each $S$ of size at most $i$. Use the sets meeting this bound with equality as cores. A chosen member is itself tight. Each omitted member contains some tight set because all capacities are integers. There are at most $`R^i`$ chosen members. Counting their incidences with tight $j$-sets gives at most $`\binom ij R^j`$ such cores. For a tight core the uniform law of the residuals of chosen members containing it has containment probabilities bounded by $`R^{-|S|}`$, by taking the ratio of the capacity at the enlarged core to the tight count. A set meeting the removed core has containment probability zero.

For this residual law apply the [fragment counting argument](compression.md#a-product-sample-hits-a-spread-family) with the following parameters. At current width $k$ use trial density $`64/R`$. Since the discarded remainder has size at least $`(k+1)/2`$, the expected discard is at most $`2^k64^{-(k+1)/2}=2^{-2k-3}`$. Threshold $`2^{-k-1}`$ gives failure at most $`2^{-k-2}`$. With $`\lceil362w/k\rceil`$ trials per width, at most $`2w`$ stages and reciprocal widths summing to less than two, the total miss probability is at most $`2w\,2^{-362w}\le2^{-360w}`$. The total trial count is at most $`726w`$, and $`726w\cdot64/R\lt1/256`$. This justifies the miss bound on an independent product sample of density $`1/256`$.

Thin a product sample of density $`1/128`$ to red as in the independent proof. A satisfied core survives at cost at most $`2^{2w}`$ in the probability comparison. Conversely, after seeing red alone, use any one contained core. Outside red the remaining independent inclusion probability is $`1/255`$. This suffices to hit its residual law. Thus the product gain probability is at most $`2^{2w-360w}`$, without counting the possible cores. The [comparison](comparison.md) at width $`2w`$ gives gain probability at most

```math
 2^{236w+1+2w-360w}+2^{-740w}\le 2^{-90w}
```

under the law of $Z$. This verifies the needed instance of the second external input by hand.

## Cross-checks and limits

* [The independent construction](doubling.md) starts with dense linear forms on blocks, then doubles the number of coordinates by random parities. It avoids the Drucker–Li premise. The [independent lower bound](compression.md) conditions the positive law on full rank and picks cores based on that law. Its final DNF may have terms of size $w$, so it uses a smaller acceptance floor than the parent. I checked the required fair case of Sheshadri's Theorem 8 following his proof. This is a second derivation of the assigned existence statement, with no need for an unproved complexity assumption.
* [The pre-pin tests and Lean coverage](checks.md) separate arithmetic, small controls and formal lemmas. Run `python3 -B audit.py` in this directory to repeat [the parent-specific tests](audit.py). They check 128 transpose pairings and eight sums with repeats, padding, zeros and cancelling paths, all 64 families of pairs on four labels at small integral capacity, 22 ceiling cases through $`2^{1024}+1`$ and exact sums of the local loss bounds for $`2\le w\le32`$. These exercise identities. The asymptotic probability and circuit arguments remain hand proofs.
* I also checked citations and references in the local academic index for Drucker–Li under both arXiv and [the conference DOI](https://doi.org/10.1007/978-3-031-49193-1_30). I used the specified preprint for the wire model. [Search coverage and other comparisons](checks.md#comparison-with-earlier-work) leave priority unresolved.

I found no missing inference in either assigned implication under the stated inputs. The encoder cost alone does not imply this monotone lower bound. The comparison needs both row distance and independence of small labelled column sets in that very matrix. A transfer to a host or a model with negations would still require a reduction preserving the full input domain and charging the receiving resources. This verdict excludes those transfers, uniform construction, other parameter families, optimality of the logarithmic factor and all later source revisions.
