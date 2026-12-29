# Why a bound on every jump fails

**PREFIX · circuit · candidate.** A run with bounded **mean** jump and one with **every** jump small are different targets. One extra NOT and at most $`2(k-1)`$ binary gates suffice to obstruct the latter across **all adaptive choices**. The number of visited short prefixes need not change at all.

Keep the [brief](../../../../SPRINT.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`. The labelled Lift2 split graph, link trees, ordered requests, matching, constants and singleton charge on the first core vertex stay fixed. With $P=16v$ tuple ports, accept all supersets of coherent global binary edge-address assignments and reject all subsets of tuple words allowed by common two-entry edge tables at the prescribed local parities. Other answers are free. All circuits are deterministic nonuniform with physical binary AND and OR and unary NOT counted once, including complements and shared producers. Inputs, constants, wires, fan-out and depth are free. Write $`\ell=\log_2 P`$.

## A gap at any scale

Fix a separator of size $s$ with $k$ NOTs, a topological order and an integer $`1\le b\le k-1`$. Put $`H=2^b`$. Read the actual NOT **inputs** as a binary integer $p$, most significant bit first. We can retain the decision on every input and force a unique order of the new NOTs. The new word is

```math
 p'=2H\lfloor p/H\rfloor+(p\bmod H). \qquad (1)
```

Write $`z_i`$ for each successive original producer, updated to use the true outputs of the preceding modified gates. Between each pair of consecutive original NOTs form the OR of the earlier gate's input and output. Feed the next NOT its original producer AND this tautology. At the particular boundary after $`k-b`$ gates, negate the tautology once, then use OR of this zero and the next producer instead of AND with one. Original uses of the NOT outputs stay in place. Induction gives the original bits with a zero inserted at the boundary. Each gate depends on its predecessor.

For $`b\ge1`$ the cost is $`s+2(k-1)+1`$, including the extra NOT. No existing shared gate is copied. The zero is redundant and can be removed by redesign. This is a result about actual implementations. A claim about all optimal or simplified circuits would need a different example.

In (1), distinct successive groups of $H$ possible values are separated by a difference of at least $H+1$. Consequently **any** strictly descending list with each jump at most $H$ has length at most $H$, including its start. This holds even for subsequences and arbitrary scores. In particular it holds for every product chosen after seeing the circuit and the rule [largest positive below the negative maximum](../l3-prefix/switch.md). Any increasing integer re-encoding preserves that rule, the maximizing witnesses and all ties on any fixed product. It also preserves the required strict descent. Here the first $`k-b`$ bits stay unchanged. Every score at or above that boundary in the prefix tree thus keeps its empirical average and uniform mean. For a descent of total span $S$ the new span is at most $`2S+H-1`$, since the difference of the endpoint residues has magnitude at most $H-1$.

## Two quantifiers

* For the [width-four implementation](../l3-prefix/prefix.md) at `77502b1a38b160fc759a7eb50fb447cf271af927` or [width seven](../l3-window/proof.md) at `eeb35dde75116c6810c5b5b0054146a5b5e6c319`, $`s=O(P^6)`$, so the modified circuit fits $`P^8`$ eventually. Its NOT count is at most $`\lceil\ell\rceil-15`$ or $`\lceil\ell\rceil-16`$, respectively. Choose $`H=2^{\lfloor\log_2\ell\rfloor}`$. Every run of more than $H$ words has a jump larger than $H$. Nevertheless, the [consecutive walk](../l3-prefix/switch.md) at `86776e03576e6c0ac760925189493f018671a5f0`, with width substitution as in [the menu note](../l3-prefix/menu.md) at `ddaa00813d6ea76f65071e01ae413d937232889c`, keeps its short-prefix score and has mean jump at most $`2+(H-1)/m`$ for $m$ steps. This uses the Lift2 packing, Index lifting and rational degree premises for hard copies. These implementations have $`2^k=\Theta(P)`$.
* **If** there is a family with $`2^k=o(P)`$ and $`s+2k-1\le P^8`$, the modified family still has $`2^{k+1}=o(P)`$ and meets the same cap. Under the three lower premises $`2^k=\Omega(P/\ell)`$, so this choice of $H$ is available eventually. With just $`s\le P^8`$, the calculation gives $`P^8+O(\ell)`$, hence any fixed larger exponent eventually. The obstruction at the literal cap for low-NOT families **without** that slack is open. We do not assume any such family exists.

The [confirmed minimum obstruction](../l3-review-scores/review.md) at `e8713b59ef213d360fcd3c6f27811af71c4006ab` concerns large jumps at **every** step of another rule. The present example forces occasional large jumps for every selection. It gives no obstruction to a high score or a small mean jump.
