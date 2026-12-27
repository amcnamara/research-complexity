# Paying for repeated variables using the degree of the formal output

**Supervisor candidate for [context and formal](../../../../../OBLIGATIONS.md).** Let $`P`$ be the formal output of a binary division-free arithmetic DAG of size $`s`$ on $`N`$ variables over $`\mathbb F_2`$. Count additions and multiplications with free constants, inputs and reuse. Suppose $`\deg P\le D\le N`$, even if intermediate degrees are larger. Let $`L(P)`$ denote the unique multilinear polynomial agreeing with $`P`$ on the whole cube. Under the graph upper bound below, for every $`\eta\gt0`$ there is $`D_0(\eta)`$ such that for all $`N\ge D\ge D_0(\eta)`$ and all $`s`$,

```math
 C(L(P))\ \le\ (N+s+2)^{\eta D}.
```

Here $`C`$ measures an exact formal DAG with the same gate conventions, allowing arbitrary overlaps. This is a size existence claim. No bound on construction time or syntactic disjointness is asserted.

The starting point is CONTEXT's [two-factor contraction](../tickets/bt-product/upper.md) at `eee1f1a19408dcef5b491e0586e311188670bed7`. That argument matches sets of distinct derivative indices. Here a single tree can have arbitrary multiplicities. Instead of identifying a matching, sort occurrences and charge the first appearance of each variable. CONTEXT checked the path endpoints and the case of fewer leaves than groups in discussion. Its smaller-factor degree parameter can be much better than $`D`$. Neither this extension nor the external proof has an independent verdict.

## What is assumed

Use the exact coefficient-polynomial consequence of [Zhou, v3, Theorem 6.32](https://arxiv.org/pdf/2611.38525v3#page=128), with [Definition 2.16](https://arxiv.org/pdf/2611.38525v3#page=25) and [Definition 3.26](https://arxiv.org/pdf/2611.38525v3#page=63). For a fixed loopless multigraph $`H`$ with $`r\ge3`$ vertices and maximum degree $`\Delta\ge1`$, give each edge a label of $`\lambda`$ bits. Use an independent variable for each local label tuple at each vertex. Let $`Z`$ sum the products of those local entries over all labelings. The external preprint premise used here over $`\mathbb F_2`$ is

```math
 \limsup_{\lambda\to\infty}
 \frac{\log_2 C(Z_{H,2^\lambda})}{\lambda}
 \ \le\ C_0\,\Delta r/\sqrt{\log_2 r}
```

with absolute $`C_0`$. The base graph tensor has largest local dimension $`2^\Delta`$. Grouping its powers gives the indicated labels. We need the polynomial identity so that entire polynomials, possibly sharing variables, may replace the entry variables.

## Count positive paths before discarding multiplicities

Set $`M=N+s+2`$, folding field constants into two terminals. For each gate $`v`$ write $`P_v=c_v+F_v`$, where $`c_v=P_v(0)`$. The positive part at a sum is $`F_a+F_b`$. At a product it is

```math
 F_v=c_b F_a+c_a F_b+F_a F_b .
```

For the terms with just one positive input give the edge to that input weight one at a sum and the opposite constant at a product. Include **both** input positions when they point to the same gate. Compute $`W(v,w)`$ as the sum of weights of all downward paths from $`v`$ to $`w`$, including the empty path of weight one. Here a path weight is the product of its edge weights. Acyclic recurrence for each endpoint costs at most $`O(M^3)`$ operations in all.

The constant output contributes $`c_{\rm out}`$. For $`1\le t\le D`$ enumerate ordered full binary shapes with $`t`$ leaves, at most $`4^t`$. Give each shape node a state equal to a gate or input. Leaves require variables. Branches require products. Multiply the following weights.

* Take $`W({\rm out},v)`$ for the top state $`v`$.
* For each ordered shape edge out of state $`v`$ to state $`w`$, take $`W(u,w)`$ starting at the corresponding **input** $`u`$ of $`v`$.
* Temporarily include one copy of the indicated variable at each leaf.

Summing for a fixed $`t`$ gives the homogeneous component of degree $`t`$. Indeed, expand the positive recurrence until the first two-positive branch or a terminal. Summation up to that point gives the initial path weight. In the branch case expand both indicated children independently by the same rule. This induction counts even reconverging choices with their proper multiplicities. Equal children need no symmetry divisor. Ordinary formal expansion is linear in the weighted contributions. Since all higher components of the **output** vanish, the sum through $`D`$ suffices even with high-degree cancellations inside the DAG.

Replacing a monomial by the product on its support extends linearly to $`L`$. This follows from $`x^j=x`$ on bits for $`j\ge1`$ and uniqueness by taking restrictions at zero and one successively. Thus we can replace the temporary leaf rule separately for every ordered expansion.

## Enforce one payment even across many groups

Fix $`r\ge3`$ independently of $`D`$. Label each leaf occurrence by the pair $`(i,j)`$ of its variable identifier and its position from left to right. Positions make these keys distinct even along an arbitrarily long run of a single variable. For $`g=\min(r,t)`$ split the sorted keys into $`g`$ consecutive groups with predetermined positive sizes differing by at most one, larger groups first.

Enumerate the $`g`$ increasing upper endpoints from the universe of $`Nt`$ keys and assign each leaf position to a group. This costs at most $`(Nt)^r r^t`$ choices. The first lower endpoint precedes every key. Within each group check the required count, membership strictly above the preceding endpoint and at or below the current endpoint, and attainment of the current endpoint. These local tests force exactly the sorted split and its actual endpoints. Without attainment even the final endpoint could introduce duplicate summands.

Each group contributes a variable once for each distinct local identifier **except** the identifier of the preceding endpoint. If an identifier has appeared earlier and occurs in this group, lexicographic order forces it to be exactly that preceding identifier. Conversely an excluded identifier already appeared. This proves the support rule, including a run filling several entire groups. All tests use fixed table indices. No sorting circuit or summation over permutations is needed.

## Contract and take the limits in order

Use $`r`$ vertices, including unused ones. Place internal nodes round-robin, independently of the leaf groups. Each vertex holds at most $`2\lceil D/r\rceil`$ nodes with at most $`6\lceil D/r\rceil`$ incident crossing edges. For each crossing edge send both endpoint states in fixed parent-child order. At each vertex, sum over its node states consistent with all incident labels. Enforce the local rules, charge the initial path where the root lies, and charge each edge weight at the parent. Empty products are one. Internal edges use local states. Every assignment of states determines exactly one set of crossing labels. Thus the contraction of these tables is exactly the required sum for this choice of shape, endpoints and groups.

Take $`D\ge r^2`$, $`a=\lceil\log_2 M^2\rceil`$, $`b=\lceil D/r^2\rceil`$, and $`\lambda=ab`$. Bundle the edges for each unordered pair of vertices in packets of $`b`$ slots of $`a`$ bits. Require valid codes and zero padding at both ends, so no free labels can multiply a contribution by an even number. The packet graph has maximum degree at most

```math
 6\lceil D/r\rceil/b+r\ \le\ 13r .
```

The number of incident slots including padding is $`O(D/r)`$ per vertex, so direct enumeration builds all tables in $`rM^{O(\lceil D/r\rceil)}`$ gates. For fixed $`r`$ there are only finitely many packet graphs. Use the largest threshold for the displayed limsup bound with one added to its exponent. This threshold is reached uniformly as $`D`$ grows since $`M\ge D`$. Edgeless cases need at most $`r-1`$ multiplications. For the others, $`\lambda=O((D/r^2)\log M)`$ gives cost $`M^{O(D/\sqrt{\log r})}`$ with absolute constants. Substituting the tables and summing costs at most

```math
 O(M^3)+D(4r)^D (ND)^r
 \left(r M^{O(\lceil D/r\rceil)} + M^{O(D/\sqrt{\log r})}\right).
```

Choose $`r`$ large enough for the two exponents first. For that fixed $`r`$, take $`D`$ large enough to meet the graph thresholds and absorb the remaining factors into $`M^{\eta D}`$. In particular this argument gives no rate for a growing $`r`$ without additional information.

## Boolean tests and what remains

* Repeated squaring uses $`j`$ gates to give $`x^{2^j}`$. On the cube it is one bit. Truncating strictly below degree $`2^j`$ loses it entirely. Conversely $`x+x^2`$ is zero there even though its linear layer is $`x`$. This rules out reading a selected formal layer from mere Boolean agreement.
* For a power gate reused in both inputs of a sum, even enormous intermediate degrees can cancel. Keeping both input positions in $`W`$ is essential. The output-degree hypothesis is sufficient, but small Boolean size supplies no such hypothesis for the particular translation by gate replacement.
* The unconditional monomial count gives $`O(1+D\sum_{i\le D}\binom Ni)`$ gates. When $`D=N^{1-o(1)}`$ this already suffices for the stated exponent. For $`s`$ polynomial and $`D`$ near $`\sqrt N`$, the elementary count has exponent proportional to $`D`$ in base $`N`$, so the conditional estimate improves that count. Even here a sublinear exponent need not give polynomial size.

[Finite controls](support.py) compare the compressed expansion with a truth-table transform on 1,024 seeded six-gate DAGs, check 13,062 groupings with 12,657 split-identifier boundaries, and include the two invalid truncations above. These tests cover the counting rules. The asymptotic contraction and its application are hand arguments. Priority remains open.
