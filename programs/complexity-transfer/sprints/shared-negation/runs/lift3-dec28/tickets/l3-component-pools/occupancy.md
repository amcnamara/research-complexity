# A shared count certifies missing branches in every lightly loaded component

Use the [same model and positive preprocessing](pool.md#interface-on-the-fixed-family), including the actual matching rounds. Work on the surviving nodes, with adjacency by shared labels. This escape has **no bound on competing components**, their size, placement, load or scores. It does impose a local condition on the desired component. The condition is tested here without supplying roots of components, a layout, active incidence lists or gaps in such lists.

## Load

Use all possible marks $`i=(a,j)`$, one for each label $a$ and integer $`3\le j\le d_a`$, where $`d_a`$ is its fixed number of potential incidences. The mark is on if $`r_a\ge j`$. These are precisely the bits counted in $`c_C`$ on a component $C$. Multiplicity at one label counts repeatedly. Take integers $`B\ge1`$, $`1\le w\le\ell`$ and put $`t=wB\le N`$.

For each mark, **even when off**, form a set $`M_i`$ of nodes in the component containing its label, empty for an unused label. Use positive gates in absences for these sets. Require that whenever $a$ is used, the set has size at least $`\min(t,s_C)`$. For a concrete choice use the union of the radius-$`t-1`$ balls about the nodes containing $a$. Connectedness gives the bound since before saturation any further step adds at least one node. The bounded possible degree gives cubic price for all starts and radii through $t$. More generally the argument works with any such sets supplied for the same price.

At every potential node $x$ form the load $`d(x)=\sum_{i\ \mathrm{on}}[x\in M_i]`$. The desired failure has an inconsistent component with

```math
               s_C\ge t,\qquad \max_{x\in C} d(x)\le B .
               \qquad (4)
```

With balls this permits many clusters. It implies $`c_C t\le B s_C`$ by double counting. The score condition $`s_C\ge w(c_C+1)`$ is unnecessary here. There is no requirement that the balls leave any node uncovered. At $`B=1`$ the balls of active marks must be disjoint. With $B$ growing the scale $t$ grows too.

## Forced insertion

At a potential node $x$ put $`q(x)=\min(d(x),B+1)`$, then set $`q(x)=B+1`$ on **all** nodes of any component containing a load at least $`B+1`$. This is a positive OR into each unary cut, using reachability. Let

```math
         Q=\sum_x q(x),\qquad R=\lfloor Q/t\rfloor,\qquad
         0\le R\le K'=\lfloor N(B+1)/t\rfloor\le 2N/w .
```

For every possible mark recompute $`Q_i`$ with that mark forced on and exactly the same sets and graph. At a trial value $r$ for $R$ use the positive signal

```math
                          [Q_i\ge t(r+1)].
                          \qquad (5)
```

At the correct value (5) certifies an off mark. Indeed forcing a mark already on changes nothing, even on a component where (4) fails. For an off mark on a used label of a component satisfying (4), every node in $`M_i`$ has at least one unit of headroom. Its value increases by at least one with the forced mark, including when this sets the entire component to capacity. Nothing decreases. The increase is at least $t$, proving completeness of (5) on those labels. The one spare unit per node handles overlap, including a component that was already covered.

In fact the same proof works **without** filling an entire overloaded component. It is enough to sum truncated loads and require $`|\{x\in M_i:d(x)\le B\}|\ge t`$ for each off mark at a used label of the target. One can enlarge the sets for this version. For example radius $`2t-1`$ with $`s_C\ge2t`$ tolerates up to $t$ already saturated nodes in each such set. Even more strongly, with the filling rule omitted **any number of saturated nodes anywhere are permitted** if the off marks have these witnesses. Neither formulation uses the load condition as a promised external input. Use either or both under one selector.

## Why partial signs are safe

At an active node $u$ every incident label $a$ has $`r_a\ge2`$. Use the guessed rank and (5) to certify exact multiplicity $m$ by the lower test $`[r_a\ge m]`$ and the certificate for $`r_a\lt m+1`$. At the top use the constant true upper bound. For each potential incident node $v$ let $`D_{a,v}`$ be the OR over $m$ from two to $`d_a`$ of this certificate AND at least $m$ other active incidences at $a$ excluding $v$. At the selected rank these certificates of absence are always sound. They are complete at labels of (4). A failed upper test leaves an unknown. Using it as evidence of presence would be unsound.

For any target $y$ compute positive nonreachability signals on potential starts, with $`A_v`$ the positive activation bit of $v$,

```math
 H^0_{uy}=[u\ne y],\qquad
 H^{h+1}_{uy}=H^h_{uy}\land
 \bigwedge_{a\ni u}\bigwedge_{v\ni a}
 \left(D_{a,v}\lor(A_v\land H^h_{vy})\right).
 \qquad (6)
```

All incident lists in (6) are fixed lists of possibilities. At selected rank and active start this implies that no path of length at most $`h+1`$ reaches $y$, by induction using soundness of $`D_{a,v}`$ at all actual neighbors. On (4) it is an equivalence by the same induction, even for targets outside $C$. No read of a nonreachability bit at an inactive neighbor is needed. The opposite rail, ordinary reachability, is positive everywhere.

After $N$ rounds use these two rails at each active root to describe membership of **all** equations in its component. A missing row is the zero equation in the fixed scalar system. Each entry and right side now has both signs, possibly incomplete. Test failure with the [cubic signed calculation](../l3-hidden-slopes/deficit.md#check-the-remaining-components-together) replacing every intermediate value by positive circuits for its true and false flags. This uses AND and OR by De Morgan, and swaps for negation. At the selected rank every supplied pair is coordinatewise at most the genuine two flags. Monotonicity of the entire simulated network implies the asserted failure is sound, with equality on a component as in (4). Gate by root activation and OR all failures. This argument also works on components with no marks. Preliminary rejections retain their own guards.

## Costs on raw inputs

For every $`r=0,\ldots,K'`$ the last procedure gives a positive circuit in absences which signals failure at its correct rank, possibly incompletely. Dualize to obtain the raw **pass** bit at this rank, as well as the cuts of $`K'-R`$. The [common search and final answer](pool.md#raw-implementation-and-the-one-decision) take this additional summand, at cost $`\ell-\log_2 w+O(1)`$ NOTs including the reviewed pair and the fixed logical guards if used. This is one raw answer accepting all $U$ and rejecting every covered $V$, including every reviewed agreement. The remaining raw cases in $Z$ still need a decision.

There are $`O(P)`$ marks. Unary load tests at all nodes cost $`O(P^3)`$. Even sorting the $`O(P B)`$ unary units for the total by quadratic insertion costs $`O(P^4)`$ per forced recalculation, $`O(P^5)`$ overall. Equation reachability and (6) are at most cubic per rank. All root checks together take $`O(P^4)`$ per rank. Including preparation, dualization, the pair and final answer, $`O(P^5)`$ physical gates suffice. For fixed boundedly many choices of $B$ this works at any cap degree above five. At eight it has $`o(P^8/L)`$ cost. Both $B$ and $w$ may grow with $P$ independently up to the stated product bound. In particular $`w=\lfloor\sqrt{\ell}\rfloor`$ and $`w=\lfloor\ell\rfloor`$ reach the respective targets on the stated restrictions without a special subsequence. Taking $J$ simultaneous allowances adds $`\log_2 J+O(1)`$ to the bound on NOTs and a factor $J$ to the gate bound for $`J\le\ell`$. A loss of order $L$ from trying every dyadic scale would consume the saving.
