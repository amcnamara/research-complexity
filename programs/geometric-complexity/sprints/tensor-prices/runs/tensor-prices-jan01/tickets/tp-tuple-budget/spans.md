# Turning invisible quadratic changes into exact tests

TUPLE · [pin](../../../../../../OBLIGATIONS.md) · [independent tuples](../../../../TRANSFER.md#6-coordinated-recovery) · 1 January 2027. Author proof of the conversion. [Exact checks](spans.py) and the separate [linear selection argument](selection.md) specify its use.

## 1. What a change must do

Use any surviving subset table on $N$ labels. This means the following data in the [direct model](../../../../../objective-mixtures/MODEL.md).

* Actual mixture rows $`\lambda_J`$ for all subsets of the labels. Actual words for all subsets $Y$, identified with their Boolean vectors. Word loss on those entries is $`\alpha g(|J\cap Y|)`$ for one $`\alpha\gt0`$, where $`g(j)=1-j+\binom j2`$.
* A list of actual vertices of the addition which still attains its support on the whole convex hull of the rows. Differences of their readings on $`\lambda_J`$ are quadratic or lower in the indicator of $J$.

The [initial cube](rounds.md#1-price-cubes) satisfies this with $`N=\lfloor n/12\rfloor`$ and every vertex. There is no assumption on the extension or the joint nonnegative rank.

Let $`\mathcal P_N`$ be the space of square-free real polynomials of degree at most two, as functions on the Boolean cube. Use the row polynomials

```math
 R_J(x)=1-\sum_{i\in J} x_i+\sum_{\{i,j\}\subseteq J}x_i x_j .
```

These span $`\mathcal P_N`$ by the empty set, singles and pairs. There is a unique linear map $D$ on this space taking $`R_J`$ to the vector of differences of the listed readings at $`\lambda_J`$, relative to a fixed member of the list. Indeed each output coordinate has the required form in the membership bits. The subspace $`Z=\ker D`$ represents changes invisible to all those differences, including possible changes of total mass.

Fix $t$ logical bits $`y_i`$. Substitute for every physical word bit $x_i$ a constant, a literal, or the product of literals of two distinct logical bits. Include all four indicator patterns on each pair, both literals of each bit, two pins valued one, and a zero. Allow repetitions, with at least four copies of the literal and pair functions available in the construction below. Denote this substitution by $`f(y)`$. A *tight* subset is one with $`R_J(f(y))=0`$ for all $y$.

Here is the sufficient condition. For each $`A\subseteq[t]`$, suppose a polynomial $`P_A\in Z`$ satisfies, as functions of $y$,

```math
 P_A(f(y))=\sum_J w_{AJ} R_J(f(y)),\qquad w_{AJ}\ge0,                    \qquad (1)
```

with common value positive when $`\sum_{i\in A}y_i=0`$ and zero when that sum is one. This equality only on the chosen words is sufficient. The next section proves

```math
 \ker(P\mapsto P\circ f)
   =\mathop{\mathrm{span}}\nolimits\{R_J:J\text{ tight}\}.              \qquad (2)
```

Consequently the difference in (1) lifts to a signed sum of tight rows, and we have $`P_A=\sum_J d_{AJ}R_J`$ with $`d_{AJ}\ge0`$ off the tight list. Fix one probability vector $u$ positive on every tight subset and zero elsewhere. Add $`\epsilon d_A`$ to $u$ at one sufficiently small positive scale for all $A$. This gives nonnegative mass of positive total. Normalize separately per row, and take the indicated probability mixture of the $`\lambda_J`$.

Choose a listed vertex maximizing at the base $u$. Before normalization all listed differences at every new row are the same as at $u$, because $`D(P_A)=0`$. Division by positive mass preserves these winners. The list attains the true support, so this **one vertex** wins for all $A$, even allowing other tied maximizers. Pair it with the word $`f(\mathbf1_B)`$. The actual table entry is (1) times $`\alpha\epsilon`$ divided by the row mass. This is a legal independent test. The row does not use $B$, and the chosen vertex does not depend on $A$. No negative coefficient remains in a law. No loser is removed from the model.

## 2. All identities follow from tight masks

Only the reverse inclusion in (2) needs proof. Let a linear functional $L$ on $`\mathcal P_N`$ vanish on tight rows. Write $`c=L(1)`$, $`l_i=L(x_i)`$ and $`b_{ij}=L(x_ix_j)`$, with $`b_{ii}=l_i`$. The following reductions work even if $c=0$ and entries have arbitrary signs.

1. A one-pin singleton and its pairs give $`l_p=c`$ and $`b_{pi}=l_i`$. For aliases of zero, the two pins with a zero give $`l_i=0`$, then a pin with that zero and another bit gives $`b_{ij}=0`$. Disjoint functions have $`b_{ij}=0`$ by a pin and the two functions, treating constants directly.
2. For a set of bits whose functions partition one, the sum of the singles is $c$. Its union with any extra bit is tight too. Thus the sum of their products with bit $v$ is $`l_v`$. When $v$ belongs to the partition this follows by disjointness and the diagonal convention. A literal equals the sum of its two refinements on another bit, both in singles and in every product, by subtracting two partition identities with the opposite literal in common. This also identifies all repeated literals and pair patterns. For a repeated pair pattern use the partition of four patterns, exchanging just that copy.
3. Products on at most three logical bits depend only on the event of their simultaneous occurrence. For a single literal within a pair, refine the literal on the other bit, using disjointness. For three distinct bits $i,j,k$ and specified values, write $`[ij]`$ for the corresponding pair indicator. The product $`[ij][k]`$ has the same evaluation as $`[ij][ik]`$, by refining $`[k]`$ on $i$. Symmetry gives the other groupings. The same reasoning covers every overlap of two pairs.

Here and below evaluations of products refer to $L$ before substitution. In step 3, summing over the two values on any one bit gives the lower-order evaluation. For four distinct bits, products grouped as two disjoint pairs consequently give three signed tables on their assignments with identical three-bit marginals. Two such tables can differ only by a multiple of parity. Indeed flipping one bit reverses the difference. We must kill those differences with actual tight masks.

On any ordered four bits, denoted $`u,v,w,z`$, take the five distinct functions

```math
 uv,\quad (1-v)w,\quad (1-w)z,\quad (1-z)u,\quad 1-u .                     \qquad (3)
```

If $u=0$, the two middle terms are disjoint and the last contributes one. If $u=1$, the first two terms sum to at most one, and the next two sum to at most one. At least one contributes, by considering $`v=1`$, then $`w=1`$, then $z$. Thus the sum is one or two. The corresponding five-label mask is tight.

The equation $`L(R_J)=0`$ for this mask involves just two products on four distinct bits, the first times the third and the second times the fourth. Use the signed table from grouping $`uv\mid wz`$ to evaluate the Boolean identity $`g(\text{sum})=0`$ instead. All terms except the second times fourth already agree by their marginals or grouping. Thus the $`vw\mid zu`$ and $`uv\mid wz`$ tables agree on the assignment specified by the second and fourth functions. This kills the entire parity difference. Permuting the four labels gives equality of all groupings.

It follows that every term under $L$ evaluates from a consistent list of moments on at most four logical bits. Specifically assign the square-free monomial on each subset of size at most four the evaluation of the all-one event there, including the empty event with value $c$. Expanding complemented literals by marginalization recovers every evaluation of a single or a product. Therefore $L$ factors through substitution, since square-free monomials are independent on the Boolean cube by inclusion and exclusion. Dualizing in finite dimension proves (2).

## 3. A varying positive multiplier still gives exact zeros

The [selection argument](selection.md) can supply every polynomial of degree at most two after substitution, in which case (1) follows immediately by taking one mask of positive logical literals for $A$. More generally it suffices to supply

```math
 H(y)\left(1-j+2\binom j2\right),\qquad
 j=\sum_{i\in A} y_i,\qquad
 H(y)=h_0+\sum_f h_f f(y),\quad
 h_0\gt0,\quad h_f\ge0,\quad \sum_f h_f\le h_0 ,                       \qquad (4)
```

where $f$ ranges over single and pair indicator patterns. The multiplier may have quadratic terms, making the product quartic. The second factor equals $`(j-1)^2`$.

Index the constant by $f=1$ with weight $`h_0`$, and write $W$ for the sum of weights including this term. For each $f$ take the mask of the positive literals from $A$ together with a disjoint partition of $1-f$ into indicators, using separate copies as needed. Its loss is

```math
 g(j+1-f)=f(1-j)+\binom j2 .
```

The weighted sum is $`H(1-j)+W\binom j2`$. We still need $`(2H-W)\binom j2`$. Its coefficient on the constant is $`2h_0-W\ge0`$, and its other weights are $`2h_f\ge0`$. For $`i\ne j'`$ in $A$, write $`f=ab`$ with $a,b$ literals or constants. The products $`y_i a`$ and $`y_{j'}b`$ are available indicators, literals or constants, including the zero function when needed. Use a pin and these two values. The loss is their product $`y_i y_{j'} f`$. If either is identically zero the term can simply be omitted. Use distinct copies even if two functions coincide. Summing supplies exactly the remaining contribution. This proves (1) with the required positivity and zeros.

## Scope and checks

[DESCENT](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-descent/descent.md) at `4aef676d788d393b28c8f868f1b17cd30f6bee69` already uses product labels, pins and tight masks. Its [rank review](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-check-rank/review.md) covers the numerical alternative. The signed correction there is completed with extra nonnegative terms off the intended table and can change singleton zeros. Here (2) and (4) keep the original zero test exactly, with one fixed winning vertex. The rank deficit obtained below is weaker quantitatively and applies even if only absence of exact support tests is known.

Run `python3 -B programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-tuple-budget/spans.py`. For three, four and five bits the [fixture](spans.py) includes duplicate labels, computes the rational rank of a selected list of tight masks and checks quotient dimensions $`8,18,41`$ before the cycle equations and $`8,16,31`$ afterwards. Every selected mask is checked on all words. The decrease is two per four-element subset. The positive payment test compares all 1,024 entries at five bits for one nonconstant multiplier. These are finite checks. Equation (2) and its application in general are written proofs.
