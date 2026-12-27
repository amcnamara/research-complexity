# Small cuts, and a wiring pattern that escapes them

Use the [same projection problem](reset.md) and disconnect query inputs as there. The obstruction here concerns paths, including through shared nonlinear gates. It has no assumption on layer order or on the meaning of an answer.

## Cutting a long recurrence

Suppose disjoint sets $`A_j`$ of raw positions, each of size at most $t$, together cover at least $`\alpha N`$ positions for fixed $`\alpha\gt0`$. From each $`A_j`$ all ordinary paths to observations meet a set $`C_j`$ of vertices. Suppose

```math
 \sum_j |C_j|=\epsilon N=o(N).
 \qquad (16)
```

Then $`Q/T\to\infty`$. This includes recurrences with arbitrary nonlinear functions, arbitrary answer feedback and $o(t)$ bits of state passed between consecutive stretches of $t$ fresh inputs in any order. Include in each cut its outgoing state, plus any direct observations in that stretch. Their total cost is $`o(t)\lceil N/t\rceil+d=o(N)`$. Here the meaning of state requires that all ordinary paths from the stretch to later uses go through it, apart from the observations already counted. Thus even the unfavorable sign of the two-step recurrence in [the first test](reset.md#long-dependencies-and-the-first-sign-failure) is settled for **the chain**, at arbitrary physical order of inputs. The result allows $o(N)$ further escape wires over all stretches.

For a proof put $`g=\lfloor\min\{(\epsilon+1/n)^{-1/2},\sqrt{B/t}\}\rfloor`$. Select each set independently with probability $gt/B$. The expected cut sum is $`\epsilon gT=o(T)`$. For a raw block the selected count $X$ has mean at most $gt$ and variance at most $`t\,\mathbb E X\le gt^2`$ since each summand contributes at most $t$. Ignore all selected positions in blocks with $X\gt 2gt$. As in [equation (5)](reset.md#sampling-two-sparse-partners-per-head), the expected cost is at most $`2\mathrm{Var}(X)/(gt)\le2t`$ positions per block. At least $`\alpha gT-2T`$ positions remain in expectation, always at most $2gT$. The selections with cut sum exceeding $T$ have probability $o(1)$ by Markov. Some other selection therefore retains $`\Omega_\alpha(gT)`$ positions. At least $`\Omega_\alpha(L)`$ blocks now have $`\Omega_\alpha(gt)`$ positions each.

Independently place $t$ ones at selected positions in each of these blocks. The other positions stay zero. This gives $`2^{\Omega_\alpha(T\log g)}`$ distinct tables in the product of the live sets by the sparse synthesis in [equation (6)](reset.md#sampling-two-sparse-partners-per-head). The true answers and the chosen cut values determine the observations by tracing any difference back to a varying input. Therefore $`Q+T\ge\Omega_\alpha(T\log g)`$, proving the claim. This is the selection method of the [supervisor's one-exit argument](../../reports/2026-12-27-085444-reuse.md#one-remaining-exit) applied directly to arbitrary cuts.

## A countermodel to three structural deductions

Here is a test of the **graph budget alone**. It has the right size and local width, private inputs, two exits, growing ancestry and one nonlinear reused update per interior site. Even after cutting arbitrary query inputs, the following three conclusions do not follow from these properties.

1. An ordered layout as in [the layered theorem](layers.md#the-class), even after allowing $o(N)$ arc exceptions.
2. A linear family of owners with only $`O(Nn^2)`$ comparable pairs as in [the supervisor's stronger sampling test](../../reports/2026-12-27-093944-sampling.md#decision-and-scope).
3. Small cuts as in (16).

In each block arrange the $B$ raw positions in $h$ rows of $w=B/h$ sites, where $h$ is the least power of two at least $`(\log n)^2`$. Give adjacent rows two independent uniform perfect matchings conditioned on no parallel edge. Make these choices independently at every transition. For a single site of an interior row write $u,v$ for its parents in the two matchings. Start with $`y_i=x_i\oplus a`$ in the first row where $a$ is a query returning the parity of that block. In subsequent rows take

```math
 y_i=(x_i\oplus y_u\oplus c_i)\land\neg y_v ,
 \qquad (17)
```

where $`c_i`$ are any fixed bits. Use XOR or its complement and the binary function AND with the second argument inverted. Observe the final row of each block. This costs $S=2N-N/h$, $Q=L$, one query layer, arity $B$, $N$ query pins and width $N/h=o(N)$. In the interior the additive exit is followed by a second exit for which a zero at the source enables the private bit. Thus test 2 of [the conditional reset](reset.md#where-the-ordinary-simulation-stops) fails, and the second exit is not additive. None of the internal update functions is reversible at all predecessor settings.

### Scarcity of small cuts

For one block and $`K=n^3`$, with probability tending to one every set of $`k\le K`$ sites spans fewer than $`3k/2`$ arcs, for $k\ge 1$. Indeed for specified tails and matching labels, the probability that $j$ arcs go to that set before conditioning on disjointness is at most $`(k/w)^j`$, by sampling without replacement in each matching. The conditioning costs at most a factor $`3^k`$, since a uniform permutation on $w\ge2$ letters is a derangement with probability at least $1/3$ by inclusion-exclusion and at most $k$ transitions are involved. A union bound over sets and choices of outgoing arcs gives

```math
 \sum_{k=1}^K \binom Bk 2^{2k} 3^k(k/w)^{3k/2}
 \le \sum_{k=1}^K (12e h\sqrt{K/w})^k=o(1).
 \qquad (18)
```

Now suppose $q\le t$ raw inputs in the block are separated from the last row by a cut of size $b$. A cut at a private raw input or the single-exit first gate of an update can be moved to its owner. Each observation sink may be moved to the observed site. This does not increase size. From the $q$ starting owners, let $U$ consist of all sites reachable without hitting the moved cut, including starting sites off the cut. No site of the last row lies in $U$. Take the last $`k=\min(K,|U|)`$ sites of $U$ in topological order. All $2k$ exits lead inside those $k$ sites or into the cut. For $k\gt0$, (18) forces $`2b\gt k/2`$. Thus either $b\ge K/4$ or $`q\le |U|+b\le 5b`$. The same conclusion holds for empty $U$. The cut graph has disjoint blocks. Summing per block shows that each group in (16) requires at least one fifth of its size in cut vertices. This rules out (16).

### Reachability

With probability tending to one every site reaches the whole row $`\ell=\lceil(\log n)^{3/2}\rceil`$ steps later whenever that row exists. For a reached set of size $k$ in one row, the next reached set is the union of its two images. Given the first image, the second is its image by a uniform derangement. The size gain $G$ has expectation $`k(w-k)/(w-1)`$, and $`0\le G\le b=\min(k,w-k)`$. Before saturation it has conditional probability at least $1/3$ of being at least $b/4$, since its expectation is at least $b/2$. Each such success either grows the size by a factor at least $5/4$ while it is at most half, or shrinks its complement by a factor at most $3/4$ thereafter. There is no regression. Hence $O(\log w)$ successes suffice.

Count steps after saturation as successes. For the number $Z$ of successes in $\ell$ steps, conditional multiplication gives $`\mathbb E 2^{-Z}\le(5/6)^\ell`$. The probability of too few successes is at most $`2^{O(\log w)}(5/6)^\ell=o(1/B)`$, enough for a union over starts. All later rows stay fully reached. Consequently in any set of $`\Omega(B)`$ positions in the block, $`\Omega(B^2)`$ pairs are comparable since at most $`2\ell w=o(B)`$ positions per site are in nearby rows. Any linear number of owners overall includes a linear fraction in a positive fraction of blocks. They yield $`\Omega(NB)`$ comparable pairs. Taking the same successful block graph in all blocks avoids any union over $L$. Almost every site has growing raw ancestry even with the answers fixed as formal sources.

### Assigning physical positions

Keep the graph fixed and place the $B$ raw positions by a uniform bijection in a block. There is a fixed perfect matching of sites from the first matching on transitions from even to odd rows, starting at row zero. Any candidate bin layout assigns a parity of the proposed layer number to each bin. Consecutive layers have opposite parity. The number of colorings of the physical positions thus obtained, over all allowed affine relabelings, is at most $`2^{J+m^2+m}=2^{o(B)}`$, with $J$ as in [the sampling test](sampling.md).

For each fixed coloring with $k$ ones the induced colors on sites are uniform among all words of weight $k$. If at most $`B/100`$ matched edges have equal endpoint colors then $`|k-B/2|\le B/100`$. The number of favorable words is at most

```math
 2^{B/2}\sum_{j\le B/100}\binom{B/2}{j}
 \le 2^{(1+h_2(1/50))B/2},
 \qquad (19)
```

where $`h_2`$ is binary entropy. Choose the exceptional edges and one bit per edge. The denominator $`\binom Bk`$ is at least $`2^{B h_2(0.49)}/(B+1)`$ in the indicated range, by the modal term of the binomial law with success probability $k/B$. Thus the chance of so few equal edges is exponentially small in $B$. Some labeling defeats all the layouts simultaneously. Use that labeling in every block. Removing $o(N)$ arcs or $o(N)$ bounded-degree sites cannot correct the resulting linear discrepancy.

## What this example settles

All three tests fail on this wiring and (17) prevents the direct sign-based reset. **It is not a bounded-ratio projection construction.** For example, fix two ones in the first raw row and set all other bits to zero. The initial parity is zero. In the second row toggle the two private bits whose second parents are the two ones. The parity stays zero, their owners stay zero and every observation agrees. Both words are sparse and live. The missing implication is from *actual projection recovery* to further restrictions on such wiring. Even a separate decision circuit would leave this failure of the listed signals unchanged.

The example only tests the stated criteria. In particular it makes no assertion that other tests of semantic invisibility must fail or that the signs $`c_i`$ produce a hard instance. The next test is to control how changing many scattered raw positions affects the later erased positions when the same bin feeds widely separated updates.
