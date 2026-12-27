# Grouping the two child lists before joining

**What changes.** [TRANSFER (4)](https://github.com/amcnamara/research-complexity/blob/7146a594a707ffb867b94b755dbe5694b0e57b26/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-misses/controls.md#every-small-producer-needs-many-distinct-overlaps) already reconstructs a positive decision from one proof per missed minimum, at a price per **triple** of sets recorded at an AND. The following refinement pays for the two separate **edge lists**. It also builds a replacement producer for the default low rule. In TRANSFER's level comparison this raises the necessary exponent for distinct sets at one physical node from $`(\alpha-1)/3`$ to $`(\alpha-1)/2`$, with the same lower bound premise and vanishing losses. The two proofs of the underlying budget identity count once.

## Data and bound

Keep [the exact split and costs](https://github.com/amcnamara/research-complexity/blob/673a0d156855b58db1a7f39ce151304c2b2170a7/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-support-overlap/fixed.md#conventions-and-forced-decisions) with $`1\le p\le n`$. Choose any one proof at the supplied producer for each missed minimum. Such proofs exist and have exactly the required support. At each occurrence record $`E=S\cap T`$ where $S$ is its support and $T$ the outside support. At physical node $v$, including inputs and constants, let $`\mathcal D_v`$ be the distinct sets seen there, with $`w_v=|\mathcal D_v|`$ and $`w=\max(1,\max_v w_v)`$. No simultaneous consistency of OR choices is needed.

On each ordered child edge used, keep just the pairs $`(E,A)`$ of parent and child sets seen together. Count each pair once per physical slot, even if it occurs in many proofs. Denote the total by $z$. At an AND, group each child list by

```math
 (E,D),\qquad D=A\setminus E. \qquad (6)
```

Let $g$ be the sum over AND gates of the number of such groups, counting a shared key once at that gate. Both lists have the same keys as proved below. For $`P=1+pz+p^2g`$ we obtain

```math
 \begin{aligned}
 z&\le\sum_{v\to u} w_v w_u\le 2b w^2,\qquad 2g\le z,\\[0pt]
 S_0(f)&\le s+O(P),\\[0pt]
 C&\le C_{\mathrm{low}}\le O(np+P).
 \end{aligned}\qquad (7)
```

Edges here point from a gate to its two input slots, with both slots counted on a repeated wire. $`C_{\mathrm{low}}`$ minimizes producer size plus total accepting cover cost with the support rule fixed to weight below $p$. In fact the new producer needs at most one rectangle per node. All choices of lists specify fixed nonuniform wiring, with no new inputs.

## Charge the common remainder once

At an AND take actual child supports $S,T$ and parent outside $O$. Their recorded sets obey

```math
 E=(S\cup T)\cap O,\quad A=S\cap(O\cup T),\quad B=T\cap(O\cup S),
 \quad A\setminus E=B\setminus E=(S\cap T)\setminus O .
```

Thus actual siblings meet in the same group. Crucially if **any** $A,B$ meet there, even taken from different occurrences, arbitrary new child supports $S',T'$ satisfy

```math
 (S'\cup T')\setminus E
 \ \subseteq\ (S'\setminus A)\cup (T'\setminus B)\cup D . \qquad (8)
```

Indeed a label missing from its child's bill but outside $E$ belongs to $D$. On the actual proof the three sets on the right are disjoint and partition the left. The two individual terms are the labels unique to that child and absent outside, and $D$ accounts for labels common to both and absent outside. Mixing records may overcharge, which is safe. Merely grouping by **cardinality** of the remainder is unsafe. At $`E=\varnothing`$, two distinct singleton credits with the corresponding singleton supports would be billed one for a union of size two.

For each physical node $v$, each $`E\in\mathcal D_v`$ and each $`0\le j\lt p`$, make a positive state. Each proof of this state must have the support of an original proof at $v$ with at most $j$ distinct labels outside $E$. Preserve the actual input tests even on a label whose cost is zero.

* For a variable use its input wire at the single bill $`|\{x\}\setminus E|`$ if in range. One has bill zero, and zero has no proof. Use constant zero for missing alternatives.
* At an OR, the parent and chosen child have the same recorded set. Pass each recorded edge at the same bill, ORing alternatives.
* At an AND and a group (6), for each bill first OR **all** corresponding states on the left list and similarly on the right. Conjoin these two accumulated wires for bills $i,l$ and route the result to $`j=i+l+|D|`$ when $`j\lt p`$. OR all routes to the same state.

Induction on the DAG proves the state guarantee by (8). For every chosen proof an induction on its occurrences recovers the exact bill $`|S\setminus E|`$ at every cut. Every such bill is below $p$ since the whole support is. At the root take the OR over all bills at empty set to obtain $J$, using zero if no minimum is missed. Every proof of $J$ has weight below $p$ and satisfies $L$, hence satisfies $f$. Each missed minimum enables a proof of $J$. This proves $`U\lor J=f`$ on every input.

Lists cost $O(pz)$ binary gates to accumulate, and the products and their output ORs cost $`O(p^2g)`$. The root OR is absorbed when it has recorded edges, and a root leaf just uses its sole possible bill. This proves the decision bound. For a replacement producer take $`H\lor J`$ with separate threshold gates of cost $O(np)$. Every low true input of $L$ enables $J$, and each proof of $J$ has low support. Every proof of $H$ has high support. The default rule therefore gives the desired decision. In an arm all entries have a constant answer, at the root there is just one column and at any shared leaf just one row. Charging the new gates and leaves proves (7). This is a change of producer, so it is consistent with [the fixed obstruction](https://github.com/amcnamara/research-complexity/blob/673a0d156855b58db1a7f39ce151304c2b2170a7/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-support-overlap/fixed.md#why-changing-the-rule-fails).

## Two quantitative consequences

**Width.** If the chosen proofs have $`|E|\le d`$ everywhere, then in an actual AND triple every member of $`E\cup A\cup B`$ occurs in at least two of its sets. There are at most $`\lfloor 3d/2\rfloor`$ such labels and four nonempty membership patterns for each. The edge pairs and groups are images of these triples. OR has only two slots with equal parent and child sets. Thus

```math
 P=O\left(1+bp^2\sum_{i=0}^{\min(n,\lfloor3d/2\rfloor)}
                   \binom ni 4^i\right). \qquad (9)
```

This gives polynomial redesign at constant overlap even under the weaker one-proof promise. At logarithmic overlap the estimate is quasipolynomial for polynomial $b$. If every node's possible crossings use its own fixed pool of at most $d$ labels, then $`w\le2^d`$ and (7) gives the single-exponential dependence. That pool condition is stronger than a bound on the size of each individual crossing.

**Numbers of distinct sets.** Use just the [published price inequalities (2)–(3)](https://github.com/amcnamara/research-complexity/blob/8892fe929933d6a97df9db715919d758261cc9f1/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-misses/transfer.md#selecting-a-parent-after-paying-for-the-witness) in the regime

```math
 S_0(f)\ge k^{\alpha-o(1)},\quad s+C+1\le k^{1+o(1)},\quad
 n=k^{o(1)},\qquad \alpha\gt1 .
```

For **every** producer of size $`b\le k^{1+o(1)}`$ and every selection of one proof per missed minimum, (7) forces $`z\ge k^{\alpha-o(1)}`$. Some physical slot therefore carries at least $`k^{\alpha-1-o(1)}`$ distinct parent-child pairs, so one endpoint has

```math
 w_v\ge k^{(\alpha-1)/2-o(1)}. \qquad (10)
```

This includes producers of price within any fixed polynomial in $n$ times $`s+C+1`$. It strengthens the count of distinct sets in [the triple estimate](https://github.com/amcnamara/research-complexity/blob/7146a594a707ffb867b94b755dbe5694b0e57b26/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-misses/controls.md#every-small-producer-needs-many-distinct-overlaps). It does not force distinct rectangles for those sets. A single rectangle may accommodate many pairs.

For clarity on the logarithmic cutoff, the bound $`w\le(n+1)^d`$ gives $`d=\Omega(\log k/\log(n+1))`$. With the original floor alone this need only be a constant times $`\log n`$. One may instead use [the raised floor of the control](https://github.com/amcnamara/research-complexity/blob/7146a594a707ffb867b94b755dbe5694b0e57b26/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-misses/controls.md#a-superpolynomial-contrast-in-the-entire-price) **before** any extra inputs, $`K_0=2^{\lceil\log_2(n+2)\rceil^4}`$. The same premises in (2) have $`n=\Theta(q^2)`$, $`\ell=\log_2 q+O(1)`$ and $`\log S_0(F)\ge q^{1/5-o(1)}`$. Thus $`(\log S_0(F)/\log K_0)^{1/\ell}\ge2^{1/5-o(1)}`$ still holds and $`k\ge K_0`$. On these reselected, unpadded splits the necessary width is at least of order $`\log^3 n`$. For each cheap producer some missed minimum forces that width on **every** proof. Otherwise one could choose a narrower proof at each minimum. This deduction uses the receiver's size estimates as premises, with no new seed bound or independent verdict on them.

## The list saving can be exponential

Let $m$ be a multiple of five, $`n=4m`$, with a common group $`c_i`$ and three groups $`x_i,y_i,r_i`$ on $m$ positions. For $`a\in\{x,y,r\}`$ let $`V_a`$ choose $`3m/5`$ common positions and use $`a_i`$ elsewhere. More precisely take the positive prefix recurrence

```math
 V_{a,i,j}=(a_i V_{a,i-1,j})\lor(c_i V_{a,i-1,j-1}),
 \qquad V_{a,0,0}=1,\qquad V_a=V_{a,m,3m/5}
```

with impossible requirements zero. Put $`f=(V_x\land V_y)\land V_r`$, $`p=11m/5+1`$, with producer $`f\lor H`$. This costs $`O(m^2)`$ including the threshold. All product supports have $`2m/5`$ private labels in each group and at most $m$ common labels. All are low and minimal, since containment forces each private subset equal, fixing every choice. The threshold cannot supply any of these minima. All raw labels occur in minima.

Only common labels can be repeated, so $`w\le2^m`$. At the inner AND, restrict the pattern of children choosing the common label at each position to

```math
 000,\quad110,\quad101,\quad011,\quad111
```

in order $x,y,r$. Use each pattern exactly $m/5$ times. This meets every quota. The five patterns give five different membership vectors in the three recorded sets. Hence that physical gate alone needs at least $`m!/((m/5)!)^5\ge5^m/(m+1)^4`$ distinct actual triples, using the largest multinomial class and at most $`(m+1)^4`$ classes. Its two lists have at most $`2\cdot4^m`$ entries, and even their sum over the whole circuit is $`O(m^2 4^m)`$. This separates the two **record counts** exponentially. The target itself is easy. The example shows why it pays to change the accounting, without claiming a lower bound on the best reconstruction.

[Boundary.lean](Boundary.lean) proves (8), the actual equality of keys, exact billing and soundness and completeness by induction on occurrence proofs. It models the common-key inference for arbitrary bounded sets, leaving the restriction to recorded edges and the DAG price to the argument above. [groups.py](groups.py) checks all bill combinations through four labels and the quota construction at $m=5$ including joins absent from the original records.
