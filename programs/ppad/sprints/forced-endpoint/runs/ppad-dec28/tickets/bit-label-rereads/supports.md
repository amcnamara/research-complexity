# The cost for a prescribed encoding

The [order-independent bound](rereads.md#a-quantitative-transfer) charges at least linearly many distinct reread coordinates in the original length. Here we characterize the minimum **total** reread cost to constant factors for each prescribed map, including heavily padded ones, throughout the low-width regime. The characterization depends only on the restrictions of the forward map to the two whole layers. The proof uses the inverse locality bound as well.

## A covering number

Keep the [same model](rereads.md#cost-and-objects) and write $`L_A(u),L_B(v)`$ for the encodings of the whole layers, each including colour and all zero helpers before applying $H$. For every new coordinate $j$, let $`U_j`$ be the set of left labels essential to $`L_A(u)_j`$, and $`V_j`$ the right labels essential to $`L_B(v)_j`$. A label is essential if flipping just that label can change the bit. Treat left and right as **disjoint** sets of labels. Put

```math
S_j=U_j\sqcup V_j,\qquad |U_j|,|V_j|\le a .
```

Each support and the two truth tables on it are computable by substituting the incident labels and enumerating at most $`2^a`$ assignments per shore. Essential support matters because two occurrences of one label in a row can cancel. Each of the $`2n`$ labels occurs somewhere, by injectivity on each layer.

For integer $`s\ge2a`$ let $`G_s`$ be the minimum number of subsets of these $`2n`$ labels, each of size at most $s$, such that each $`S_j`$ is contained in some one subset. We call these subsets bags. Many outputs can be assigned to the same bag. We have $`sG_s\ge2n`$. This is a covering number of a hypergraph of bounded edge size. A bag must contain all the labels of the output assigned to it. There is no assumption that the scan actually implements such a grouping.

**Theorem.** Let $`R_*(w)`$ minimize extra reads among exact fixed schedules of width at most $w$. Put $`s=\lfloor\log w\rfloor`$. There are positive constants $`s_0,\gamma`$ depending only on $a,b$ such that for $`s_0\le s\le\gamma B_0`$ and all sufficiently large $n$,

```math
R_*(w)=\Theta_{a,b}(sG_s).
\qquad (5)
```

Here $`B_0`$ is the marked-block scale from [the first proof](rereads.md#a-quantitative-transfer). In particular (5) applies to polynomial width above a sufficiently large constant for either graph construction with polynomial padding. The upper bound itself needs no graph sparsity or upper limit on width. The lower bound uses that graph only to absorb a term of order $m$. Both comparisons are uniform in the number and multiplicities of the supports. The optimum is nonuniform. We give polynomial-size witnesses and a polynomial-time scan construction **given** the cover. We do not assume one can optimize the cover in polynomial time.

## 1. Small range forces few essential inputs

Suppose a vector of Boolean outputs, each depending on at most $a$ bits, uses $t$ distinct essential input bits. On the full input cube its range $Y$ satisfies

```math
t\le (2a-1)2^{a-1}\log |Y|.
\qquad (6)
```

Choose for each essential bit one output witnessing its essentiality. Join that bit to each other essential bit of the chosen output. In any induced subgraph the edge count is at most $`(a-1)`$ times the number of vertices, since we can charge an edge to the bit choosing it. Thus every nonempty induced subgraph has a vertex of degree at most $`2a-2`$. Removing such vertices and colouring in reverse gives an independent set of size at least $`t/(2a-1)`$.

Fix the bits outside the independent set uniformly at random. Each chosen output for a bit in the set sees no other bit of the set. With probability at least $`2^{1-a}`$ it is nonconstant in that bit, since at least one setting of at most $`a-1`$ others witnesses a change. The events can be dependent. By averaging there is a fixing that leaves at least $`2^{1-a}t/(2a-1)`$ such bits. They have distinct witnessing outputs, each now a literal of its own bit. Varying those bits gives (6).

## 2. Bound the range seen during one interval

Mark the $`|J|\le bM`$ coordinates used by the old edge decoder rows as in [the first proof](rereads.md#a-quantitative-transfer). Among accepted words, the values on $J$ determine the word. Indeed they determine all old edges, while the old colour and helper values were fixed, and the forward map is a function.

In the schedule with skipped names appended once, charge a token for **each occurrence** of a marked coordinate or of a coordinate read at least twice. If both apply, use just one token. There are at most $`bM+2R`$ tokens, since $`t_j\le2(t_j-1)`$ whenever $`t_j\ge2`$. Divide time into intervals of at most $s$ tokens each, with all non-token reads included. At most $`1+(bM+2R)/s`$ intervals are needed.

For one interval let $I$ consist of all names it reads. On accepted words,

```math
|\{y|_I:y\in F\}|\le w^2 2^s .
\qquad (7)
```

Record the entering and leaving states and the values at the token occurrences of this interval. For two accepted words with the same record, replace in the second word the values at non-token reads in the interval with those of the first. Each such name is unmarked and read only here. Outside this interval the run of the second word is preserved. Inside, the run of the first word fits exactly. Hence the replacement is accepted. All marked coordinates are still those of the second word, forcing equality to that word. Thus the entire interval projection was the same. [Interval.lean](Interval.lean) proves this replacement and range bound.

Each whole layer adds at most three exceptional words to its own accepted part. Therefore either layer's range on $I$ has size at most $`w^2 2^s+3`$. Its logarithm is at most $`3s+4`$ for $`s\ge1`$. Apply (6) separately on the two full cubes of labels. Their combined essential support for all names in $I$ has size at most

```math
2(2a-1)2^{a-1}(3s+4)=O_a(s).
```

This remains true if the interval contains arbitrarily many helper reads that cost no token. The rejection condition is crucial. On a promise of consistency, the replacement could have left the promise and still been accepted.

## 3. Count bags

For any constant $`K\ge1`$, a bag of size at most $`Ks`$ can be replaced by $`O_{a,K}(1)`$ bags of size at most $s$ for supports of size at most $`2a`$. Split it into chunks of size at most $`\lfloor s/(2a)\rfloor`$, taking full chunks except the last. The number of chunks is at most $`\lceil4aK\rceil`$. Use all unions of at most $`2a`$ chunks. Each support in the original bag is still contained in one of these unions. The same argument permits reducing capacity from $s$ to $`\lfloor s/2\rfloor`$ if $`s\ge4a`$.

Treat the combined support in each interval as a bag, then apply this observation. Since all names occur,

```math
sG_s\le O_a(s+bM+2R).
\qquad (8)
```

For $`s\le\gamma B_0`$ choose $`\gamma`$ sufficiently small that $`(bM/B_0)(s+1)\le c_{a,b} n/2`$ for large $n$. Then [inequality (1)](rereads.md#a-quantitative-transfer) gives $`R\ge c_{a,b}n/2`$. As $`s=O(n)`$ and $`M\le3n`$, (8) proves the lower bound in (5). In particular the lower bound is on **additional** reads, even when reading the input once is much more expensive.

## 4. Implement the cover

Assign each coordinate to a containing bag after reducing the capacity to $`\lfloor s/2\rfloor`$. There are $`O_a(G_s)`$ bags. For each left or right vertex fix one incident edge. Define its candidate label on any word $y$ by evaluating that edge's inverse row and removing its offset. This is a fixed function on the entire enlarged cube. Evaluate the same function whenever that label is needed.

For each bag in order, load its candidate labels using at most $b$ reads per label, then inspect each assigned coordinate once. Check its value against **both** forward tables using the candidate labels in the bag. Accumulate two separate validity flags and a flag for a nonzero inspected bit. At the end take exclusive OR of the validity flags and require a nonzero bit.

For the left test, on a true left image all its candidates are the original left labels, by recovery. Conversely, passing all comparisons gives equality to $`L_A(\hat u)`$ for the one vector of candidate left labels $`\hat u`$, including all encoded padding and colour. The right test is identical. Because $H$ fixes zero, the nonzero flag excludes exactly the source. Hence these tests work on every input, including the common words and inconsistent encodings.

All indices and offsets are in the schedule. At most $`\lfloor s/2\rfloor+b+O(1)`$ bits suffice for the bag, a decoder lookup, the current bit and the flags. For example $`s_0=\max(4a,2b+16)`$ suffices. The assigned inspections use exactly $d$ slots, one per coordinate. Every other slot is a decoder read, so $`R\le O_{a,b}(sG_s)`$. This proves (5). One can discard unused bags, and the original list of supports itself gives a cover of at most $d$ bags. At polynomial width, printing all transitions, names and assignment tables is polynomial in $d$.

## Formal scope

[Interval.lean](Interval.lean) allows arbitrary before, interval and after computations subject to the respective read sets. The uniqueness premise follows from the marked decoder names. Its output alphabet in `range_bound` is the attainable projection, and its auxiliary code alphabet can be all token bit strings. On the [same toolchain](rereads.md#formal-coverage), `inside_eq` and `range_bound` report only `propext`, `Classical.choice` and `Quot.sound`. The conflict graph, covering, charge and implementation arguments are hand proofs.

```sh
p=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-label-rereads
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" --trust=0 -j1 -t0 -DwarningAsError=true "../$p/Interval.lean"
)
```
