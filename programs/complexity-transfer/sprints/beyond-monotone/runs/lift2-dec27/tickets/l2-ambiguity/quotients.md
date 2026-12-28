# One NOT for many projections and all their possible lifts

On the [same host and cost convention](price.md), use a fixed list of $N$ tests with no test index supplied. Each test specifies linear maps $`\psi_u:\mathbb F_2^4\longrightarrow\mathbb F_2^4`$ at the vertices and a forest on those vertices, which need not follow host edges. Apply the maps to the incident slopes of the **same** edge vector to form

```math
\Psi:\mathbb F_2^{E}\longrightarrow(\mathbb F_2^4)^{V(G)},\qquad
d=\dim\ker\Psi .
```

Only the fixed matrices enter $d$. In particular it is not a promise about the number of witnesses on a given word.

Start with all available local labels as in [the pair calculation](price.md#local-spaces-used-by-both-charges). Repeatedly apply the singleton and pair rules there, and also require each singleton label to extend to some choice of current vertex labels with odd total right side. In this last test ignore edges and pairs. Either parity from each vertex is a positive OR on availability, and the two possible totals combine by ORs of ANDs. This local projection of a single global equation is charged in every round. Call the resulting lists $`A_u,A_{uw}`$. They are affine or empty by projection and intersection, and retain every true odd witness. All pairs project onto their two singletons. This costs $`O(P^5)`$ positive gates on availability in total, since $`O(P^2)`$ rounds suffice, with $`O(P^3)`$ gates for pair updates and at most $`O(P^2)`$ for the parity test per round.

For one test, project the singletons to the values $`\psi_u(s_u)`$, ignoring the right sides. On each forest edge take the joint projection of its pair. Let $F(x)$ be the set of words of projected values satisfying these unary and binary constraints on the forest. We do **not** require $F(x)$ to lie in the image of $`\Psi`$. Each member of $`\mathcal W(x)`$ gives a member of $F(x)$. The latter set is empty or affine.

### Claim at the literal cap

Assign each test its own integer $`h\ge0`$. Accept all $U$. Reject every $`x\in V`$ for which at least one test has $`|F(x)|\le 2^h`$. The full cost of one nonuniform circuit is **one NOT** and

```math
O\left(P^5+P^2\sum_{\mathrm{tests}}\left(4^h+P2^h+2^{h+d}\right)\right)
\qquad (1)
```

binary gates. Empty input stars can also always be rejected by an increasing nonemptiness guard. All numerical conditions on the test list below concern cost only. There is no error probability on the input.

For example one can take $`N\le P^2`$, $`h=\lfloor(2-\eta)\ell\rfloor`$ and $`d\le2\ell`$, with any fixed $`0\lt\eta\lt1`$. Or use a single test with $`h=\lfloor(3-\eta)\ell\rfloor`$, $`d\le3\ell`$. More generally $`N\le P^a`$, $`h\le b\ell`$, $`d\le c\ell`$ fit whenever

```math
a+2b\lt6,\qquad a+b\lt5,\qquad a+b+c\lt6 .
```

The total size is then $`o(P^8)`$, leaving room to include the [previous union and charges](price.md#combine-before-selecting) in the same rank budget. Use two ranks for this test, taking the single producer as the cut. Thus with the retained $`Z_G`$ the three-premise lower and attained upper are still $`\ell-\log_2\ell+O(1)`$ on the enlarged coverage, including its intersection with the requested union.

### Count without finding an optimizing test

If the singleton lists are nonempty, each forest component admits every root value and every edge choice by induction outwards, using the onto projections. Orient away from arbitrary fixed roots. The binary logarithm of the number of assignments is the sum of the root dimensions and, at each nonroot, the dimension of the fiber over a fixed parent value in the projected pair. This dimension is constant over the parent values that occur, by affinity. To test that such a dimension is at least $i$, take the OR over parent values and affinely independent sets of $i+1$ compatible child values with that **same** parent. All these are fixed finite tables of positive gates. Combined with nonemptiness, thresholding the sum gives $`[|F(x)|\gt 2^h]`$ positively on availability for each test in $`O(P^2)`$ gates. Thresholds beyond the size range have constant outputs.

## A circuit on the available labels

For each test we will compute a positive function on label availability which has the following two properties.

* It is one whenever there is an odd witness, on **every** input.
* Whenever $`|F(x)|\le 2^h`$ it is the true odd-witness existence bit.

The cost saving uses the fact that the differences of an affine space of order at most $`2^h`$ number at most $`2^h`$, even though the positions of the varying labels are unknown. This strengthens the collision count used for [bounded live histories](https://github.com/amcnamara/research-complexity/blob/9494b833a8252ab1ad3c4c615069bc9f0e5478d4/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-total-deletions/histories.md#a-common-list) in the present setting.

Choose a binary linear map $H$ from projected words to $h+1$ bits. It is a sum of fixed local contributions $`H_u(z_u)`$. A uniform linear map kills a given nonzero difference with probability $`2^{-(h+1)}`$. Hence on any one input with the stated small $F(x)$ the chance of noninjectivity there is less than one half. Taking $P+1$ independent maps and a union bound over $`2^P`$ words, fix a list such that each such word has an injective map on its own forest set. Fix one list per test. This is existence of fixed wiring.

### Obtain exact coordinate possibilities in every bucket

For one map compute the occupancy of every bucket $H(z)=a$, and for each site and each value there whether some forest assignment in that bucket takes that value. These are monotone functions of the unary and binary tables. Here is an explicit size bound that also handles a vertex of large forest degree.

Use a dummy singleton root to join the trees. For every directed edge store a message for each value at the receiving end and each sum on the sending side. It says there is an assignment on the sending side with this sum compatible across the edge with that value. To send from $u$ conditional on $`z_u`$, convolve the incoming arrays except the one from the receiver, then shift by $`H_u(z_u)`$, require the unary test, and OR over the $`z_u`$ compatible with the receiver. Convolution over the binary group uses at each output $a$ the OR over $b$ of the two entries at $b,a+b$ ANDed. The empty product has just sum zero. A first sweep towards the root gives descendant messages. A second, outwards, uses prefix and suffix products of incoming arrays to omit any one edge in constant further convolutions per neighbor and value. The full product at each vertex with its own unary test and shift gives the desired possibilities. Cutting a tree edge separates the two sets of variables, proving these recurrences in both directions. There are $O(P)$ convolutions at $`O(4^h)`$ cost each including the extra hash bit.

### Enforce shared slopes and right sides

Choose a fixed linear right inverse on the image of $`\Psi`$, extended linearly to the whole word space, denoted $B$. At an occupied bucket read both rails of each projected bit by ORs over the respective possible values. Compute the vector $Bz$ in $`O(P^2)`$ binary gates with two-rail XORs. Enumerate every fixed vector $w$ of the kernel and use $s=Bz+w$. Addition of a constant bit here just interchanges two rails. Require $`\Psi(s)=z`$ and the availability at each site of a label with those slopes. Compute both possible total parities of the right sides by adding the local sets, and require one possible. This uses $O(P)$ gates for each $w$ since every site has four slopes. All references to an actual local label use only **positive availability**. OR the answers over the lifts and occupied buckets.

When there is a witness its projected word is represented by all its own bits in its bucket. Every two-rail calculation is increasing in the supplied rails, so even a mixed bucket still carries the successful lift. When $H$ is injective on $F(x)$ every occupied bucket has just one word, with exact rails, and the check succeeds only on a genuine witness. Thus AND over the fixed maps gives both required properties. The price per map, including every lift, is

```math
O(P4^h+P^2 2^h+P2^{h+d}).
```

## Combine once

Let $D$ be the AND of all the test answers on availability, and $L$ the AND of all the tests' strict size violations. Physically use removal flags from the ports and dualize the **whole** two-output circuit, swapping the binary operations and constants. This gives $1-D$ and $1-L$ with increasing gates on the actual word. Negate just $1-L$ and OR with $1-D$. If every size limit fails, the decision accepts. Otherwise at least one test is exact and no test loses an odd witness, so the decision gives its absence correctly. This proves (1). It also explains why counting separate guards or NOTs for the many projections would overcharge the decision.

The fact that $`|\mathcal W(x)|`$ is small gives **no** upper bound on $`|F(x)|`$ in this argument. The next construction tests even a word-dependent choice among fixed projections. It separates this sufficient criterion from global uniqueness.
