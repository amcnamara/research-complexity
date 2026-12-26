# Extremal witnesses, mixed answers and global consistency

The [adaptive bound](progress.md#finite-theorem) survives two stronger kinds of query with the same $`S_0`$, point budget $T$ and two ranks per weight band. This matters for [Fathi's quota proof, Lemmas 7–8 and Theorem 9](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=9), where a pivot uses **extremal** witnesses. It also identifies what remains outside this obstruction.

Keep the set of **all** increasing rank functions with values in $`\{2j,2j+1\}`$ on band $j$ agreeing with the exact ranks already exposed. These are called completions below. There is at least one by the earlier extension rule. A reply may fix the ranks of additional points provided some completion realizes them. Keep all completions extending the updated record. Every previous answer stays true for all of them.

## Arbitrary tuple tests and extrema

Permit any question whether there is a tuple of inputs satisfying a condition on the tuple, the target values and their ranks. The domain can be arbitrary. Only the ranks in the tuple may enter that condition as new observations of the unknown rank. If **some** current completion realizes such a tuple, return it and expose the ranks from that completion. Otherwise return a universal negative at no exposure cost. Induction proves the promise above. A universally quantified query follows by complementing the condition. Thus a proposed counterexample to an order implication or a proposed path can be sought across the full cube. The cost is in the points actually exposed. The target values are those of the given $F$ throughout.

For the exact minimum over any nonempty set, minimize jointly over that set and the current completions. Fix the rank on a single attaining point. Every future completion agrees there and was already subject to that lower bound on the whole set. Maxima work the same way. In particular this permits testing whether any chosen NOT input is constant throughout a residual, reporting extremal ranks of all its yes and no inputs, and picking the next residual after these disclosures. It even permits arbitrary comparisons among the already exposed tuples. It does not expose a gate list. The queries need no computationally efficient implementation.

## Mixed positive separation

Write $`J_R(x)=2R(x)+F(x)`$. Ask about **any** two sets $X,Z$ with no positive separator of size at most $`S\ge S_0`$, including mixed output values in either set. The required reply is a pair $`x\in X,z\in Z`$ with

```math
J_R(x)\le J_R(z).
\qquad (5)
```

This is sound for an exact circuit of size $u$ when $`S\ge u+2`$, by the same frozen cuts. On yes against no this is a unit charge. The other three choices of answers yield the weak inequality $`R(x)\le R(z)`$. These extra weak arrows can also join charges. All arrow and point constraints must hold simultaneously.

In band $j$ let $U$ be the upward closure of earlier high points of this band and $D$ the downward closure of the low ones, both relative to the band. They are disjoint. The least completion $`R_-`$ adds one to $2j$ on $U$ only. The greatest $`R_+`$ adds one everywhere except $D$. Use $`G_j,H_j`$ from the [two local tests](progress.md#forcing-a-safe-reply) with all previously exposed points. On $U$ we have $`G_j=F`$, on $D$ we have $`H_j=F`$, and everywhere in this band $`G_j\le F\le H_j`$.

Build the auxiliary increasing score

```math
s(x)=4j+\begin{cases}
2+G_j(x)& x\in U,\\[0pt]
H_j(x)& x\notin U .
\end{cases}
```

It lies between $`J_{R_-}`$ and $`J_{R_+}`$ pointwise. In particular it is exact on all points forced so far. The local cuts at offsets one, two and three are $`U\lor H_j`$, $U$, $`U\land G_j`$. Here $U$ can be evaluated by the positive upward test on the whole cube before imposing the band. Clip on both sides with weight thresholds as before. This gives jointly nested tests, with values at flexible points allowed to have the wrong parity for $`J_R`$.

Refine $s$ lexicographically by weight. A cut at $(k,t)$ is the cut above $k$ OR the cut at $k$ AND the weight cut at $t$. Within the band of $k$ the needed adjacent local tests share their gates and the last successor may just be the next band boundary. Their cost together is at most $`2N^2+2T(C+N+2)+T(N+1)+16\le S_0`$ with $C$ as in [the local bound](progress.md#two-local-tests). This refinement only helps find a pair.

There must be $x,z$ with $`(s(x),|x|)\le (s(z),|z|)`$, or the cut at the minimum first-set score separates. Equal points give (5) immediately. Otherwise $`z\nleq x`$ by monotonicity of $s$ and the weight tie-break. Start with $`R_-`$. If $`z\in D`$ in its band, then $`J_{R_-}(z)=s(z)`$ and the lower envelope at $x$ suffices. Otherwise make $z$ high, raising just its upward closure in that band if needed. This preserves the old record since $z$ is below no old low there. It leaves $x$ unchanged and realizes $`R_+(z)`$. Consequently

```math
J_R(x)=J_{R_-}(x)\le s(x)\le s(z)\le J_{R_+}(z)=J_R(z).
```

Expose just $x,z$. The argument is uniform in the prior history. It works too for a prescribed relation of pairs if every lexicographic score of this range with cuts of cost at most $`S_0`$ must reverse some pair in the relation. An ordinary hard rectangle needs only the one-test separation premise.

An integer rank gap required by a hard cofactor follows with extremal witnesses. Return its minimum yes rank and maximum no rank by the first query rule. They must differ in the charging direction by at least one, since the second rule still admits a completion for a unit charge there and all completions respect the extrema. The two extremal witnesses themselves therefore work. Any polynomial list of such hard-set requests at once can be processed sequentially, retaining a common completion. This also holds when the later sets are chosen adaptively. A premise directly asserting greater width of the cofactor uses additional information unless that width is itself derived by the allowed rules.

## What changes with a global commitment?

1. For any **fixed list** of $h$ hard rectangles with $`2h\le T`$, one increasing rank with cheap even cuts meets the whole list. Run the replies and take the least completion. Even full disclosure of that rank cannot produce an inconsistent sublist. More generally the same holds if every rectangle that may be requested contains one of these hard rectangles on the corresponding sides. The required cover size is thus subject to the same quantitative obstruction as the exposure count. This is another way to bound an arbitrarily long adaptive use of a fixed supply of residuals.
2. For **one** $R$ to meet **every** mixed request at price $S$ is equivalent to positive cost at most $S$ for every threshold of $`J_R`$. In one direction take as sets the entire threshold preimage and its complement. No reversal is possible there. In the other direction, absent a reversal the minimum first-set score separates, with a constant handling empty sets. This equivalence involves all subsets of the cube.
3. If that global property holds for $`0\le R\lt B=2^p`$, build all cuts. Even cuts give the prefix comparisons used in [the decoder](progress.md#keeping-exact-ranks). At leaf $i$ gate the odd cut at $2i+1$ by its active flag and OR the results. This realizes $F$ on every input with $p$ NOTs and at most $2BS+4(B-1)+p+2B+2$ total gates, allowing a separate DAG for every cut. Conversely any target of size $u$ gives the global property at $S=u+2$.

The last equivalence is a reformulation of transcript width in terms of hard separation requests. The quantitative result concerns how many requests must be combined to rule out every rank. It does **not** interchange the order of choosing a rank and choosing the requests. Nor does it limit a proof which inspects the candidate circuit, uses an unbounded set of commitments, or proves a new simultaneous comparison principle for one shared score. The circuit in (4) realizes the rank and all exposed labels. Universal answers refer to that rank and the true $F$ as separate objects, without asserting that circuit computes $F$ away from those labels.

## Checks

[Mixed.lean](Mixed.lean) checks the completion realizing a reversal under the envelope hypotheses (`mixed`), the quantifier step for a tuple query (`universal`), and the equivalence with all cuts for an abstract cost class with a cheap zero (`all_requests`). The implementation and cost of the envelope, extrema argument and decoder are hand proofs. With Lean 4.19.0 run from this directory

```sh
work=$(mktemp -d)
cp Progress.lean Mixed.lean "$work/"
cd "$(git rev-parse --show-toplevel)/lean"
lean -R "$work" -o "$work/Progress.olean" "$work/Progress.lean"
LEAN_PATH="$work" lean -R "$work" "$work/Mixed.lean"
```

All seven axiom reports across both modules list only `propext`, `Classical.choice` and `Quot.sound`. Run `python3 -B checks.py` with Python 3.10 or later. [The finite check](checks.py) uses the four-cycle with its four distinct edge bits, verifying the primal and dual filters via projected prefix states for every anchor at $`1\le w\le5`$. It checks the envelope bounds, monotonicity and each lexicographic reversal under every consistent labelling of up to three points. It found 21,190 states across those widths, 3,221,960 ordered comparison instances including equal inputs, and 110,428 yes-to-no charges. In one band with no anchors the raw score is constant. Taking an alternating perfect matching against the empty edge set would create a positive cycle if one accepted an arbitrary such tie. These finite controls check the update and the need for filtering ties. They make no asymptotic hardness claim.
