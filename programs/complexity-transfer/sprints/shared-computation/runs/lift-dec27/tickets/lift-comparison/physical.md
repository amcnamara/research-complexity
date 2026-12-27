# Receiving the sharper gate bound and testing typical label counts

The supervisor's uptake of the [partition comparison](comparison.md) matches [MERGE's later handback](../../results/lift-completion.json) at `3f43759cd3e9d1570f22db493886a18b62ac1db9`. Use its [equation (20) and protocol](../lift-completion/sharing.md) to upgrade the physical cost in the first comparison. The new mean-label conclusion below uses an additional argument with a **bounded** number of blocks. The original partition estimate for a nearly full set of rejected columns alone does not supply that conclusion.

## Directional cost

Let $s$ count pieces in a partition of the row support times all rejected columns into rectangles, each witnessing a rail offered by the row and absent in the column. Suppose [equation (2)](comparison.md) gives $`\log_2 s=\Omega(N)`$ for every such partition. In particular this holds if $`A p\le1-\gamma`$ for a fixed $`\gamma\gt0`$ and $`A r_{d+1}=2^{-\Omega(N)}`$. It holds for the $`o(N)`$ block comparison at exponentially rare acceptance.

Count the $g$ physical binary gates of the used circuit and put $`e=\sum_v\max(0,\mathrm{fanout}(v)-1)`$ on binary gates alone. Count wires into two input ports separately. A result used twice contributes one extra use. Inputs and constants are free in $e$. Under [Dymond and Tompa, Waterloo report CS-83-08, section 2, Lemma 1, printed pages 2–3](https://cs.uwaterloo.ca/research/tr/1983/CS-83-08.pdf#page=4), MERGE constructs partitions satisfying

```math
 \log_2 s \le O(1+g/\log_2(g+2)), \qquad
 \log_2 s \le O(1+e/\log_2(e+2)+\log_2(g+2)).
```

I checked the rules and lemma on the report pages. The graph premise concerns total placements on a finite bounded-indegree acyclic graph. At a move the challenged vertex stays or changes to one of the newly marked vertices. Having all predecessors already marked ends the game. MERGE uses the earliest topological discrepancy as the challenge, sending both truth values for each placement. A change of earliest discrepancy is necessarily to a new mark, so the transcript respects that rule. At the end a nonsource discrepancy would imply a still earlier discrepancy on a marked predecessor by monotonicity. The identified source has the correct direction. A circuit with at least one gate has at most $`2g`$ used sources. Applying the lemma to the full graph gives the first estimate.

For the second, stop the private formula at references to shared gates. Each shared gate contributes at most twice its extra uses in references, so there are at most $`2e`$ references in total. As in MERGE, a formula connecting $j$ references has $`j-1`$ branch locations and at most $`2j-1`$ chains once the private side trees are put aside. Each chain with entering value $z$ is the monotone map $`f(0)\lor(z\land f(1))`$. Treat its two private formulas as sources, and similarly for a whole formula with no references. The graph now has $`O(1+e)`$ vertices. After the common source is identified refine that transcript by the ordinary descent in a private formula with at most $`g+1`$ leaves. A fixed transcript always defines a rectangle because both parties' messages are separate functions of their own inputs and the public prefix. Thus the construction needs no distribution assumption. Its output has precisely the legal rails of the partition bound. This is a check of the transfer, with the graph argument credited to MERGE.

Consequently

```math
 g=\Omega(N\log N),\qquad
 e=\Omega(N\log N)\quad\text{if }\log_2(g+2)=o(N).
```

Indeed $`x/\log_2(x+2)=\Omega(N)`$ implies first $`x=\Omega(N)`$ and then the stated bound. This also upgrades the conclusion for $`s_0`$ in the bounded-arity mask conversion of [the first comparison](comparison.md) to $`s_0=\Omega(N\log N)`$ under the same assumptions. The simulation addresses physical gates even for a graph that was not obtained from that conversion. It gives no exponential physical lower bound.

## An additional estimate for a bounded number of blocks

To use a partition after deleting a small **constant** fraction of either side, it is useful to have a constant bound on the whole signed bilinear form. A bound of $`2^{o(N)}`$ need not suffice. Here is a separate calculation in the case of at most $m$ blocks for a **fixed** $m$. As in the [orbit bound](comparison.md), assume the cap through linear $K$ and agreement with the within-block symmetrization $`\sigma`$ on sign moments through $`2d`$ to error $`\epsilon`$ zero or exponentially small. We choose $`d=\lfloor\tau N\rfloor`$ for a sufficiently small fixed $`\tau\gt0`$ within this range. Use the given row law $`\nu`$ itself. All formulas in this part refer to it.

Let $`n_i`$ be the block sizes. Call a mask good if in every block with $`n_i\ge B_0=\lceil64m/\eta^2\rceil`$ it erases at least $`\eta n_i/4`$ sites. Such masks have probability at least $`1/2`$ for large $N$. Indeed in each large block the hypergeometric count has mean at least $`\eta n_i/2`$ and variance at most $`n_i`$ by nonpositive pair covariances. Chebyshev and the union bound suffice. Write $`\pi_G`$ for the mask law conditioned on goodness followed by the original uniform signs on live sites. All survival probabilities are now at most twice their original values.

**Norm on the surviving positions.** For every good mask with live set $L$ and every polynomial $P$ of degree at most $d$ depending only on $L$,

```math
                  \mathbb E_\nu P^2\le B\mathbb E_u P^2,\qquad B=O_{m,C,\eta}(1).
                  \qquad (1)
```

Here $u$ is the uniform sign law. To prove (1) consider a pattern on $L$. In each block let $`D_i`$ be its **observed** absolute imbalance, and let $`h_i`$ denote the number of erased positions in the block. If $`\sum_i D_i\le K`$, first prescribe just $`D_i`$ of the observed majority signs in each block. This costs at most $C$ relative to uniform under $`\sigma`$. The remaining observed pattern in each block is balanced. Conditional on the first prescription, the law is still invariant on the unfixed positions within each block whenever the conditioning has positive mass.

Fix now the total number $k$ of plus signs on $`n=n_i-D_i`$ unfixed positions in one block. The relative probability of the required additional balanced pattern on $`n-h_i`$ positions, compared to uniform, is

```math
 \frac{2^{-h_i}\binom{h_i}{\,k-(n-h_i)/2\,}}{2^{-n}\binom nk}
 \le \frac{2^{-h_i}\binom{h_i}{\lfloor h_i/2\rfloor}}{2^{-n}\binom n{\lfloor n/2\rfloor}}
 = O\!\left(\sqrt{\frac{n+1}{h_i+1}}\right).
 \qquad (2)
```

Indeed, writing $`a=(n-h_i)/2`$, the ratio of consecutive nonzero terms, at $`k+1`$ versus $k$, is $`(n-a-k)(k+1)/((k-a+1)(n-k))`$. The numerator minus denominator is $`a(n-2k-1)`$. Central binomial estimates give the last bound, also for empty blocks. On a good mask this is bounded in terms of $`B_0,\eta`$ alone. Given all unfixed counts, assignments are a product of uniform slices by invariance. Take the product bound and then average over counts. Thus the density of every such observed pattern is bounded by a constant without any factor growing in $N$.

When $`\sum_i D_i\gt K`$, apply the large-imbalance part of the [orbit estimate](comparison.md) to the **projection on $L$**. If $`|L|\lt K`$ this case is absent. Otherwise the exceptional mass under $`\sigma`$ is at most $`C(N+1)^m e^{-K^2/(4N)}`$. The supremum estimate on $`P^2`$ and the $`\epsilon M_d`$ moment error from that same calculation now prove (1).

**Using the bound.** Let $T$ be the flat signed kernel through degree $d$. Its total mean is one under $`\nu\times\pi_G`$. For functions $`f,g`$ of the separate inputs we have

```math
                |T(f,g)|\le\sqrt B\|f\|_{2,\nu}\|g\|_{2,\pi_G}.
                \qquad (3)
```

For fixed $J$, integrate the kernel against $`g(J,y)`$ in the live signs. This gives a polynomial on $L$ whose uniform squared norm is at most the conditional squared norm of $g$, by Parseval. Apply (1), then average and use Cauchy–Schwarz. For a legal rail rectangle we instead use (1) of [the earlier comparison](comparison.md) on all positions with $`A=2^{o(N)}`$. The factor two for conditioning the mask makes the squared rectangle cost at most $`A r_{d+1}=2^{-\Omega(N)}`$ times its mass. The estimates serve different purposes.

In particular if each side has lost at most $`1/(64B)`$ of its mass under $`\nu`$ and $`\pi_G`$ respectively, its remaining product has signed integral at least $`3/4`$ by (3), removing first the missing rows and then the missing columns. Any partition there into disagreement rectangles must still have exponentially many pieces.

## Consequence for the number of matching labels

Use [MERGE's equation (33)](../lift-completion/labels.md), now with the bounded-block hypotheses just proved and $`p\le2^{-cN}`$. For a cover of the rows times the rejected columns let $`L_i`$ count rectangles of rail label $i$, $`p_i`$ the probability that at least one matches, and $`\mu_*=\sum_i p_i`$. These probabilities use the original row law and **the original column law conditioned on rejection**. Let $`L_{\rm total}=\sum_i L_i`$. Then

```math
 \sum_i\min(1,\sqrt{L_i p_i})=\Omega(N),
 \qquad L_{\rm total}\mu_*=\Omega(N^2).
```

For each label mark the cheaper side of the still unmarked part of each successive rectangle. Within this label these remaining products are disjoint since each time one whole side is marked. The sum of marking costs is at most $`\sqrt{L_i p_i}`$ by Cauchy–Schwarz. Marking all rows is another option at cost one. Each party privately lists positions of its marks. The expected total length $w$ is bounded by the displayed sum. Every pair has a legal disagreement in the union of its lists.

If $`w=o(N)`$ along a subsequence, discard rows and rejected columns with lists longer than $`512B w`$. By Markov each loses at most $`1/(512B)`$ under the laws used to count matches. Return to $`\pi_G`$ on columns, also discarding accepted columns. The missing column mass is at most $`2(p+1/(512B))\le1/(64B)`$ for large $N$. The remaining product therefore requires exponential partition size. Yet both lists can be sent with $`o(N)`$ bits by subset encoding, and exchanging the symbols there takes another $`o(N)`$ bits. This gives a partition with $`2^{o(N)}`$ pieces, a contradiction. The second inequality follows by Cauchy–Schwarz over labels.

On each input pair take separate accepting and rejecting proofs in a monotone circuit. For each wire from an input rail into a gate the event that both proofs use that wire is a rectangle. These rectangles cover since at a jointly reached OR the true proof can choose and the false proof takes both, and at an AND the roles reverse. Each such common wire certifies its own label. There are at most $`2g`$ wires. Thus $`g\mu_*=\Omega(N^2)`$ for the mean number of different rail labels on common **input wires** in this convention. The argument uses an actual bounded-block estimate, so the mean-label conclusion is **not** asserted here under the $`o(N)`$ block hypothesis alone.
