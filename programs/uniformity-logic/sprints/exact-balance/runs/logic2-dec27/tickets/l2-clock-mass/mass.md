# How many labelled graphs encode one history?

CLOCK · [Realization](../../../../../../OBLIGATIONS.md) · [Replay](count.py) · [Checked local lemmas](Mass.lean)

**One indexed history gives exactly $`n!A_w`$ labelled graphs.** The positive integer $`A_w`$ depends only on the side $w$. This uses the actual product alphabet and uncoloured graph construction. Equality of the sets of accepted sizes by itself would be insufficient to count models.

Fix one finite one-sided blank machine $M$ and its original one-isolate sentence $`\theta_M`$ at [96da699c](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md). Use the product of the listed fields, one distinct letter code for each tuple, without added unconstrained payload. Write $c$ for its fixed scale. For $`n\gt0`$ sum $`z^{b_G}`$ over all labelled simple undirected graphs on $[n]$ with degrees at most three. Here $`b_G`$ counts all singleton choices satisfying the sentence on that one graph. Let $`H_t`$ count legal accepting histories of exactly $t$ transitions, with the instruction indices stored by the compiler. For $`w=t+1`$ and $`n=2cw^2`$ the [middle coefficient](https://github.com/amcnamara/research-complexity/blob/8720ad4e15b55732b1d611c4f9662ae149e21c50/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count/coefficient.md#exact-coefficient-and-costs) satisfies

```math
C_n=[z^{n/2}]\sum_G z^{b_G}=n!\,A_w H_t. \qquad (1)
```

At other positive even sizes the coefficient vanishes. Reject odd sizes and zero. The sum has one term per graph, with no distinguished root, chosen ordering of the successful vertices or division by the number of possible histories.

## Why the factorization is exact

**Coverage.** Use the [checked-cell and balance proof](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md) with one isolate. On an arbitrary candidate, the guards force an isolate and at least three nonisolated points. Checked cells are disjoint or identical and contain all nonisolated votes in their eligible tails. If the isolate count differs from one, none of the isolates votes and there is a strict deficit. With one isolate, balance is equivalent to

```math
a+r+2d=1,
```

where $a$ counts corners among checked cells, $r$ counts uncovered nonisolated vertices and $d$ counts missing eligible votes. Thus $d=0$, there is a checked cell and each such cell has a vote. A vote verifies the rule and checked destinations in all four directions. The reciprocal joins give permutations. The original sign and multiplier argument forces a corner in every orbit, so $a=1$ and $r=0$. This excludes junk, multiple squares, missed tests and extra edges even when their sizes add to an image size. We rely on the [earlier internal review](https://github.com/amcnamara/research-complexity/blob/fc49d11bdf3fbabbffe70ac59fdcfda44104bbb5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-squares/review.md) for the compiler, including small sides.

**Coordinates and signs.** The unique corner fixes the origin of the two commuting successors. By the [single-square reconstruction](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md#after-balance-there-is-exactly-one-square), their powers of exponents $`0,\ldots,w-1`$ enumerate the square bijectively. The first column and row are precisely column and row zero. The wrap edges are fixed even where they impose no digit equation.

In each row the signs are negatives, one zero, then positives. Vertically they are positives, one zero, then negatives. If the zero of row $j$ is in column $i$, every later row is negative there and therefore has its zero strictly to the right. Hence the row-zero positions are an increasing permutation and equal $j$ in row $j$. There is exactly one sign array, including at side one.

**History.** All rows up to and including the last have a single tag along the row. Before the last row it specifies the state and one indexed joint instruction. Every tape starts blank with one head at zero. Every next symbol and head bit is forced by the preceding row and that instruction, even at a never-read position. The new state is forced as well. The last tag is an allowed accepting stop with no further time cost. Conversely the boundary checks, head reads and updates reconstruct a legal path. All visited positions through time $t$ fit. At $t=0$ both initial and terminal tests apply.

Different indices with identical effects still differ in at least one tag and hence in a letter. A possible stop and a possible continuation at a state give different types of row. Count distinguished terminal choices only if they have different stored stop tags. With a single accepting stop at a configuration there is just one such choice. Duplicating the spelling of that stop outside the alphabet, or counting machine branches that were merged before defining the indexed instructions, would change the source count. Compare [logic-check-count](https://github.com/amcnamara/research-complexity/blob/225db9d8d72d2a82ba991570bad24c277bd2b966/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-count/review.md#forward-direction), which used indexed tags in two-head words and explicitly excluded graph labellings.

**Rigidity.** In the [port construction](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ports.md#intended-graph), the degree-three vertices with no leaf neighbour are exactly the hubs. The positions of the side leaves measured from a hub distinguish its three incident directions. The root has the tail and codes $2$ and $`9+\ell`$ for letter index $`\ell`$. The two other hubs have codes $3,4,5$ and $6,7,8$. The tail is longer than the decoding radius, even at the corner. The outward and inward tip codes differ. These are intrinsic tests on the unmarked graph. In particular a self-join at side one and opposite joins between the same two cells at side two cannot be reversed or exchanged by an automorphism.

An isomorphism therefore preserves the whole letter, both directed successors and the unique corner. It preserves every coordinate. Once the three hubs of a cell are fixed, each arm, its side leaf and every tail vertex is fixed by its role and position. The single isolate is fixed too. Conversely the array of letters in these coordinates specifies **all** edges by the exact neighbourhood tests. Hence each legal array determines a single rigid isomorphism class, and different arrays cannot yield the same class. There are exactly $n!$ labellings per class. The history fields and the digit fields share only the already fixed coordinates and cuts. This proves (1) with $`A_w`$ counting the latter fields.

## Counting the free fields

Use the [original digit rule](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/squares.md). A row has a word of $w$ digits from one through six, a single multiplier pair $`(p,q)\in\{(2,1),(1,3)\}`$ and $w+1$ carries in $`\{-1,0,1,2\}`$. The two carry fields in column $i$ are consecutive entries $`C_i,C_{i+1}`$. The end carries are separate because the horizontal wrap enters a cut.

For consecutive digit words $u,v$ define $`S_j=\sum_{i\lt j}(p u_i-qv_i)`$ for $`0\le j\le w`$. The vertical equations force $`C_j=C_0+S_j`$. Thus the transfer matrix indexed by digit words has entries

```math
R_{uv}=\sum_{(p,q)}\max\{0,4-(\max_j S_j-\min_j S_j)\}.
```

Indeed intersect the integer intervals of permitted initial carries. On the last row the multiplier pair and all carries are free, because the vertical wrap is cut. Its **digits** still enter the preceding row's equations if $`w\gt1`$. Consequently

```math
A_w=2\cdot4^{w+1}\,\mathbf 1^{\mathsf T}R^{w-1}\mathbf 1. \qquad (2)
```

For side one this gives $`6\cdot 2\cdot4^2=192`$. The next two values are $`73{,}728`$ and $`113{,}906{,}688`$. The matrix has $`6^w`$ rows. Formula (2) identifies the factor without making a polynomial unary cost claim for evaluating it.

## An explicit lower bound without the transfer matrix

The following bit allowance will be used in the precision test.

```math
L_w=2^{2w+3+(w+1)\lfloor(w+1)/5\rfloor}\le A_w\le 6^w(2\cdot4^{w+1})^w. \qquad (3)
```

For the upper bound choose the initial digits, then each row's multiplier and carries. Each nonterminal row now determines the next digits if valid.

For the lower bound start with slope $`\alpha_0=1`$. Double a slope at most three, otherwise divide it by three. All slopes stay between one and six. Put $`P_{ji}=\lfloor i\alpha_j\rfloor`$ for $`0\le i\le w`$. Use successive horizontal differences as digits. Between rows $j$ and $j+1$ choose the corresponding multiplier and use carries $`pP_{ji}-qP_{j+1,i}`$. They are in $`\{-1,0\}`$ for doubling and $`\{0,1,2\}`$ for division. Taking differences gives exactly the required equations.

Choose every nonterminal row with $`3\lt\alpha_j\le5`$. The first such slope is four at row two in the infinite sequence. A selected row is reached by doubling and leaves by division. Starting at a selected slope $x$, the next selected slope occurs after two steps when $`x\gt9/2`$, three when $`x\le15/4`$ and five otherwise. In the last case the intermediate peak $`4x/3`$ exceeds five, followed by $`4x/9`$ and $`8x/9`$. Thus selected row number $k$ for $`k\ge1`$ occurs by index $5k-3$. At least $`\lfloor(w+1)/5\rfloor`$ occur by $w-2$.

For **each** selected row independently subtract a bit from each of its $w+1$ prefixes, including both ends. At the left and right ends of a digit let the bits be $`l,r`$. The digit changes by $l-r$, staying between two and six. Each incoming carry increases by its bit, and each outgoing carry decreases by its bit. All stay in range. Both vertical equations persist by differencing and adjacent columns still share their carry. Selected rows are never adjacent. Each bit is recoverable from the incoming carry, including a constant shift of the entire row. Prefixes are a construction device, so a changed prefix at column zero imposes no extra boundary constraint. Choose the terminal pair and carries freely. These independent choices prove the lower bound in (3).

This is a finite variation on the use of local replacements for positive entropy in [Durand, Gamard and Grandjean, v2, pp. 6–8, Theorem 5](https://arxiv.org/pdf/1312.4126v2#page=6). Their tile set and boundary problem differ. Here the allowed carry range and the two open cut endpoints are essential to the stated bit count.

**Asymptotic rate.** Write all logarithms in base two. There is a constant

```math
h=\lim_{w\to\infty}\frac{\log A_w}{w^2}
  =\inf_{s\ge1}\frac{\log A_s}{s^2},
\qquad \frac15\le h\le2. \qquad (4)
```

Partition a large square into disjoint squares of fixed side $s$ and fewer than $2ws$ remaining cells. Restrict just the digit, pair and carry fields. Dropping equations at new cuts gives an admissible decoration of each smaller square. Each leftover cell has at most $192$ possible records. Hence $`A_w\le A_s^{\lfloor w/s\rfloor^2}192^{2ws}`$. Taking the upper limit and then the infimum gives (4), using (3) for its bounds. No computed value of $h$ is assumed.

## Verification

Run `python3 -B count.py` from this directory. The script checks the pinned graph reader and imports its finite fixtures. It obtained the first three counts, also finding the second by constructing next digits from every first row and checking all terminal choices. It verified 1,275 perturbations across sides one through 64. In an alphabet restricted to the tests with $c=187$, seven shuffled positive graphs passed, including the optional initial stop, duplicate-effect indices and changed terminal fields. Joint colour refinement distinguished all vertices within each and separated the distinct valid arrays, while copies agreed. A split row tag, an unmatched carry, an invalid terminal digit and a changed vertical join failed. These tests use the graph reader on fixtures, without expanding the full product sentence.

[Mass.lean](Mass.lean) checks the first selected row, gap bound, local carry and digit updates, and recovery of the perturbation bits. Run from the repository root with the pinned Lean 4.19.0 toolchain.

```sh
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mass
(cd lean && "$HOME/.elan/bin/lean" -t0 -j1 -DwarningAsError=true "../$here/Mass.lean")
```

The printed axioms lie in `propext`, `Classical.choice` and `Quot.sound`. The graph reconstruction, combinatorial counts and rate argument above are hand proofs. Independent review and priority of this counting statement remain open.
