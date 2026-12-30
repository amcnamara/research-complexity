# Independent intersection tests force many negative vertices

Write $`C_n=\mathrm{conv}\{p(x):x\in\{0,1\}^n\}`$ for binary singles and unordered pair products. Suppose $`C_n+Q=R`$ with arbitrary nonempty real polytopes, and $R$ has a polyhedral lift with $b$ inequalities. Auxiliary dimension, real coefficients, unbounded fibers and equations are free. Write $`F_X(w)`$ for the entire maximizing face of $X$ and $`h_X(w)`$ for the maximum.

**Claim.** For every $`2\le m\le n/2`$ put $`g=\lfloor n/(2m)\rfloor`$. There is an explicit family of prices with all entries in $`\{-2,-1,0,1\}`$ on which the number of distinct faces of $Q$ is at least

```math
\left(\frac{(3/2)^m-1}{b}\right)^{g^2} .\qquad (1)
```

The same bound holds for the minimum number of points of $Q$ meeting all these faces, and hence for its number of vertices. The points may be arbitrary mixtures. For $`m=\lceil4\log_2(2b)\rceil`$ and $n\ge2m$ the binary log of (1) is at least $`n^2/(64m)`$. Indeed each factor contributes at least $`m/2-\log_2(2b)\ge m/4`$ and $`g\ge n/(4m)`$. Thus a polynomial positive lift forces $`2^{\Omega(n^2/\log n)}`$ negative vertices and that many exposed faces on the stated probes.

## One score, many independent tests

Use $g$ disjoint groups of $m$ bits on each of two sides. Ignore spare bits. For every pair of groups $(i,j)$ independently specify a nonempty subset $`A_{ij}\subseteq[m]`$. These $`g^2`$ choices form a menu. For a generalization take an integer $1\le h\le m$ and require at least $h$ positions in every subset. Use $h=1$ for (1).

For a left bit at position $s$ of group $i$ and a right bit at position $t$ of group $j$, price their pair at zero unless both positions belong to $`A_{ij}`$. In that case give their pair price $2h-1$ for $s=t$ and $-1$ otherwise. Price a pair on the same side but in different groups at $`-2h^2`$. All other coefficients vanish. Call the resulting price $w$.

For the pair $(i,j)$ restrict the active left and right positions to $`A_{ij}`$, getting sets $X,Y$ of sizes $a,b'$ with $`c=|X\cap Y|`$. Its contribution satisfies

```math
2hc-ab'\ \le\ 2hc-c^2=h^2-(h-c)^2 .
```

If there are $u,v$ nonempty groups on the two sides, the total score is at most $`h^2(uv-u(u-1)-v(v-1))`$. Indeed only $uv$ cross blocks can contribute, and each two distinct nonempty groups on a side incur the penalty at least once. Twice the gap of the factor in parentheses from one is

```math
(u-v)^2+(u-1)^2+(v-1)^2.
```

Consequently the exact maximum is $`h^2`$. It requires a single nonempty group on each side and $X=Y$ of size $h$. All positions outside the selected subset in those groups and all spare bits are free. Each block can win, and all these maximizers tie.

For each $(i,j)$ and $`S\subseteq[m]`$ take a column with precisely $S$ active on both of these groups and all other bits zero. Call the target point $`p_{ij}(S)`$. Its target slack is exactly

```math
h^2-w\cdot p_{ij}(S)=(h-|A_{ij}\cap S|)^2 .\qquad (2)
```

**Only one menu entry matters on this column.** Every other entry can vary arbitrarily with the row. This permits a bound on projections, which is stronger here than a bound on the fibers obtained by fixing the other entries. For instance a diagonal family of tuples may have singleton fibers and full coordinate projections.

## Projection bound and product count

Fix any $q\in Q$ and take all menus on which $`q\in F_Q(w)`$. Project this family onto entry $(i,j)$, giving a family $\mathcal A$ of subsets. For each member $A$ choose any realizing menu. Lift each $`p_{ij}(S)+q`$ once to the formulation of $R$. By additivity of support, the positive slack is exactly (2) for every such choice. In this paragraph take $h=1$.

At most $b$ rectangles cover the disjoint pairs $`(A,S)`$ with $A\in\mathcal A$, while avoiding intersection size one. Indeed every supporting slack is a nonnegative combination of the lift inequality slacks by affine Farkas. A possible nonnegative constant vanishes at an attained optimum. Equations vanish on the chosen lifts. Each inequality gives a rectangle where its multiplier and its slack are both positive. By [Kaibel and Weltge, proof of Theorem 1, pp. 3–4](https://arxiv.org/pdf/1307.3543v6#page=3), each rectangle contains at most $`2^m`$ disjoint pairs. The statement applies to a subset of rows by leaving the others out of every rectangle. Hence

```math
\sum_{A\in\mathcal A}2^{m-|A|}\le b\,2^m .
```

Give a nonempty $A$ mass proportional to $`2^{m-|A|}`$. The total weight is $`3^m-2^m`$ by counting disjoint pairs and omitting the empty row. Each projection therefore has probability at most $`b/((3/2)^m-1)`$. The menus covered by $q$ are contained in the product of these projections. Under independent sampling across entries the probability of that product is at most the reciprocal of (1). This does not assume independence of the events that $q$ wins. Equivalently decorate each entry with one arbitrary disjoint column and count the resulting tuples.

A union bound gives (1) for any list meeting all maximizing faces. Choosing one point per distinct face gives such a list. So does the vertex set, because every nonempty face contains a vertex. This counts vertices of $Q$ even though the optimizing faces may have positive dimension and different faces can intersect. In particular the binary log of (1) lower bounds the inequality count of any lift of $Q$, since distinct projected vertices lift to distinct faces determined by their tight inequality sets.

## Allowing error at one point

For general $h$ let $`d_w(q)=h_Q(w)-w\cdot q`$. Fix tolerance $D\ge0$ and project all menus satisfying $`d_w(q)\le D`$ onto one entry as before. Select one realizing menu for each projected row. The positive table on the very same columns now has entries $`(h-|A\cap S|)^2+d_w(q)`$. Pad each row by $`D-d_w(q)`$, a single nonnegative rank-one addition. Thus the padded table has nonnegative rank at most $b+2$, even allowing the constant in Farkas. This is exactly the input to [the earlier shattering proof](../small-defect/defect.md#proof) at `f9b6fcc5152b376414c024ce4ef0616c9196a543`. It uses only the table, so there is no need for a copy of $`C_m`$ as a summand of the lift on this block.

Specifically set $`L=\log_2(b+2)`$. For $`1\le h\le m/(256L)`$ and $`D=hm/(256L)`$ the projected family has at most $`2^{mH_2(1/8)}`$ rows, with binary entropy $`H_2`$. Indeed shattering $s$ positions gives $`s\lt h+8(h+D/h)L\le17m/256`$ using the shifted-rank bound cited there, followed by Sauer–Shelah. Sample each menu entry independently among $`\lfloor m/2\rfloor`$-sets. The probability that even one point from a fixed list of size $J$ achieves defect at most $D$ is at most

```math
J\left((m+1)2^{-m(1-H_2(1/8))}\right)^{g^2} .
```

For example choose $`m=\lceil256L\rceil`$ if it fits, with $h=1$. The same superlinear log order holds even at absolute defect one. The exact statement (1) is independent of this growing-shift input.

## Costs and checks

There are at most $`\binom n2`$ price entries, each with $`O(\log(2h))`$ bits plus indices. A row is specified by $`g^2m`$ membership bits. Each cross wire uses two membership tests and the equality of its positions. Printing costs $`O(n^2\log(2n))`$ bit operations with direct indexing. Prices scaled by $s\gt0$ scale both the allowed defect and the slack gap by $s$. For the invertible change $`z_{ij}=x_i+x_j-2x_ix_j`$ substitute the product by the difference of singles sum and XOR divided by two, then double the entire price. Singles aggregate at most $n-1$ contributions and the test is unchanged with twice the threshold. These claims concern explicit test rows. The identities require one lift shared by all rows.

Run `python3 -B menus.py` here. The four exact replays check 20,736, 448, 256 and 1,048,576 binary scores, including all winners, XOR recoding and the respective 1296, 56, 32 and 8192 isolated columns. They also check all 512 subfamilies in a two-entry example, with 462 strict mass inequalities. [Menus.lean](Menus.lean) proves the block bound, simultaneous penalty identity with equality criterion, isolated slack and the product covering theorem given the per-coordinate cardinality premises. Run from the root

```sh
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Menus.lean")
```

The four printed axiom lists use only `propext`, `Classical.choice` and `Quot.sound` where needed. The wiring interpretation, Farkas and rectangle applications and asymptotic choices are human proofs. The earlier [FACE formalization](../face-transfer/Buckets.lean) contains the rectangle count.

The [program cover test](../../../../../../CONTROL.md) already applies rectangles to a common optimizer. The [supervisor's prefix proof](../../reports/2026-12-30-025116-prefix-faces.md) at `fe9030ddeae05df18f959085b8d8bd16d0da82c2` gave the independent ordering idea and an unconditional positive price. Here the product argument uses many **independently variable slack tables** on one set of target coordinates. It concerns the negative term conditional on positive cost.
