# Repeated star replacements with arbitrary omissions

**Theorem.** Take the [star tests and pool condition (1)](rows.md) and let $F$ denote native HALF-CLIQUE. For the following ordered pairs of weights, even after retaining any nonempty subsequence, no nondecreasing rank in the specified range can pass the scheduled test below. All sufficiently large $v$ are covered.

Use $`m,s_0,J,t`$ from the replacement lemma. Put

```math
\begin{aligned}
W_0&=\binom h2+h s_0+2tm,\qquad L=4m,\\[0pt]
1\le K&\le t(2J-1),\qquad
(a_i,c_i)=(W_0+Li,W_0+Li+L-1),\qquad 0\le i\lt K.
\end{aligned}
\qquad (5)
```

Keep $p$ pairs in increasing order, $`1\le p\le K`$. The rank $R$ can take values from zero through $`p-1`$. It and the whole pool can be chosen **after** the retained schedule is known. At each retained original position $i$, let $j$ be its new index starting at zero. Require just the following implication.

> For each yes $x$ of weight $`a_i`$ at rank $j$, choose at most $b$ true tests. Every no $y$ of weight $`c_i`$ keeping them true must have rank strictly greater than $j$.

No consistency across choices for different yes inputs is imposed. No requirement is placed at a skipped rank. The upper endpoint in (5) is $`\Theta(n/b)`$, with absolute constants. Thus a global representation with this implication on all heavier no inputs, using $K$ possible ranks, requires

```math
Kb=\Omega(n).
\qquad (6)
```

For this corollary keep every pair. If $K$ already exceeds the range in (5), the order bound holds directly. For subsequences the bound is on the **original** number $K$.

## Alternating two groups

Fix the proposed representation. Use the graph of [the replacement lemma](rows.md#the-replacement-lemma) for its pool. One advance at a core vertex adds its next $m$ cross edges. Choose two disjoint groups $A,B$ of $`4t`$ core vertices each. All other core vertices stay at level zero. Initially $A$ is at level zero, and $B$ has $`2t`$ vertices at zero and $`2t`$ at one. This gives weight $`W_0`$.

A block has $t$ steps, with the following states at entry. “Split” means that each indicated level holds exactly half the group.

| Block | Active group | Other group |
|---|---|---|
| $`2r`$ | $A$ all at $r$ | $B$ split between $r$ and $`r+1`$ |
| $`2r+1`$ | $B$ all at $`r+1`$ | $A$ split between $r$ and $`r+1`$ |

Each step advances two still unadvanced vertices in the active group and two vertices from the lower half of the other group. The latter choice is arbitrary. Before step $`\ell`$ of the block, starting at zero, there are $`4t-2\ell\ge2t+2`$ available active vertices and $`2t-2\ell\ge2`$ available in the other group. At the end the active group is split, and the other group is uniform. This proves the table by induction, independently of which available vertices were used. The last allowed block is $`2J-2`$, so nobody advances past $J$. Stop even in mid-block when the $K$ original steps run out.

## Exact hits only

Before step $i$ let the current graph be $`x_i`$. Its weight is $`a_i`$, and it contains the core clique. Maintain $`R(x_i)\ge j`$, where $j$ now counts retained pairs strictly before $i$. This holds initially.

* For an omitted pair, or a retained pair with $`R(x_i)\gt j`$, use any available vertices for the four advances. This adds $L$ distinct edges, so monotonicity suffices even if the required minimum rank rises by one.
* At a retained equality take the chosen tests and use [the common endpoint choice (4)](rows.md#choosing-endpoints-online) on the available active vertices. Let $e$ be their selected edge. Advance both endpoints and the two other vertices to form $`x_{i+1}`$. The graph $`y=x_{i+1}\setminus\{e\}`$ has weight $`c_i`$. The only possible $h$-clique even at the maximum levels was the core, so $F(y)=0$. Both endpoint values in every chosen test are preserved or increased by (2) and the choice of edge. All other rows only gain neighbors. Hence every chosen test stays true. The implication gives $`R(y)\gt j`$ and restoring $e$ gives $`R(x_{i+1})\ge j+1`$.

After $K$ steps the rank is at least $p$, a contradiction. Every original step pays for all four advances, including an omitted step at equality. Both signed layers exist at every position by running the blocks with arbitrary endpoints and deleting the chosen edge for the no. The argument uses no assumption on ordinary circuit size.

## Why this applies to an actual schedule

Use the original weights in (5) at the consecutive yes and no positions of the full alternating domains in [SYNTH (5)–(8)](https://github.com/amcnamara/research-complexity/blob/a2d36e03150bfd6efa9d270c546850f27412fe2f/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-laws/windows.md#a-polynomial-number-of-schedules). They strictly increase. Choose the anchor bins containing the specified weights. Anchor labels never decrease and each intermediate position lies in the prescribed range. For parameters retaining a positive fraction, a nonempty subsequence remains and its domains contain the two specified signed layers of each surviving pair. The construction of the graph comes **after** choosing the representation on this leaf. This is the [retained-pair argument](https://github.com/amcnamara/research-complexity/blob/6782aa74535cb0831270123addf3395ad043a01a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/retained-pairs.md) with new starting weight, spacing and supply of cross edges.

It follows that even fresh wiring on each schedule cannot make these certificates work on every leaf. This conclusion concerns ranks with the quoted implication. The moving-window theorem for arbitrary positive circuits, and hardness against all such circuits, are separate questions.
