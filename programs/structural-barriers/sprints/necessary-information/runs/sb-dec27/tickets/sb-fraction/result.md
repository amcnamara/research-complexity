# A fixed positive supplier fraction always suffices

**EQUIVALENCE · candidate for [cover](../../../../../../OBLIGATIONS.md).** For every fixed $`0\lt\delta\lt1`$,

```math
W(R,1,\lfloor\delta R\rfloor)=\Theta_\delta(1).
```

This answers the question affirmatively. The [proof](proof.md) removes the $`\log\log(R+2)`$ dependence in [the previous bound](https://github.com/amcnamara/research-complexity/blob/cd94f4db18fa88ac237aea671fe0907b2fd12d5f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-header/peeling.md). The lower bound one uses a single supplier and question with an arbitrary observer bit, legal for both values.

The result is uniform over unbounded finite alphabets with Boolean output on a nonempty product promise $`P(x,z)\land Q(y,z)`$. The two separate answers are $`D_1(y,z)`$ and $`D_2(\beta(x,y),z)`$ with a single bit $`\beta`$. The triangular length of $P$ is at most $R$. All messages are deterministic, exact and fixed length with free public maps and local work. **The reader has only the report and its question.** One supplier map and one observer map meet the bound for all legal triples of each task.

## Why two steps suffice

Join questions that share no supplier in the current class. A question forcing zero and one forcing one for the same observer input must be joined. The proof splits supplier classes until both of the following lengths are bounded.

1. The triangular length on the neighbors of any one question.
2. The triangular length on all the neighbors of those neighbors.

A long list in the second family has partners in the first. Their short length bounds the number of possible supplier patterns on the partners. Each large pattern rules out many list questions. All small patterns together miss at least one common partner, even with repeated partners in the list. This pays for the split.

A [row count on two families](proof.md#2-two-bounded-lengths-give-a-bounded-coloring) now bounds the number of distinct neighborhoods among any vertex's neighbors. Identifying identical neighborhoods gives a graph of bounded degree. To avoid transmitting class names, record a coloring globally whenever a terminal class accounts for a large triangular length. Removed lengths add, and the small remaining classes can use the spare supplier budget to reach a single label.

The [independent-set graph test](graph.md) has sharp worst order $`\Theta(1+\log_2\log_2(2/\delta))`$ over graph sizes as $`\delta\to0`$. It uses one coloring for all classes. For general questions the [one-step reduction](local.md) already suffices above a fraction of about $0.55146$. The [ordered-pair example](example.md) shows why that method alone fails for large neighborhood bounds. It realizes the classical universal graph with neighborhood length at most four and unbounded chromatic number. Its supplier can still name itself cheaply. These statements concern different levels of optimization.

## An explicit smaller report for the same construction

One can also make the constant polynomial in $`1/\delta`$. This accounts for the recorded colorings more economically than sending a bit per color. Use the notation of [the proof](proof.md), and let $`L=L(d,M)`$. In each recorded quotient graph of degree at most $L$, color centers so that distinct centers at distance at most four have distinct colors. Greedy coloring uses at most $`1+L+L^2+L^3+L^4`$ colors, by counting walks.

If only one label is forced, send that constant. If none is forced, use either constant. Otherwise pick any vertex with a forced label as center in the quotient. All forced vertices lie in its closed ball of radius two. Opposite labels give distance one, and vertices with the same forced label can go through any vertex forcing the opposite one. The center has a neighbor. Send the center's **color**. A reader at a forced vertex can recover the center as the unique vertex of that color within distance two. A reader finding no such vertex may use a default bit.

For each possible center with a neighbor, take one representative question per quotient vertex in its closed ball, including the center. Relative to the center representative these questions lie in $`N(v)\cup U(v)`$, since adjacency is uniform between classes and $`v\in U(v)`$. Their triangular length is at most $`d+M`$ by restricting any list to the two parts, assigning overlaps just once. Partition the representatives by their first admitting suppliers. This uses at most $`d+M`$ blocks. Each block is independent, and remains so after putting back all questions in each represented class. It therefore suffices to send one working label per block for the original permitted questions. This field is padded to fixed length. Two special center codes handle the constant cases. A permitted question that forces neither bit can use either one.

The cost per recorded set is $`O(d+M+\log_2(L+1))`$. For explicit choices put

```math
r=\lceil2/\delta\rceil,\qquad \ell=\lceil\log_2(4r)\rceil,\qquad
d=r\ell,\qquad M=64d^2r\ell.
```

These meet [inequality (3)](proof.md#3-the-supplier-can-pay-for-both-tests) since $`\eta\ge1/r`$, $`\log_2(M+1)\le7+3\log_2 r+3\log_2\ell\le8\ell`$ and $`\eta M/(2d)\ge32d\ell`$. Using $`L\le(d+1)^M`$ and at most $`4/\delta`$ recorded sets gives

```math
W(R,1,\lfloor\delta R\rfloor)
=O\left(\delta^{-4}\log_2^4(4/\delta)\right).
```

The [ordinary indexing comparison](../sb-triangular/controls.md#ordinary-indexing) gives $`W\ge R/(4(p+1))`$. This already forces growth of order at least $`1/\delta`$ for large $R$ at fixed small $`\delta`$. The optimal dependence on the fraction is open.

## Checks and decision

[Types.lean](Types.lean) verifies the small hitting set, the row bound, equality of whole neighborhoods after local code collision and the common miss of the small-pattern child. The last statement uses an integer cap on the hit count whose product with $d$ is below $M$. Here $`\lfloor M/(2d)\rfloor`$ suffices. The four declarations depend only on `propext`, `Classical.choice` and `Quot.sound`. Pattern compression, the potential estimates, graph colorings, global removal and protocol assembly are hand arguments. The [literature comparison](comparison.md) covers the known parameters and graph constructions. Priority and independent review remain open.

[check.py](check.py) tests 16,384 pairs of families on three supplier points, 448 neighborhoods and 384 encodings of missed questions. It checks 117,939 adjacency comparisons and 181,164 legal endpoint outputs in the ordered-pair example. An additional supplier hitting just one partner gives a two-step list of length 16, with 15 distinct partners, 18 patterns and one index in the union of small patterns. The script also checks 64 choices of the potential parameters, 336 answers from the bit library and 8,158 forced answers using the radius-two rule, including repeated supports and a ten-cycle.

Replay from the repository root with Lean 4.19.0 and sibling mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-fraction
python3 -B "$d/check.py"
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
f="$PWD/$d"
(cd ../math && export LEAN_PATH=$(printf "%s:" .lake/packages/*/.lake/build/lib/lean) &&
 "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true "$f/Types.lean")
```

**Decision for the supervisor.** Seek an independent check of the second split, the row count and the transition from a local coloring to one public decoder. A distinct successor could ask whether the fraction dependence is linear in $`1/\delta`$ as $`\delta`$ decreases. This result concerns binary labels and exact chains with fixed observation order. It does not resolve the sublinear supplier budget in the earlier ticket or imply a complexity class separation.
