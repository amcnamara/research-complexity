# Exact compatible squares at fixed bond and unrestricted range

**Confirmed** for both assigned cases of [`cr-free-range`, equation (1) with every vertex marked](https://github.com/amcnamara/research-complexity/blob/a97a9ffb9f41b6ef433508a7bf5a3e7cbe995780/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-free-range/edges.md) at `a97a9ffb9f41b6ef433508a7bf5a3e7cbe995780` on main. I recommend recording the two upper bounds under [simulation](../../../../../../OBLIGATIONS.md). The full argument is a hand proof with parts checked in Lean.

## Verdict

Fix an integer $`r\ge2`$. On $`n\ge2`$ Boolean leaves of a rooted full binary tree, take nonnegative real tensors with hidden dimensions at most $r$ on the edges and a bit input at each leaf. Zeros are allowed. There is no positive-entry ratio bound. Let $P$ sum the products of entries over all hidden assignments. For the following choices of $`\beta`$ a single signed real square list satisfies

```math
 P(x)=\sum_{j=1}^J f_j(x)^2\quad\text{pointwise},\qquad
 \text{total expanded edges}\le 2^{O_r(n^\alpha)},\qquad
 \alpha=\frac{1}{2+\log_r\beta}.
```

| Source tree | Base $`\beta`$ |
|---|---|
| Arbitrary | $`(1+\sqrt5)/2`$ |
| Internal vertices form a path, including a root in its interior | $2$ |

All amplitudes use smooth sums, unary tables and products over disjoint scopes on **one** freely redesigned binary tree. [The edge calculation](proof.md#charging-every-edge) includes the amplitude computation, output length, explicit compiled self-products and final links. The result is structural. It gives no construction time, precision or inference guarantee.

I found no failed implication in these two claims. The [additional results](https://github.com/amcnamara/research-complexity/blob/a97a9ffb9f41b6ef433508a7bf5a3e7cbe995780/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-free-range/return.md) on marks, scalar estimates, substitution and coupled arms are outside the verdict. General polynomial simulation remains open here. For example, a sharper conclusion via this proof would need to control the outer assignments and the matrix orders together while avoiding exponentially large terminal tables.

## Audit of the original argument

I verified all 16 default file hashes and checked the portions used by the two stated cases. I froze the competing test and exposure on 26 December 2026 at 09:23:22 UTC, before opening new state or evidence for this review. I had reviewed [the bounded-range construction](https://github.com/amcnamara/research-complexity/blob/c81ba0cdc223e095732b1c2371513354502855a9/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-joins/review.md) and had seen program summaries and leads on range and chain restrictions. This is a continuing review with that prior exposure. The [public record](../../results/cr-range-review.json) gives the freeze and pin.

**Last two cuts.** In [the centroid argument](https://github.com/amcnamara/research-complexity/blob/a97a9ffb9f41b6ef433508a7bf5a3e7cbe995780/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-free-range/edges.md#a-depth-bound-with-marks-anywhere) take $a$ vertices and threshold $`b\ge6`$. The largest branch has size $`x\le a/2`$. Put $`t=1/\phi`$ with $`\phi=(1+\sqrt5)/2`$. If $`x\ge t^2a`$, either part after one cut has size at most $`ta`$. Otherwise the detached side fits that limit, and a continuing remainder can cut off the second branch. There is such a branch since $`a\gt6`$ and the center counts once. The last two children have size at most $`t^2a+1`$. Subtracting two from their sizes gives at most $`t^2(a-2)`$ since $`2t^2\le1`$. The one-cut child also contracts in shifted size. A remainder that stops before the second cut need not contract by the same factor. Only **completed groups preceding the final group** on a descent need the contraction. Just before that final group the shifted size exceeds $`b-2`$. This gives depth at most $`2+\log_\phi((a-2)/(b-2))`$ when $`a\gt b`$.

**Path endpoints.** The nearest prefix at half has error at most $`3/2`$ since each internal site with its surviving leaves has size at most three. Both sides are nonempty when splitting. Subtracting three gives factor $`1/2`$ and at most one last cut. Each component containing internal sites retains an interval, regardless of the original root or exterior cuts.

**Rounding.** With $`c=\log_\beta r`$, $`d=2n-1`$, $`b=\max(6,\lceil d^\alpha\rceil)`$ and $`T=\lfloor b^{1+1/c}\rfloor`$ as in the parent, $`d\le b^{2+1/c}`$ and $`T\ge b^{1+1/c}/2`$. Thus $`d/T\le2b`$. Every initial part has at most $`2T`$ vertices by [the postorder cut](https://github.com/amcnamara/research-complexity/blob/a97a9ffb9f41b6ef433508a7bf5a3e7cbe995780/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-free-range/slice.md#two-levels-of-cuts). For initial parts exceeding $b$, either shifted ratio is at most $`4T/b`$ because $`b\ge6`$. Hence $`r^D\le r^2(4T/b)^c\le r^2 4^c b`$ for the maximum depth $D$, also valid at zero depth.

**One common tree.** Each later call inherits labels from at most $D$ secondary cuts along one descent. At a cut the two children receive the *same* new label. Multiplying independent sums here would introduce spurious cross terms. Recursing only on the structural pieces gives one product layout, including when some conditioned tables vanish. Suppressing pieces with no observed bits depends only on the cuts. The matrix budget $`1+\log_2 N`$ for order $N$ adds at sums and takes the maximum at products. The parent's order-two terminal inputs thus give budget at most $`2r^D`$. Literal roots of order one also work. Individual column norms alone would be inadequate at this step, as shown by [the control with two noncommuting matrices](proof.md#the-same-representation-at-every-split).

My [independent calculation](proof.md) replaces centroid depth estimates by an integer Fibonacci recurrence and an ordered prefix construction. It chooses both thresholds by one integer inequality and verifies the complete edge guarantee with no range-dependent ingredient.

## Exact checks and their limits

Run in this directory with Python 3.14 and the standard library.

```sh
python3 -B -W error cuts.py
python3 -B -W error compile.py
```

* [cuts.py](cuts.py) runs both cut rules on all 6,917 ordered full binary shapes with two through ten leaves, including 1,280 internal paths, and tests larger Fibonacci, complete and comb shapes with endpoint and interior roots. Small shapes use forced splits at threshold six. Exact integer comparisons include 192 rounding cases just below, at and above threshold floors. Among 69,051 terminal occurrences there are 32,857 with multiple incident secondary cuts and 1,008 with no visible input.
* [compile.py](compile.py) builds 62 small circuits with deliberate short thresholds to exercise the recursion. It records one split per scope throughout the signed amplitude graph and compiled squares. Each positive table root gets a formal symbol with only its square specified. Integer arithmetic therefore checks the cancellation exactly even at ties, zeros and positive ratios of $`2^{192}`$. All 4,456 tested words agree with a separate bottom-up contraction, including 1,772 zero outputs. Total counts across the cases are 17,404 amplitude edges, 1,669 outputs and 106,207 compiled edges including final links. The maximum matrix order was 256. The compiler encountered 2,084 pairs with a sum on just one side. These are finite checks.
* I also replayed the parent's `edges.py` and `slice.py`, including 16 full Gram identities, 192 depth cases and 540 shape and marking cases. The pinned edge script uses numerical depth comparisons. The separate check above uses integers.

[Range.lean](Range.lean) passed Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. In that environment use

```sh
lake env lean --trust=0 -DwarningAsError=true /absolute/path/to/cr-range-review/Range.lean
```

The three printed declarations prove existence of successive cuts on abstract rooted binary pieces, growth of their integer capacity and the analogous plan for lists of path groups. I replayed the six printed declarations in the pinned `Edges.lean` and `Slice.lean`, and the two [earlier matrix identities](https://github.com/amcnamara/research-complexity/blob/920affd4871ad26e48b977431fb8a757bc85bc3e/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-build/Lift.lean). Axiom reports use only subsets of `propext`, `Classical.choice` and `Quot.sound`. The initial partition, path-to-group reduction, tensor semantics, circuit construction, global edge count and asymptotics remain hand arguments.

## Scope against prior work

[Loconte, Mengel and Vergari, AAAI 2025, Definitions 1–4 and Section 6](https://ojs.aaai.org/index.php/AAAI/article/download/34100/36255#page=6) and [arXiv v3, Question 1](https://arxiv.org/pdf/2408.11778v3#page=6) ask for polynomial simulation of general monotone structured-decomposable circuits. I compared the indexed final text with the preprint. The upper bound here applies to Boolean fixed-bond sources and is still superpolynomial. The equal-scope compilation follows [Algorithm A.1](https://arxiv.org/pdf/2408.11778v3#page=11) with the [mixed-pair completion](https://github.com/amcnamara/research-complexity/blob/53fe687748feab72029df70c98ab5ecc5ab58c3d/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-scope/scope.md#edges-and-sharing). Products of unary Boolean tables can always be summed over the two letters.

The [older single partition](https://github.com/amcnamara/research-complexity/blob/c2bc923ad874277db32fc9a3329ed97e755e965a/metrics/information-dec20b/j20-coins-monotone.md#a-general-subexponential-upper-bound) gives a square-root power in the exponent at fixed bond. [Gray and Kourtis, Section 4.7.1](https://arxiv.org/pdf/2002.01935v4#page=16) explain how fixing an index moves its sum outside the network. For a related decomposition, [Parallel Edge Ranking of Trees, Lemma 3.4](https://arxiv.org/pdf/2610.12438v2#page=13) bounds a retained subtree and sizes of attached pieces. Here the needed depth is for successive single-edge cuts down to bounded pieces. [Shapiro, Theorem 7 and its doubling argument](https://bpb-us-w2.wpmucdn.com/u.osu.edu/dist/c/5162/files/2018/06/Constructions-1jdsyms.pdf#page=3) treats tensor and doubling constructions for composition formulas. I used the [earlier circuit matrix rule](https://github.com/amcnamara/research-complexity/blob/920affd4871ad26e48b977431fb8a757bc85bc3e/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-build/lift.md#construction) with explicit disjoint products and a full common scope tree.

I searched the program and historical indexes, semantic paper matches, public literature and citation records for compatible squares, edge ranking and tensor slicing. Coverage included S2AG CS dated 10 November 2026, Crossref to arXiv of July 2026 and arXiv metadata through 25 December. The lead preprint had 23 citing and 59 referenced S2AG records. The 26 December OpenAlex views for the preprint and AAAI DOI each had 33 citing records, with overlapping coverage. The AAAI DOI lacked an S2AG match. The slicing DOI resolved to the preprint entry. Coverage of recent versions and unindexed notes is incomplete. I found no correction affecting the conventions used above. Priority remains open.
