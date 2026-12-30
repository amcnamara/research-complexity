# A signed formula has at most quartically many knots on a line

**Author result for the signed obligation.** Consider a finite real scalar circuit with free signed affine gates, including constants, and paid binary maxima. Count every physical maximum once. All wires and coefficients are fixed before the score is chosen. There is no randomization. A formula can read the raw inputs repeatedly, with arbitrary signs, but cannot reuse a computed nonlinear subtree. This permits more than a formula on disjoint variables.

**Theorem.** With $s$ maximum occurrences, such a formula has at most $`s^4`$ knots on any affine line. A knot is a point with no open neighborhood of affinity. There is no depth bound. This conclusion applies after arbitrary identification of raw inputs. It also applies to any new formula for the same function. The estimate changes if one identifies earlier nonlinear computations and pays for them once.

## What is being counted

Expand affine computations into affine forms on raw prices and earlier maximum outputs, treating the latter as formal symbols. Collect coefficients and remove zeros. For each maximum there are two such forms, one per slot. There is one final form for the scalar. An occurrence in each of two slots counts twice, including when the coefficients have opposite signs. In a formula each maximum output occurs in at most one later form. Replacing each affine form by a binary affine tree, freely repeating raw inputs and constants, now gives an ordinary tree after removing unused nodes. This also explains how to apply the theorem to a circuit after unfolding. It may be expensive to perform that expansion.

For continuous piecewise affine functions of one parameter let $K$ count the knots. Affine combination takes at most the union of the knots. Taking the maximum inserts at most one knot inside each interval of the common partition. Equal slots throughout an interval insert none. Thus

```math
K(\max(f,g))\le 2K(f)+2K(g)+1 .
```

Iterating this bound down an unbalanced tree would be too costly.

## Why a single path only clips

Work first on a compact segment, counting interior knots. Replace one subtree by a variable $z$. Follow its unique path to the output. Every step either takes $`v\mapsto av+b(t)`$ for a constant $a$, or $`v\mapsto\max(v,g(t))`$. The other input at each step is a separate subtree. The parameter $t$ runs along the line. Choose constants bracketing the removed subtree on the segment. For $z$ between them the path always has the form

```math
\mathrm{clip}(L(t),c z+B(t),U(t))
  =\max(L(t),\min(c z+B(t),U(t))),\qquad L(t)\le U(t).
```

Initially use those constants as endpoints, $c=1$ and $B=0$. An affine step acts on each endpoint and on the middle expression. Swap the endpoints for negative slope. A zero slope makes both endpoints equal. A maximum step raises both endpoints to at least $g$ and leaves the middle expression alone. The identities hold at equality too.

If the upper part contains $r$ maxima, **each** of $L,B,U$ separately has a formula with at most $r$ maxima. For an endpoint follow the path from the appropriate constant, swapping roles according to the fixed signs. For $B$ start at zero and omit the maximum steps and their side branches. In any one of the three expressions each remaining side branch occurs once. We will pay for all three estimates.

## A balanced cut

Give each maximum node weight one, all other nodes zero. Choose a node whose deletion leaves components of weight at most $s/2$. Starting at the root, descend into a child of weight greater than $s/2$ as long as one exists. Upon stopping, the part above also meets the bound. Let $x,y$ be the two child weights (use zero for an absent child) and $r$ the weight above. Their sum is at most $s$.

Induct on $s$. For $s=0,1,2$ each new maximum at most doubles the number of common pieces, so $`K\le 2^s-1\le s^4`$. For $`s\ge3`$ the cut node computes a function $A$ with at most $`2x^4+2y^4+1`$ knots by the first estimate, also valid for an affine gate. Partition at all knots of $A,L,B,U$. In each open interval the middle line $`c A+B`$ can cross each of the two ordered bounding lines at most once, ignoring coincidences. Writing $J$ for the number of partition points gives

```math
\begin{aligned} K &\le J+2(J+1) \\[0pt]
  &\le 6x^4+6y^4+9r^4+5 \\[0pt]
  &\le (s/2)^3(6x+6y+9r)+5 \\[0pt]
  &\le (15/16)s^4+5 \le s^4 . \end{aligned}
```

Here $`6x+6y+9r\le 6s+3r\le 15s/2`$. This bound is independent of the segment. A larger finite collection of knots on the full line would fit in the interior of some segment.

## What survives limited sharing

In the collected forms mark the $q$ maximum outputs used at least twice. Cut at them, treating each marked output as a new input in later expressions. There are $q+1$ formula outputs, one for each cut computation and one for the scalar. Every live maximum belongs to just one formula since all other outputs have at most one consumer slot. Let $s_i$ count maxima in those formulas, in dependency order, with $`\sum_i s_i=G`$ after pruning. Include a final affine formula of weight zero if needed.

On each interval already established, earlier cut outputs are affine. The theorem bounds new knots there, so the number $N$ of scalar pieces satisfies

```math
N\le \prod_{i=1}^{q+1}(1+s_i^4)\space
\le \left(1+\frac{G}{q+1}\right)^{4(q+1)} .
```

The last step uses $`1+s_i^4\le(1+s_i)^4`$ and AM–GM. Thus $`N\ge 2^p`$ with polynomial $G$ needs $`q+1=\Omega(p/\log(2p))`$. With $`G=O(p)`$ it needs $`q+1=\Omega(p)`$, since $`u\log(1+O(1)/u)`$ tends to zero as $u$ goes to zero. This prices distinct reused maximum outputs even when affine fan-out is free. The result says nothing comparable about merely reusing raw prices.

## Scope and comparison

* [Grigoriev and Podolskii, arXiv v3, Lemmas 22–23 and Remark 24](https://arxiv.org/pdf/1706.00080v3#page=27) bound the roots of univariate tropical **polynomial** formulas by formula size, allowing the stated powering extension. Convex subexpressions underlie that proof. [Theorems 33 and 35](https://arxiv.org/pdf/1706.00080v3#page=31) already give exponentially many knots with small circuits. [Journal edition](https://doi.org/10.1007/s10208-019-09431-1). The signed induction fails even for $`\max(0,1-\max(t,-t))`$, with three knots from two maxima. The clipping argument allows arbitrary real signed affine steps and counts only maxima.
* The prior [polygon and depth argument](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/deep-summand/depth.md) at `bb5e533ce46c6439ec5c783fd82d2e5d04d83891` bounds pieces using maximum *depth*. The product here counts cuts at repeated outputs. A long unshared chain can have just one formula. No external theorem is needed for the proof here. Attribution beyond these comparisons is open.
* [Clipping.lean](Clipping.lean) checks the initialization, maximum, signed affine updates and numerical induction inequality. Lean 4.19.0 reports `propext`, `Classical.choice` and `Quot.sound` for each. The tree cut, interpretation as formulas, partition and sharing arguments are hand proofs. No independent review is claimed.

From the repository root, with the pinned Mathlib installation, run

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/identified-inputs
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Clipping.lean")
```
