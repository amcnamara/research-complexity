# How many parity bits detect existence?

**Decision.** On the [original grid tables](language.md), unweighted parity gives the wrong answer even on the binary square. Allow arbitrary weights on the witnesses, multiple answers, adaptive choices and unrestricted decoding. If each reply is a bit linear in the enabled witnesses and supplies the only information about the input, the exact deterministic cost is asymptotic to the full number $N$ of printed input bits. The lower bound already holds on a coordinate restriction. This measures information returned, with no bound on computation inside a query.

## Statement

For side and alphabet size $n$, let $`\mathcal A`$ be all edge labelings. Each node of a deterministic binary tree may choose any function $`w:\mathcal A\to\mathbb F_2`$ and receive

```math
\sum_{a\in W(X)} w(a) \quad\text{in }\mathbb F_2.
```

Here $`W(X)`$ is the set of compatible labelings. A node may depend on the earlier answers and $n$. A fixed bias is harmless. A reply in a binary extension of dimension $b$ counts as $b$ bits since each coordinate is a binary linear observation. Require exact existence $`S(X)=[W(X)\ne\emptyset]`$ on every input. Let $D$ be the minimum worst-case number of bits, allowing nonuniform weights. For $`n\ge11`$,

```math
t=(n-4)^2(n-10)^4\le D\le N=(n-2)^2n^4+4(n-2)n^3+4n^2.
```

Thus $`N-t=O(n^5)=o(N)`$. Even if the weights must factor over sites, a single extension-field value of $`N+O(\log n)`$ bits suffices nonuniformly. The lower bound continues to hold when arbitrary affine probes of the input bits are mixed in, each charged one bit.

## A coordinate restriction with one labeling per free bit

Use coordinates $`0,\ldots,n-1`$ in each direction. Traverse every row in order, left to right on even rows and right to left on odd rows, joining successive ends vertically. This gives a path through all vertices. Reserve symbols 0 and 1 for the path, 2 through 9 for the sides of a small square, and let $`H=\{10,\ldots,n-1\}`$.

Fix the following entries to one, leave the designated entries free, and fix every other entry to zero. The tables offer the union of the allowed rows for *all* candidate squares simultaneously.

1. **Ordinary rows.** Pass a common bit along both path edges, setting every unused edge to zero. At the first vertex require the outgoing bit to be zero. At the last require the incoming bit to be one.
2. **Centers.** Every point with both coordinates between 2 and $`n-3`$ inclusive is a candidate. At each such point leave one independent input bit for every tuple in $`H^4`$. No two of these bits are identified.
3. **Perimeters.** For each candidate take its surrounding eight neighbors including diagonals. In clockwise order from the northwest corner, label their eight perimeter edges by 2 through 9, starting with the step east. At each perimeter vertex prescribe the two corresponding symbols. At each side midpoint allow any one high label toward the center. All remaining outward vertical edges have label zero. For the six horizontal edges leaving the square use zero before the center and one after it in traversal order.

The exposed horizontal labels of a patch with a left-to-right middle row look as follows. Letters indicate the four independent labels in $H$. The perimeter numbers are edge labels.

```text
0 -- o --2-- o --3-- o -- 0
     |       |       |
     9       a       4
     |       |       |
0 -- o --b-- * --c-- o -- 1
     |       |       |
     8       d       5
     |       |       |
1 -- o --7-- o --6-- o -- 1
```

For a right-to-left middle row interchange the two external bits of that row alone. The one-cell margin outside the patch keeps every turn of the path away from its vertices.

**Why incomplete or overlapping patches cannot contribute.** A perimeter symbol on a particular grid edge identifies its unique position relative to the center and hence the center itself. Both endpoints must use rows of this same perimeter. Following the two required symbols at each endpoint forces the whole ring. Its four side midpoints direct high labels toward the center, forcing an all-high row there. A vertex of a forced patch cannot serve any other selected patch, because its two symbols pin its location or it is the all-high center.

Every all-high vertex belongs to a forced patch. Otherwise, consider a connected component of all-high vertices. It has a neighbor outside the component since the grid is connected and boundary vertices cannot be all-high. The neighbor uses a high label toward the component. Only a side midpoint permits that in a row which is not all-high. Its forced ring surrounds the adjacent all-high vertex, making all four neighbors of that vertex side midpoints. The component is therefore a singleton surrounded by its own ring.

**Why exactly one switch fires.** Replace each completed three-by-three patch by its three horizontal passages. The top and bottom have equal external bits. The middle changes zero to one in path order. Ordinary vertices preserve the bit. No change from one to zero is allowed, so the pinned endpoints require exactly one patch. Conversely any enabled center tuple gives one filling. The two exterior phases determine every ordinary vertex, the markers fix the perimeter and the tuple fixes its four remaining labels. This works with any other free bits turned on.

Thus for independent switches $`z_1,\ldots,z_t`$, there are fixed distinct labelings $`a_1,\ldots,a_t`$ with

```math
W(X(z))=\{a_j:z_j=1\},\qquad
Z(X(z))=\sum_{j=1}^t z_j,\qquad
S(X(z))=\bigvee_{j=1}^t z_j.
```

The middle identity even holds as a formal polynomial over the integers. No promise, additional input, or change in the label alphabet is necessary.

## Exact cost and its limits

**Lower bound.** On this restriction every weighted reply is linear in $z$. A direct affine probe is affine there too. Consider just the queries on the path for $`z=0`$. With fewer than $t$ bits their linear parts have a common nonzero kernel vector. It follows the same path, despite adaptivity, but requires the opposite answer. Equivalently the fixed list of queries on that path must take distinct values on all pairs of switch words, since equal views would hide their nonzero difference.

The same test covers input-dependent weights of bounded Boolean degree. If each weight evaluated on $`X(z)`$ has degree at most $r$ for every fixed witness and previous transcript, each reply has degree at most $`r+1`$ in $z$. The product of the indicators for the empty path must equal $`\prod_j(1+z_j)`$. Therefore $m$ such replies on that path require $`m(r+1)\ge t`$. Degrees are measured *after* the restriction. Access to arbitrary input-dependent weights or an unrestricted extra pass over the input falls outside the bound.

**Upper bound with unrestricted tags.** Choose a uniform independent $N$-bit vector for every labeling. For any fixed nonempty witness set its vector sum is uniform by conditioning on all but one vector. Fewer than $`2^N`$ nonempty sets occur, since there are only $`2^N`$ masks and the empty set occurs too. The union bound gives one fixed choice that never sums to zero on a nonempty set. The decoder just tests for zero. This choice can have exponentially many tags.

**Upper bound with product weights.** Put $`d=n^2`$ and $`b=N+\lceil\log_2 d\rceil`$. Independently choose one weight per printed entry in $`\mathbb F_{2^b}`$. Give each labeling the product of its selected weights. For each nonempty mask in the sense $`W(X)\ne\emptyset`$, the weighted sum is a nonzero formal polynomial of degree $d$ in these weights because its monomials are distinct. The polynomial root bound gives failure probability at most $`d/2^b`$. Indeed, conditioning on all variables but one, the leading coefficient of degree-$j$ dependence has degree at most $`d-j`$ in the others. Induction bounds the chance that it vanishes by $`(d-j)/2^b`$, and otherwise there are at most $j$ bad values. The union bound is again strictly below one. This uses $`Nb`$ advice bits for the weights, plus a field presentation, and $b$ reply bits. Neither a uniform choice nor an efficient evaluation circuit follows.

The order of quantifiers matters. Fresh independent binary weights per labeling miss any one fixed nonempty set with probability one half. Even product weights with $`2^b\ge3d`$ suffice for error at most one third on each fixed input by the same root bound. Exactness on **all** masks with a single fixed scheme is the expensive requirement. Testing a field score for zero inside an oracle and charging only that nonlinear test as one bit would also change the model.

## Verification and attribution

* [rings.py](rings.py) constructs the actual tables, checks every printed marker against all candidate positions, verifies the possible local row types and replays every intended labeling on sides 11, 12 and 13. It checks 49, 1,024 and 6,561 switches respectively. The general exclusion of extra fillings is a hand proof.
* [slice.py](slice.py) preserves the earlier disjoint control. Use every third row, every third eligible column and only symbols 0 and 1 below the high alphabet. A center with its own four neighbors passes the phase or changes it once. Direct integer expansion on sides 5 and 8 gives 81 and 5,184 distinct singleton terms, each with coefficient one. Spacing alone loses a factor tending to nine.
* [Queries.lean](Queries.lean) proves `MaskQuery.Tree.same` and `MaskQuery.empty_path_bound` for arbitrary finite Boolean decision trees. It assumes separation of the empty word and affinity only on the empty path. The reduction to this model, the upper bounds and the weighted-degree extension are hand proofs. The [full-degree result](degree.md) and [language result](language.md) state their own coverage.

For the three Lean files, the union of reported axioms is `propext`, `Classical.choice` and `Quot.sound`. With the toolchain and mathlib revision in [the language note](language.md#evidence-and-boundaries), run from the repository root.

```sh
d=programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-decision
for f in controls boxes slice rings; do python3 -B -Werror "$d/$f.py" || exit 1; done
for f in Masks OddMasks Queries; do
  file="$PWD/$d/$f.lean"
  (
    cd lean
    export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
    ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
  ) || exit 1
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

[Montanaro, Jozsa and Mitchison, Proposition 3](https://arxiv.org/pdf/1111.0475v2#page=6) give the standard degree bound for parity trees. The extra step here is to realize nearly $N$ independent witnesses *inside the stated grid* so that linearity in the witnesses becomes linearity in free coordinates. The [archived product-weight comparison](https://github.com/amcnamara/research-complexity/blob/956d99050bf7caac34831782a8f2c2a006a9749d/branches/field-size-for-product-queries-to-sat-witnesses.md) uses a different hidden family and a bounded-error guarantee. [Gharibian et al., Theorem 4 and Observation 1](https://arxiv.org/pdf/1406.5279v2#page=8) ([2015 publication](https://doi.org/10.26421/qic15.9-10-7)) analyze nonnegative tensor-network nonvanishing and planar contraction. Nonnegative addition retains existence. The binary field changes that premise.

The search covered the scoped and historical indexes, semantic search with stale local vectors, academic titles, and available references and citations for the planar counting, tensor contraction, nonzero testing, involution and parity-tree papers under preprint and DOI records. Local coverage included S2AG CS through November 10, 2026, Crossref links from July and arXiv changes through December 25. Several reference lists were empty. Web checks included the linked original statements, December preprints and related evasiveness work. Priority and independent review remain open.

**Next decision.** Keep $S$ as the existential target. Exact recovery from a short list of fixed weighted parity outputs fails, even with adaptive selection. Reopen that route with a costed source of nonlinear input information, or show how to extract the lowest layer directly from an arbitrary implementation of $S$. The restricted bounds give no general superlinear Boolean circuit lower bound.
