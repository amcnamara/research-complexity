# Full overlap does not control the residual of a given lift

Use [the price and table (1)–(2)](../dense-mixtures/variation.md) and the [reading in (19)](../common-certificates/weak.md) at `f0542890059f7167a35f5e8ed9f0a2192ce4b6e3`. We first prove a statement for **one given lift**, including every choice of multipliers and preimages in that lift. Then we price a redesign of exactly the same projected polytopes.

## All wings and all columns

Use one balanced split with $t$ selectors and a complete bipartite payload, $n$ labels altogether, $D=n(n+1)/2$. All weights are independent in a fixed bounded positive interval and the penalty $P$ exceeds the largest total. At a unit price $w$ the score on a word with selector bits $y$, their sum $u$, and payload bits $x$ is
```math
 P(1-(u-1)^2)+\sum_{a,j}X_{aj}x_a x_j-\sum_{i,v}y_i b_{iv}x_v .
```
Here $b_i$ are totals at the ends of the same weighted edges split in arbitrary fractions separately at **every** selector. The inputs are weights and totals. Write $C$ for the singles and pairs hull of the words and $c$ for a word point. Its support is $P$ since passing to a cut at one selector loses just the payments into the cut from crossing edges. Write $\lambda$ for a selector single price divided by $P$, equal to one on this slice.

Partition the selectors into a common core and two wings, each of size proportional to $n$. At every matrix keep the **entire product** of all three sets of feasible totals. In particular fix any core totals and change one wing or both, or test a price present in both restrictions with the same totals. All statements use one table
```math
         f(w)^\top g(c+z)=P-w\cdot c+h_Q(w)-w\cdot z ,\qquad z\in Q. \qquad (1)
```
The addition $Q$ can be any nonempty polytope. All columns, including losing ones, have one fixed preimage per visible sum. The row uses one optimal multiplier vector. Free equations and unbounded fibers are allowed. Width counts actual inequalities once. The lift may project to an outer set $T$ containing $C+Q$ with exact tested supports. Any common nonnegative table as in (1) gives such a lift at its width by the affine equations in [the parent model](../common-certificates/features.md).

Use the [parent experiment (8)](../common-certificates/entropy.md) on the core. In particular $p,q$ are ordinary payload sizes after reserving the guards, $h=pq$, and the tested cut $c(i,S,j)$ includes precisely $S$ of the ordinary left labels and omits one ordinary right label $j$. At a nonstar choice $A_i$ it has zero loss for $S=A_i$ at every $j$. On a star the parent tests the positive shift of the column. The same experiment can be run on all selectors or on a core and either wing. No guard decisions are needed in the construction below.

For each finite label $\Gamma$ one may choose a different translation $z$ and vector of nonnegative offsets $o$ for each $i,j$. The offsets must be at most the actual column entries simultaneously on at least three quarters of all $S$. Suppress $i,j,\Gamma$ and set $G=h_Q(w)-w\cdot z$. The residual $R$ at a star is $(G-f\cdot o)_+$ and at a nonstar it is $f\cdot(g(c(i,A_i,j)+z)-o)_+$, with coordinatewise clipping. Their average over pairs and the experiment is $d$. The label can depend on everything. These conventions apply with the actual addition of each construction.

## Splitting a payment

**Claim.** Start from any width $r$ in (1). Let $J$ be a polytope with a bounded lift of $k$ inequalities, having zero in one ordinary left payload **single** coordinate. For any $M\gt0$ we can add $MJ$ to both sides of the tested support difference, with the following preliminary harmless projection. At total positive cost $r+O(D)+2k$ we obtain a lift for which every permitted reading satisfies
```math
           R\ \ge\ M\big(h_J(w)-w\cdot v\big)-B.                    \qquad (2)
```
Here $v\in J$ is fixed by the chosen translation alone, and $B$ is finite and independent of $M$, the reading and all optimizer choices. The bound is pointwise, even if the chosen label is disclosed after both wings are known. At cost $r+O(D)+k$ a different lift of **the same projected sets** admits one fixed translation for all prices and offsets giving $R\le B$. In this choice all conditional label and weak order costs vanish. This latter bound need not be small for an arbitrary base addition.

### Projection and scaling

Let $\pi$ erase the chosen single coordinate, which all prices ignore. Replace $Q$ by $Q_0=\pi Q$. Project $T$ the same way and intersect the image with a fixed large box containing $\pi C+Q_0$, giving a bounded visible $T_0$. This costs at most $2D$ inequalities. The lifted fibers of $T_0$ need no bound. Restore the missing single by an independent interval $0\le x\le1$. This produces an exact outer set on the original objectives, containing every original word plus $Q_0$. It does not claim equality to that sum off the tested prices.

Take as new addition $Q_0+MJ$ and as positive projection
```math
              (T_0+MJ)\times[0,1].
```
Here the interval is the missing single. For each actual translation $z$ fix once a decomposition $z=q_0+Mv$, $q_0\in Q_0$, $v\in J$, independently of the word and the price. Take $B$ to dominate both the width of $Q_0$ and the width of $T_0$ in every tested direction. This is possible by boundedness.

For the split lift use two independent copies of the bounded lift of $J$, homogenized to masses $1-x$ and $x$. Add $M$ times the sum of their projected outputs to the $T_0$ coordinate. Each zero-mass copy is the origin in its homogenized variables, with **every slack zero**, by boundedness. The visible projection follows from convexity. This is the elementary join of two copies, related to the paired bits in [the cube control](../paired-columns/rigidity.md) at `b90843c0dd2f05b282d3208d0ab0c778b57ee408`. Both copies are charged, even if the optimizing coefficients coincide.

### Every preimage and every optimal dual choice

At a word column the value of $x$ is the actual bit. In any preimage let $t\in T_0$ be the base output and $v'\in J$ the active copy's output. Thus
```math
             t+Mv'=\pi c+q_0+Mv .                                    \qquad (3)
```
For any optimal dual choice the contributions of the base and active copy are respectively $`h_{T_0}(w)-w\cdot t`$ and $M(h_J(w)-w\cdot v')$. Indeed keep $x$ fixed and replace those two points by maximizers. This is a maximizer of the whole lift, so every nonnegative contribution is zero there. Changing just one point back proves each identity. The interval inequalities contribute zero by the same argument. This proof uses only weak duality at equality. It is valid at every tie, with no continuity or unique optimizer assumption.

Any collection of more than half the $S$ contains both values of the chosen bit. The admitted offsets must therefore vanish on **both** copies. At a nonstar the residual includes at least the active payment. By (3) it differs from $M(h_J(w)-w\cdot v)$ by at most $B$, since both $t$ and $\pi c+q_0$ lie in $T_0$. At a star the total subtracted from $G$ comes only from base or interval rows. It is at most $B$ by testing any one unclipped subset. Also $G\ge M(h_J(w)-w\cdot v)$. This proves (2) on every pair. Taking the same column across adjacent prices or changing the preimage once for all prices cannot avoid it.

For the product redesign use one independent lift of $J$. Choose any $q_0,v$ once. At all columns $c+q_0+Mv$ use the same lifted $v$ and the base word preimages. There are no collisions between distinct words at this one translation. Give it priority when fixing a preimage per sum and choose the others arbitrarily. Use separate optimal duals. Remove every added slack by its exact common offset, giving the asserted bound by the base gap at $q_0$. This also preserves ties. The projection preliminary to the construction can be omitted when the starting addition already has zero chosen single and the base projection uses the independent interval.

This example precludes an upper bound on the stripped residual from overlap alone in every **presented** lift. The product redesign shows exactly why the same reasoning cannot force large residuals for every redesign. The next test must minimize over designs or give an explicit transformation of them.

### Which changes of rows it tolerates

The warning in [the final paragraph of the earlier mean estimate](../dense-mixtures/mean.md) at `663628d156324a360a8616f0441af114a80999f9` already splits identical row functions by complementary bits of the word. Here a bounded projected lift enforces the split at **all** preimages, and [the weight estimate](drift.md) minimizes over labelings including ties.

The obstruction persists if the old slack vectors satisfy $g=U g'$ at every column for a fixed entrywise nonnegative matrix $U$, with $f'=U^\top f$. Indeed $Uo'$ is an allowed old offset with the same star shift. At a nonstar, $U(g'-o')_+\ge(g-Uo')_+$ coordinatewise. Thus every such refinement inherits (2), regardless of how many coordinates are used. This includes exact reconstructions of the old slacks by nonnegative combinations of a new system, with the corresponding pulled-back duals. Merging identical **row functions** need not recover the old slacks by a nonnegative map. In fact in the split lift one can use corresponding identical dual choices in the two copies and add the two lists of slacks. This is another way to recover the product reading. No lower bound over arbitrary redesigns follows from the split alone.
