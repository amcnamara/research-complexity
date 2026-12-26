# How many probes must a masked repair combine?

The [intersection rule](masks.md) allows replacing raw deletions by arbitrary fixed masks. Even with just one missing query, the following alternatives can occur **on the same instance**.

* If success on each required positive can be certified using at most $k$ distinct positions of the prime probes, any positive composition of the masked child calls defined below requires at least $`\binom{2h}{h-1}`$ distinct side and mask pairs.
* With $`k+1`$ positions per certificate, empty masks suffice. The entire unrestricted positive answer costs $`O(wh^2+w^2)`$, as does the source including the guard. Its width is $`w=2k`$.

Here $`h\ge 2`$ is a pool threshold, independent of $`k\ge 2`$. Take $`h=k`$ for an exponential count in width with polynomial full input size. There is only one NOT throughout. The restriction concerns how the repair sees a child. It permits shared gates and even unbounded positive processing of the replies. The result limits this use of the paid guard and leaves the general elimination question open.

## Source

Use [the common-signal model](masks.md) and the convention of [price (17)–(19)](../cr-common-wire/price.md) at `d0df0b59d09178c47b79b656cfde1475f31d56b6`. At each of $w$ positions on each side have two private pools indexed by $`b=0,1`$, each with $2h$ independent bits. The logical bit for value $b$ is true if pool $b$ has at least $h$ ones and the other has at least $`h-1`$. Write these bits as $`X_{ib}`$ on the left and $`Y_{ib}`$ on the right. All thresholds on raw bits use prefix recurrence with one proof per selected set, omitting impossible terms. The two tests on a pool can share their prefix table.

On each side require one logical value per position, with exactly $k$ ones among the values chosen. Use the resulting gates $`L,R`$. Their prefix recurrence at $`(i,j)`$ ORs, over feasible $b$, the product of the previous $`(i-1,j-b)`$ gate and the current literal for $b$, starting with $`(0,0)`$ true. Prune unreachable states. Each proof on a side chooses a logical $k$-set and, independently at each position, $h$ raw labels from its selected pool and $`h-1`$ from the other. Its support activates precisely that choice.

With independent raw tags $`s,p_i,q_i`$ form $`V=LR`$ once, and put

```math
\begin{aligned}
D_0&=Vs,& D_1&=\bigvee_i Lp_i,&D_2&=\bigvee_i Rq_i,\\[0pt]
G&=s\bigwedge_i\big((X_{i0}Y_{i0})\lor(X_{i1}Y_{i1})\big)
  \lor\bigvee_i p_i X_{i0}\lor\bigvee_i q_i Y_{i0},\\[0pt]
H(z)&=\bigvee_{j=0}^2 D_j(z\lor E_j),& f&=H(\neg G).
\end{aligned} \qquad (5)
```

The $`E_j`$ test whether the total number of true **logical** bits and tags exceeds $`2w+1,w+1,w+1`$, respectively. In the logical cube the three types of proof supports form one antichain. Every strict extension satisfies $`A=H(0)`$, and nothing below the supports satisfies $`D=H(1)`$. Thus (5) is increasing there and remains increasing under the positive substitution of the pool tests. A main support passes the default language exactly for unequal sets. Probe supports test membership at their given position. Retain the displayed products in $D$ and fold the constants. There are $`O(wh^2)`$ binary gates for all pool tests, $`O(w^2)`$ for both side recurrences and all $`E_j`$, and $`O(w)`$ more, including $G$ on the logical bits. This counts the three consumers of the one shared signal.

**The table profile.** On $L$ and $R$ the $w$ membership probes are the prime columns. Main contexts exclude one $k$-set, hence are unions of the membership probes outside it. All $`\binom wk`$ logical rows are prime since their restrictions to these probes are incomparable. At an internal prefix selecting $j$ positions, a context gives a constant, a membership test, or exclusion of one $j$-set. Every prefix membership test occurs by extending to the probe branch. Thus the width in columns is at most $w$, allowing one constant for a singleton choice. Each take-product has a child with only one logical choice. A product with such a child passes the grid test, since that child's rows agree and the other child's slice is an actual column. Below a logical literal every completed answer is independent of the raw choice within the required pool sizes. This stays true when a threshold prefix has several consumers, since a single proof never tests a pool twice. There is at most one nonempty row or column there. The remaining tag products pass and ORs need no grid test.

At $V$ the only column is the inequality test. Every product of two membership probes includes a diagonal pair because two positions fit in a $k$-set. Thus there is exactly one miss, forced at width $w$ since both children have more than $w$ prime rows. This is a property of the default proof tables.

## Access and charge

Consider computing the missing bit, even just at main supports and the rejecting words below, where $`s=1`$, the probe tags are off and $`A=0`$. A call specifies one side, a fixed raw deletion mask $M$ and any set $`I\subseteq [w]`$ of positions. It returns one if **one** side proof survives deleting $M$ from the input and its chosen set contains $I$. Empty demands and empty masks are allowed. Charge one per distinct pair of side and mask, allowing all choices of $I$ for free. Allow any positive circuit of these replies and constants. In a proof of this circuit collect the union of the demands $I$ on all its call leaves, across both sides and repetitions. Assume that at every required positive there is one accepting proof with union of size at most $k$.

For example, one can apply [the dual guard test (3)](masks.md) to the two child families restricted by demands with union of size at most $k$, AND several such tests for that same restriction, then OR over restrictions. This satisfies the access rule. The counting argument also allows other combinations and does not assume the existence of a circuit on hit patterns. It does not give the postprocessor direct raw bits. The earlier [branch-call obstruction](../../../../../../../nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/masks.md) at `9401024dc145c8eca7328190b2ed31e306896355` concerns a different interface, using the whole cofactors and guard.

## A mask unique to each positive

Fix two distinct logical $k$-sets $`S,T`$. For every $`(h-1)`$-subset $W$ of $`[2h]`$ take a main support $`x_W`$ for $`(S,T)`$. In each selected pool use the first $h$ labels and in every other pool the same list $W$ of local indices. Each side has just one enabled support here. These are the required positives.

Take a successful proof with at most $k$ positions, and extend its combined demands to a single $k$-set $`D'`$ for **both** sides. Make a rejecting input $y$ by setting all $2h$ labels of each pool selected by $`D'`$ to one. In each other pool retain just $`h-1`$ ones from $`x_W`$. Keep the same tags. Each side permits only $`D'`$ and the logical weight has not increased. Thus $`G=1`$, $`A=0`$ and the answer is zero. At least one used call must fail there, since otherwise the same proof would succeed. Its mask misses the unique side support at $`x_W`$.

For **every** $`W'\ne W`$, the side of this call has a proof at $y$ honoring its demands and contained in the union of its two supports at $`x_W,x_{W'}`$. Indeed in a newly selected pool the two lists $`W,W'`$ supply at least $h$ labels. In an unchanged selected pool there were already $h$. The retained labels in every other pool come from $`x_W`$. This argument uses one fixed $y$ for all $`W'`$.

Consequently the failing mask must hit the support at **every** $`x_{W'}`$ on this side. Otherwise the proof just constructed would avoid it. The pair of side and mask can be charged only to $W$, which gives the injection and the stated count. [Lean](Masks.lean) proves this injection from the support containment, availability, positive composition and separation hypotheses.

## The extra position suffices

For each $i$ OR the two replies with empty mask and demand $`\{i\}`$. On any input, the missing bit is exactly

```math
LR\land[\text{at least }k+1\text{ of these replies are true}]. \qquad (6)
```

When both sides are nonempty the union of all enabled choices has size at most $k$ exactly when every choice on either side is the same $k$-set. If two choices on one side differ, at least one differs from any fixed choice on the other side. This proves (6), including words with several proofs. A threshold proof uses just $`k+1`$ positions. The original wire tests $`L,R`$ use empty demands.

For the full answer one can even replace the replies on the left by $`LX_{i1}`$ and on the right by $`RY_{i1}`$ wherever the corresponding branch is relevant and $`A=0`$. There each required side has exactly one logical choice by the weight test. Use (6) with these wires, gated by $s$, add the two probe terms using the same wires gated by $`p_i,q_i`$ respectively, and OR with $A$. When $`A=1`$ the extra replies do no harm. This costs $`O(wh^2+w^2)`$ under redesign. Alternatively one can compute the exact replies on all words with the passing child tables. Thus the bound on distinct masks depends sharply on the allowed number of probes in a proof.

[Finite checks](pools.py) recompute the logical profiles at widths four, six and eight, check the position counts and diagonal extensions, and enumerate all masks in one pool for $`2\le h\le6`$. Raw duplication of the logical rows and the general size calculation are analytic.
