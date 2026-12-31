# Hidden crosses without a common summand at the terminal addition

**Failure of a local repair.** In the [terminal test](pieces.md#a-single-terminal-sum-can-hide-all-off-diagonal-terms) the two inputs have a common segment summand. That is dispensable. The following test on any supplied valid graph leaves **no common nonpoint real polytope summand** in the two terminal inputs. One of the inputs even has no nonpoint lattice summand whose vertices are all congruent modulo two. Nevertheless at a nonzero price there is a selection with exponentially many disjoint pairs and every off-diagonal term hidden. The original computation remains fully charged.

## Two additions with an even total

Let the supplied output polytope be $P$, at length $`n=k+1`$ with $`k\ge1`$, using $s$ gates in the [sprint model](../../../../SPRINT.md). Label one bit the anchor and the others payload. Use $`e_i`$ for the unit vector of payload single $i$ and $f$ for the unit vector of the product of the anchor and payload bit one. Put $`K=2^{s+1}`$. Test the terminal addition

```math
 A+(P+B),\qquad A=\sum_{i=1}^k A_i,\qquad B=\sum_{i=1}^k B_i,
```

where

```math
 A_i=\mathrm{conv}\{0,e_i,2e_i+2Kf\},\qquad B_i=\mathrm{conv}\{0,3e_i,4e_i+2Kf\}.
```

All terms use nonnegative integer slopes. Repeated doubling of the single price of $f$ takes $`s+2`$ additions to supply its coefficient $`2K`$. The same signal can feed every triangle. Even using separate chains for the two inputs costs $`O(s+k)`$ additional physical gates in total. The two added parts need not share any internal gate with one another or with the supplied graph.

At integer prices $t,z$ on $`e_i,f`$ the middle points of the two triangles win strictly in exactly the same sector, $`t\gt0,\ t+2Kz\lt0`$. There their contributions sum to $`4t`$. Everywhere else both values are even, since a zero or an even endpoint attains each maximum. This includes equality and both price signs. The total padding preserves parity. The two terms individually need not be even.

## One common price, every off-diagonal pair

Pay one on the anchor and zero on every other coordinate. Every payload $`x\in\{0,1\}^k`$ ties on this face. Perturb with $`z=-1`$, payload singles two where $`x_i=1`$ and minus one otherwise, other entries zero, all multiplied by the same sufficiently small positive number. The anchor remains fixed and even the first selected payload bit has a strictly positive net reward. Each selected triangle has a strict middle winner and each unselected triangle has a strict zero winner. Perturb again generically to isolate all original gate slopes. Rational perturbations may be scaled to integers by homogeneity.

Write $`r_x=\sum_i x_i e_i`$, and let $`p_x=p(1,x)`$ and $`q_x`$ be the target and supplied output slopes of this refinement. Then $`q_x\equiv p_x\pmod2`$. The two terminal input vertices are $`r_x`$ and $`q_x+3r_x`$. Modulo two the payload singles and corresponding anchor products give $`(x,0)`$ and $`(0,x)`$, with the latter carrying anchor one. Both lists are injective. For distinct $x,y$ the crossed terms violate the anchor products. Moreover

```math
 q_y+r_x+3r_y=\tfrac14(q_y+4r_x)+\tfrac34(q_y+4r_y).
```

Both points on the right are feasible on this common face. They are distinct, so the cross cannot be extreme. Exchange $x,y$ for the other cross. The terminal context is fixed and empty. All simultaneous original choices came from strict perturbations.

## No common positive summand

Suppose $`A=X+Y`$ and $`P+B=X+Z`$ for real polytopes. Translations can be absorbed into $Y,Z$. A useful test for a coordinate is the following.

* If a price on $A$ exposes both its global minimum and maximum in this coordinate, the face of $X$ exposes both coordinate extremes of $X$. Indeed the corresponding extreme values add in a Minkowski sum, so both components must individually attain the appropriate extremes.
* If at that same price the coordinate is constant on the face of $`P+B`$, it is constant on the face of $X$. One can vary the $X$ point while fixing a maximizing point of $Z$.

Thus $X$ must have zero width in that coordinate. The only face fact used is that maximizers of a sum decompose into independently maximizing summands, by addition of nonnegative deficits.

Apply this test separately for each $i$. Pay $`-K`$ on $`e_i`$ and one on $f$, zero elsewhere. The endpoints $`0,2e_i+2Kf`$ of $`A_i`$ tie above the middle. They attain both global extremes of coordinate $i$ in $A$, since the other triangles have zero there. Only zero wins in $`B_i`$. Every formal term of $P$ has coordinates in $`[0,2^s]`$ by induction over the physical gates, including repeated inputs. A unit increase in coordinate $i$ costs $K$, more than the entire available gain on $f$. Integrality of the terms forces all winners of $P$ to have the same minimum coordinate $i$. This persists on their convex hull. The two tests apply and eliminate every payload single from the directions of $X$.

By containment of a translate in $A$, only the $f$ direction could remain. At prices minus one on all payload singles and zero elsewhere, $A$ exposes just zero, while a translate of any set parallel to $f$ would tie in full. Therefore $X$ is a point.

## Even an individual padding factor cannot lose a constant-residue summand

Let $U$ be $A$ or $B$. Suppose $`U=X+Y`$ with $X$ a lattice polytope all of whose vertices have one residue. To isolate the triangle of index $i$, pay minus one on all other payload singles and zero elsewhere. Other triangles strictly select zero. The exposed triangle has vertices

```math
 0,\quad b=c e_i,\quad d=(c+1)e_i+2Kf,\qquad c\in\{1,3\}.
```

Each vertex has a unique decomposition into vertices of the summands. For each edge the change in the $X$ component is parallel to the edge, with scalar in $`[0,1]`$. Indeed a price exposing that edge exposes faces adding to the segment, and their respective endpoints add in order. Such edge prices follow by a small perturbation of the triangle price. From $b$ to $d$ the coordinate $i$ changes by one. The change for $X$ must be even and between zero and one, hence zero. The two equal $X$ components can differ from the component at the origin only by a vector parallel to **both** independent edges through the origin. All three components are therefore identical. As zero and $d$ attain the global coordinate extremes in $U$, the same component minimizes and maximizes coordinate $i$ in $X$. The preceding argument eliminates the remaining direction $f$. This claim applies to $A,B$ separately. There is no corresponding assumption on $P$ or $`P+B`$.

## Boundary of the counterexample

This rules out two local explanations for the large matching, literal duplication of an additive factor of the terminal inputs and a nonpoint constant-residue lattice factor inside $A$. It does not block a global regrouping. The expression is still $`P+(A+B)`$, and the added part is explicitly removable as a whole. It also does not force this matching for every choice of representatives. For example take $`z=1`$ in the perturbation, singles two for ones and minus two for zeros, with all other interactions zero. For $`K\gt4`$ both triangles always select their last vertices while the signs still select the word. Thus $A$ has just one residue on these refinements. A size proof must still account for simultaneous choices over all gates and affordable redesign. No size upper bound on the supplied $P$ is used or obtained.

## Checks

[Triangles.lean](Triangles.lean) proves parity for arbitrary signed integer prices, the shared open sector, the endpoint inequalities, the dominance from a unit coordinate gap and the real zero-width test for a shared factor from the stated extremality conditions. The last theorem is parametrized by coordinate and price functions on arbitrary point types. Its application, the geometric decompositions, the constant-residue argument and the cost are hand proofs. All five Lean 4.19.0 axiom reports use subsets of `propext`, `Classical.choice` and `Quot.sound`.

[triangles.py](triangles.py) checks 1,067 signed tests for a triangle pair and all 2,916 strict coordinate gaps at cap eight. It checks both factor sums at four payload bits, their exposed individual triangles, 16 strict selections and 240 ordered crossed identities after omitting the common old term. The cap illustrates the inequality independently of the supplied graph. Replay from the root.

```sh
d=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-sum
python3 -B "$d/triangles.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Triangles.lean"
)
```

**Comparison.** The face identity is standard, for example [Hertrich and Loho, v4, Lemma 4.4](https://arxiv.org/pdf/2411.03006v4#page=14). The [earlier depth example](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/deep-summand/depth.md) at `c691460ccd4b460f8770211cf61912e67aab2ca0` warns against pricing a common addition retained in both supplied sides. The present parity test prevents a common nonpoint summand of the displayed terminal inputs while retaining a different global deletion. Author evidence, independent review and priority open.
