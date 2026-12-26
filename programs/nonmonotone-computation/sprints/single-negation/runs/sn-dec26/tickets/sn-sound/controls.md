# What an arbitrary sound certificate can force

Use the [single-output model](wiring.md) and [rank test (2)](splice.md). These controls refute three general transfers. They separate the exact enabled language, decisions made within a proof, and the cost of bounding high-guard exceptions. The last section allows a new guard. None refutes a transfer that needs only the final answer with an arbitrary polynomial budget.

## A paid source and a sharp multiplicity bound

Take the [edge-label graph](splice.md#construction-and-both-restrictions) on $N$ vertices from two spanning paths. Thus $`e=\Theta(N)`$ edges, maximum degree four and at least $`d=N/20`$ crossing edges for every balanced set. Use occupancy $P$, conflict $Q$ and two fresh selector bits $`u_0,u_1`$. Let $Z$ be the conjunction of the all-zero label at every vertex and $W$ the OR of every label reporting any one. Set

```math
 D=P(u_0\lor u_1),\qquad G=Q\lor u_1\lor Z,\qquad
 H(z)=D(Q\lor u_1\lor z),\qquad f=H(\neg G).
```

The answer on the whole cube is $`D(u_1\lor W)`$. Indeed a conflict supplies a one report. With occupancy and no conflict there is exactly one label at each vertex, and $Z$ is equivalent to absence of any one report. Thus both the one-NOT source and a positive decision cost $`O(N)`$, including all tests. Neither constant substitution works in this source. At $`(u_0,u_1)=(1,0)`$ the zero cofactor $A$ misses every nonzero coherent edge word, while $D$ accepts the false all-zero orientation. A copy of the positive answer with all proofs accepted has one rectangle per nonempty matrix.

**Fix this redesign and allow any new producer, language and covers.** In the directed count from [the square proof](splice.md#from-a-directed-count-to-simultaneous-splices), use the $`2^e-1`$ nonzero edge words with selector zero, meaning $`(1,0)`$. A true proof support must use every vertex and the selected marker. Every conflict forces $`G=A=1`$ on an accepted splice. Thus no bank grouping or hardness assumption is needed. With $R$ covering rectangles at binary gates the extracted square has order at least

```math
 (2^e-1)/(2^{e-d+1}R)\ge 2^{d-2}/R.
```

In particular $`L\ge 2^{d-2}`$ by summing over the rectangles. No fixed polynomial in the paid costs bounds the correction rank, even if a new language and producer of polynomial cost are allowed for this redesign.

Now cover the high-guard entries **inside each accepting rectangle**. On accepted supports $`G=A=Q\lor u_1`$. In fact $`Z=1`$ and $`W=1`$ together imply a conflict. For polynomial $R$ and polynomially many additional rectangles per accepting rectangle, the minimum possible maximum multiplicity is

```math
 \Theta(N/\log N).
```

For the lower bound the inclusion-exclusion estimate in [the rank argument](splice.md#what-the-square-costs) gives $`2^{d-2}\le R\sum_{i=0}^{\min(j,u)}\binom ui\le R(1+u)^j`$ for local cover size $u$ and multiplicity $j$. The last inequality encodes a subset by a sorted padded list. For the upper bound partition the edges into groups of at most $`\lfloor\log_2 N\rfloor`$. In each group partition the rows by which of the two values are reported inside for each edge. There are at most $`4^{\lfloor\log_2 N\rfloor}`$ patterns. Pair each row class with all columns that together with that pattern cause a conflict in the group. These rectangles are disjoint within a group and work for arbitrary overlapping supports. Two more rectangles test the selector inside or outside. This uses $`O(N^3)`$ additional rectangles per accepting rectangle with the claimed multiplicity. Even the number of extra rectangles summed over the producer is polynomial for polynomial $R$. Using single-edge groups instead gives $`O(N)`$ rectangles per accepting rectangle, at multiplicity $`O(N)`$.

This answers a stronger local test than asking for a cover of acceptance alone. Even adding polynomial covers of the high entries cannot guarantee a polynomial rank correction on a supplied redesign. Allowing a positive redesign here removes the entire issue.

## An arbitrary compulsory tag and an expensive single bit

Consider two proposed rules for compiling **any supplied witness** under the ticket's charges.

1. Compute $`J_K`$ exactly on raw inputs, then OR with $A$.
2. At a producer output OR compute the two alternatives separately, with freedom to discard proofs inside either branch or to change their behavior off the positive misses. On a miss require some branch to fire and allow it to fire only if it has an enabled accepted proof through its tag.

Neither rule has polynomial cost. Even ordinary Boolean circuits with all negations paid can require $`\Omega(2^e/e)`$ gates for either task on this same linear source.

Use the same $D$ as a balanced conjunction of blocks. Each vertex block is an OR over its labels, and one more block is the selector OR. Let $`V=D\land D`$ and the output be $`V\lor V`$, with tags zero and one. **Both wires at each of these two gates read the same physical child.** A proof of $D$ chooses exactly one letter per block, with one proof per word of choices. A complete proof chooses a tag and two independent words.

Choose an arbitrary Boolean map $h$ on the nonzero coherent $e$-bit words, extended by zero at the all-zero word. Accept as follows.

* Accept both tags on unequal words. A different vertex label supplies disagreeing reports at the same vertex. A different selector supplies $`u_1`$. Both cases are true via $A$.
* On two equal words with an internal conflict accept both tags, again via $A$.
* On two equal coherent words $w$ with selector zero, accept just tag $`h(w)`$ if $w$ is nonzero, and neither tag for the zero word.
* On two equal coherent words $w$ with selector one, accept both tags if $`h(w)=1`$ and neither otherwise.

This single language is sound and covers every true miss. For any hole at or below $D$, the column fixes the entire other invocation of $D$, the tag, and all choices outside the hole. At most **one** filling can lose, since all other fillings give unequal words. This holds across the common matrix of both invocations. Use one rectangle for all-one columns. For each position and possible letter inside the hole take the rows reporting that letter and columns with a unique losing row reporting a different letter there. This covers all other ones. Inside a block OR the same argument uses its single position. The gate $V$ has at most two columns and the root one. Including all gates and covers, $`b=O(N)`$ and $`R=O(N\log N)`$, by summing the block counts over balanced levels. Leaves cost $`O(N)`$ more.

At a coherent orientation with selector one and no other inputs enabled, $`J_K=h(w)`$. Even if we allow both tags whenever either was accepted, $`J_K`$ is unchanged and acceptance then depends only on support. At a nonzero coherent orientation with selector zero and no extra inputs, the only permissible successful tag in the original language is $`h(w)`$. Thus the tag-one answer of rule 2 must also realize $h$ on that test set. This remains necessary for every sublanguage still covering the misses, even when behavior on high inputs is ignored. It also applies if all circuit work is shared between the two tag answers.

There are $`2^{2^e-1}`$ choices of $h$. On $`O(e)`$ raw inputs, ordinary circuits of size at most $q$ have log count $`O((q+1)\log_2(q+e+2))`$ by listing each gate and its earlier arguments and designating an output. With $`q=\lfloor c2^e/e\rfloor`$ for sufficiently small absolute $c$, even the union of the two sets of functions obtained by the two restrictions misses some $h$. This gives one instance hard for both rules. No complexity of specifying $h$ or deciding rectangle-side membership was charged in the ticket. If those descriptions are also priced, this counting argument does not apply.

The freedom to change the **language** matters. The positive answer above ignores the tag. The [finite test](tags.py) enumerates both syntactic uses, tag readings, the support-only variant and all raw inputs of a two-edge example.

## Even a new guard under a fixed size cap

For this section alone, assume the [sparse matching statement, `degreeThree_lower_bound`](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L82-L94). It concerns all pair bits on subgraphs of selected degree-three hosts. Use the [checked logarithmic comparison](https://github.com/amcnamara/research-complexity/blob/05f3ab61e48a1b7f2d13c730c6dfb838bf67d134/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-price/review.md#an-independent-level-comparison) with deletion count one. Along unbounded $k$ there are increasing bits $g$ on $`k^{o(1)}`$ inputs with positive size at least $`k^{2-o(1)}`$ and one-NOT size $`O(k)`$. The comparison gives two weight children of positive size at most $k$. Use the upper child on high weights and the lower child otherwise, with a single complemented weight test and both positive children paid. This is the same imported gap as in the [default-table price](https://github.com/amcnamara/research-complexity/blob/005526c2a70f35229216dd9be868ea4bd5f71be2/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-one-product/price.md#consequence-with-the-published-one-not-size-comparison).

**Cap the positive witness as well.** If $`S_0(g)\gt k^2`$, fix a variable and keep the more expensive positive restriction, repeating until first at or below $`k^2`$. This terminates, and a parent of positive size $p$ has a child of size at least $`(p-2)/2`$ by the positive cofactor join. The resulting $f$ therefore has

```math
 k^{2-o(1)}\le S_0(f)\le k^2,\qquad S_1(f)=O(k).
```

Use (3) on a two-path graph with $`N=\Theta(k)`$ large enough that $`d\ge 4k`$. There are $`n=k^{o(1)}`$ base inputs or fewer. Let $`S=\Theta(k)`$ be the actual paid source size for the lift. One full witness uses the original redesign, a positive copy of the lifted answer of size at most $`k^2+O(k)`$, and at most one rectangle at any node. In particular the ticket's polynomial charges are genuinely achievable on this family.

Yet for **every** fixed $`\delta\gt0`$, every redesign of size $`t\le S^{2-\delta}`$ and every permissible producer and language, (2) requires $`L\ge 2^{\Omega(S)}`$ eventually. Indeed $`t\lt S_0(f)`$, so [the directed count](splice.md) gives $`L\ge 2^{d-n-1}`$ independently of the number of rectangles. With $`R=2^{o(S)}`$ one square already has exponential order. All new guards and all consumers are included. The obstruction disappears within $`O(S^2)`$ by positive redesign, which sets the mask to zero. This rules out recovering the extra rank condition with a fixed subquadratic redesign budget even if the supplied acceptance width was one. It gives no superpolynomial separation in the unrestricted redesign comparison.
