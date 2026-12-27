# Two controls on the probability margin

## An arbitrarily small strict improvement costs little per draw

Take a nonconstant original answer $f$ and $`n\ge3`$. Independently of the [balanced vector](transfer.md#from-independent-choices-to-balanced-choices), draw a uniform minimal true word $a$ and a uniform maximal false word $b$ of $f$. Let their family sizes be $r$ and $s$. Form

```math
M(x)=\bigwedge_{i\in a} x_i,\qquad
C(x)=\bigvee_{i\notin b} x_i,\qquad
T'_i=M\lor(C\land T_i).
\qquad (23)
```

Monotonicity gives $`M\le f\le C`$ everywhere. At a low pivot $`f=1`$, so $`C=1`$. The new image can only decrease, preserving every old success since $`G=0`$. With probability at least $`1/r`$ the drawn minterm is satisfied and all signals are one, ensuring success. At a high pivot $`f=0`$, so $`M=0`$. The image can only increase, preserving every old success since $`G=1`$. With probability at least $`1/s`$ the drawn clause vanishes and all signals are zero. Therefore the worst success is at least

```math
b_n+\frac{1-b_n}{\max(r,s)}\ \gt\ b_n
```

with at most $`nh+4n-2`$ binary gates on **every** draw. Both extra producers are shared. For a constant answer use its perfect broadcast. At $`n=2`$ the balanced guarantee is already one. With no pairs there are no constraints.

The law can have exponential support. No effective procedure for finding the two words is charged in this nonuniform model. This adapts the [random minterm argument for four positions](https://github.com/amcnamara/research-complexity/blob/68d862fbb9f14c33482534bfa714cb8c1caa25df/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-random-pairs/construction.md#a-strict-improvement-for-free-choice-of-a-tiny-gap) to both signs without assuming a uniform lower bound on the margin. The improvement here can be exponentially small. Thus the quantitative hypothesis of [the transfer](markers.md) matters.

## What the two middle layers alone can force

Take the full threshold lift (3) on $`m=2d-1`$ tag positions with $`d\ge2`$, and suppose there is at least one data pivot of each guard value. If the tag signals ignore the data, the best worst-case success on tag pairs is exactly $`b_d`$. If $`n\le d`$ this optimum holds even for **all pairs** under the same restriction on the tag signals. Without that restriction (4) is a prediction guarantee, and a perfect redesign could exist.

For the upper bound, above $`b_d`$ the sample in [the middle-layer transfer](transfer.md#a-transfer-against-arbitrary-laws) would have to predict both answers with probability strictly above half. A data-independent bit has the same distribution at both pivots, which is impossible.

For attainability, label tag positions $`0,\ldots,2d-2`$. Color each inclusion $`X\subset Y=X\cup\{i\}`$ from weight $`d-1`$ to $d$ by

```math
c(X,i)=\sum_{j\in X} j+|\{j\lt i:j\notin X\}|
=\sum_{j\in Y} j-|\{j\lt i:j\in Y\}|\pmod d .
\qquad (24)
```

As $i$ varies at either endpoint, the incident edges use all $d$ colors exactly once. This is the modular factorization of [Duffus, Kierstead and Snevily, §2, Theorem 1](https://www.math.emory.edu/~dwight/papers/5-DKS-Factors.pdf#page=2). With their one-based indices and descending order of omitted elements, their matching number is congruent to $`1-c(X,i)`$. See also [the later generalization, §2](https://www.cse.iitb.ac.in/~aad/postscript/levels.pdf#page=3).

Choose a uniform set of $`\lfloor d/2\rfloor`$ colors and complement it with probability half. Denote the resulting set by $Z$. For signal $i$ let $S$ be the set of present tags other than $i$. Return zero for $`|S|\lt d-1`$, one for $`|S|\ge d`$ and $`[c(S,i)\in Z]`$ for $`|S|=d-1`$. These are positive functions. They have a joint implementation of maximum size $`O(m^2d^2)`$. For each $i$ compute the threshold at $d$ on the other tags and OR it with an existence test. That test asks if some $`d-1`$ present others have total weight mod $d$ in $`Z-i`$, giving position $j$ weight $`w=j-[j\lt i]`$. By (24), this agrees at weight $`d-1`$, and there is no such subset below it. For each prefix of the other positions, keep existence bits indexed by subset size $l$ up to $`d-1`$ and residue $r$ modulo $d$, starting with just $`(0,0)`$ true. At position $j$ OR the old bit at $`(l,r)`$ with the AND of tag $j$ and the old bit at $`(l-1,r-w)`$, treating negative counts as impossible. This uses at most two gates per update.

At $X$ no present tag can be deleted. Among the absent tags each pair has probability $`1-b_d`$ of both signals being zero by (1) and the distinct colors. At $Y$ no absent tag can be inserted and each present pair has probability $`1-b_d`$ of both signals being one. Single changes stay between the two layers, so all other cases preserve the guard. Double insertion at low data and double deletion at high data do fail.

For the data signals, independently use the balanced rule (2) on the original source, costing at most $`nh`$ more gates. Its success on data pairs is at least $`b_n\ge b_d`$ when $`2\le n\le d`$ by (1). A mixed pair allows at most one change in each group. The tag move keeps $`K=0,L=1`$, and the data move preserves $G$ by individual safety. Hence the mixed pair always succeeds. There are no data pairs when $`n\lt2`$. This calculation concerns the full thresholds in (3). It makes no claim about additional pivots that clipping could create in [the linear-size lift](linear.md).
