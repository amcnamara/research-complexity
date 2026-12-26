# Full dependence can defeat the intermediate tests

These are controls on the actual [fixed polynomial image seed](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/result.md#the-claim-and-its-witnesses) at every sufficiently large length. Each uses one high word with exactly $s$ supplied ones at zero. Both are realizable by positive binary circuits of size polynomial in $m$. They separate failure of a proposed proof step from exact recovery of $h$.

Take a product mask of sufficiently small fixed density $`p\in(0,1/4)`$. It loses with probability $`1-o(1)`$ by the bound $`m^c p^s=o(1)`$, using $`c\log m=O(k)`$, and has at least $`pm/2`$ ones with probability $`1-o(1)`$. Extend such a mask to an inclusion-maximal loser $N$. Pick $`a\notin N`$. We use

```math
h(N)=0,\qquad h(N\cup\{a\})=1,\qquad |N|\ge pm/2. \qquad (19)
```

All choices here are nonuniform constants. They do not require a circuit for finding a maximal loser.

## Sorted counts

Order the supplied positions with $N$ first and $a$ next. Fix the first $s$ to one. Fill the subsequent $`m-s`$ slots by $`[|x|\ge j]`$ for $`j=1,\ldots,m-s`$ in order. Every source addition below weight $`m-s`$ changes the supplied vector. Each bit has charge $`(m-s)/m\lt1`$ in the [chain count](patterns.md#counting-pivotal-steps-under-pins). But **no** fixed number of pins away from that bit can make the vector ignore it on the resulting subcube. Complete the remaining unpinned bits to zero and toggle it.

The actual leaf computes $`[|x|\ge |N|-s+1]`$ by (19). This function depends on every position, accepts $N$ and rejects the identity polynomial's image of size $k$. It is incomparable with $h$. Here the ordered replacement test applies directly with one block and one order, since every replacement by one bit preserves every threshold.

## A positive vector outside the direct classification

Let $l$ be a prime between $`\sqrt{pm}/8`$ and $`\sqrt{pm}/4`$, available for large $m$ by Bertrand's postulate. Identify $`l^2`$ source positions with the affine plane over $`\mathbb F_l`$. For the $`l^2`$ lines with equations $`v=bu+c'`$ use the signals

```math
A_L(x)=
\left[\,|x\cap L|\ge(l+1)/2\,\right]
\land [\,|x|\ge(l+1)/2+1\,].
```

Every $`A_L`$ depends on all $m$ source bits. For an off-line bit use exactly $`(l+1)/2`$ ones on $L$ and toggle that bit. For an on-line bit use one fewer other one on $L$ and one off the line, then toggle the chosen bit. These functions are neither conjunctions nor disjunctions of raw bits. Full dependence would require such a group to use every position, while a singleton fails and some proper subset passes.

Choose $s$ positions of $N$ as fixed ones. Use distinct remaining positions of $N$ for all the $`A_L`$ and for unary counts $`[|x|\ge j]`$ up to $`j=\lfloor pm/8\rfloor`$. There is room by (19). Fill any remaining positions of $N$ by the conjunction $E$ of **all source positions outside the plane**. At $a$ put

```math
F(x)=E(x)\land\bigwedge_L A_L(x),
```

and use zero outside $`N\cup\{a\}`$. Unary counts can be computed by the positive update for reaching level $j$ after adding a bit, taking the OR of the previous level-$j$ answer with the AND of the bit and the previous level-$`(j-1)`$ answer. The global list costs $`O(m^2)`$ gates and the line lists cost $`O(l^4)=O(m^2)`$ gates together. Count each shared gate once, including in $F$. No NOT is used. The leaf score is one everywhere.

The actual leaf computes exactly $F$. Without the bit at $a$ the supplied set is contained in $N$. When it is present, the off-plane positions already ensure every displayed global threshold and $E$ are true, so the supplied set is $`N\cup\{a\}`$. Every off-plane position is essential for $F$ by setting all others to one. For a plane point, choose a line through it, put $`(l-1)/2`$ other ones on that line, and set every off-line position to one. Every other line meets the chosen line in at most one point, so toggling the point changes $F$. Yet $F$ rejects every source of weight $k$, including the identity image.

### What the vector defeats

The unary counts rule out any hidden position at every background below $`\lfloor pm/8\rfloor`$. For example, at constant product density below $`p/16`$ this holds with probability tending to one, even on the top of the interval after adding a fixed number of polynomial images.

Further, the **actual supplied slots** cannot all be classified directly as [short local outputs, ordered signals and the permitted extra controls](swap.md). No $`A_L`$ is a bounded-support output or a pure group. Even if $`o(l)`$ arbitrary line signals are set aside as extra controls, at least $`l-o(l)`$ retained lines pass through each plane point $x$. Given any fixed $d$ distinct replacement positions other than $x$, at most $d$ of those lines contain any of them. Pick a retained line through $x$ avoiding them. On a word with exactly $`(l+1)/2`$ ones on that line including $x$, the replacements absent and one other off-line bit present, the line signal passes. Removing $x$ and adding all the replacements makes it fail.

For any partition and orders allowed in [the comparison](swap.md), at most $`d^2`$ positions per block lie among the last $d$ entries of any of that block's orders. Since there are $`o(k/(\log m)^2)`$ blocks and $`l^2=\Theta(m)`$, some plane point avoids all these exceptions. One can then choose distinct later partners, one in each order, by greedy selection. The preceding line violates the required order property. This works even if the plane positions alone were given all the blocks.

The **answer** in this example can instead be supplied by one unrestricted positive control, since it equals $F$. Thus direct slot classification can fail even when the semantic hypothesis of the comparison is available. The example does not force the failure of every factoring of a vector, and it supplies no exact seed construction. For arbitrary joint preprocessing we lack a reason that the resulting high **answers** must admit the needed comparisons.
