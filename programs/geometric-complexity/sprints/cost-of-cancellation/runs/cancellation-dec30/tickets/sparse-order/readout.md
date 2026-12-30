# The cost of exposing the same face before imposing row equations

**Claim for the triangular dictionary.** The long sums in the [earlier affine replacement](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/sparse-count/raw.md) at `3fd99ebb189017c28d3c74b81a08be85f2eaead3` have optimal **order** among affine readings that agree on all mixed configurations and restore the same exposed correlation face on unrestricted inputs. This holds even if every output can be changed. The charge is for distinct measured pairs used in the linear forms, with free reuse. This is a separate resource from inequalities after projection.

Use the sites, groups, links, readers and mixed configurations of [the coordinate audit](order.md). Call the unique mixed record over $`X\in\{0,1\}^n`$ with zero primary deficit $r(X)$. Here a record includes **all** underlying position and prefix bits. Put $q=\binom n2$. Each unordered group pair $ij$ has a specified reader cell consisting of one bit row $b$ and its port row $d$, with reading $a_{bd}a_{db}$. A bit row belongs to at most two reader cells and a port row to at most one.

## What has to agree

Before any row equations, choose one affine score $H$, $n$ singleton outputs $u_i$ and $q$ pair outputs $v_{ij}$ in the triangular readings. Allow arbitrary real coefficients. Combine repeated terms after expressing XORs as singles and products. Write $W$ for the number of distinct unordered site pairs with nonzero product coefficient anywhere in this collection. Singles and constants are free. Assume the following.

1. On **every mixed record** the outputs $u_i$ are the specified representative bits and $v_{ij}$ are the specified reader products. In particular they are $X_i,X_i X_j$ on $r(X)$. No agreement of $H$ on the rest of the mixed records is needed.
2. All $r(X)$ score within $\gamma\ge0$ of the maximum of $H$ over **all** raw assignments.
3. On every raw assignment within $2\gamma$ of that maximum, for some fixed $0\le\epsilon\lt1/2$, require only
```math
 -\epsilon\le v_{ij}\le\min(u_i,u_j)+\epsilon\qquad(i\ne j).
```

Then, with $\lambda=1-2\epsilon$,

```math
 W\ \ge\ \frac n2\left\lfloor\frac{n^2\lambda^2}{256}\right\rfloor .
 \qquad (1)
```

For $\epsilon\lt1/4$ a separate estimate is

```math
 W\ \ge\ \frac1{n-1}\sum_{j=1}^{\lfloor q/2\rfloor}
              \left\lfloor\frac{q+1-2j}{2}\right\rfloor .
 \qquad (2)
```

In particular take $\gamma=\epsilon=0$ for a fixed affine map agreeing with the sparse display throughout the mixed face and exposing exactly its former correlation face by the same primary price. Compose with that price and the coordinate selector. No new pair appears in the composition. Even a different exposing price is covered if all canonical records are still optimal. Thus $\Omega(n^3)=\Omega(N^{3/2})$ different measurements are required for this transfer under **every** row numbering. No scalar solver is assumed to return such a map.

## Why the coefficients cannot move

On mixed records write $x_b$ for an independent bit-row value. For any two bit rows $b,c$, take the mixed difference in $x_b,x_c$ holding all row choices fixed. Only their reciprocal product contributes. Its coefficient in every selected output must be zero. For a bit row $b$ and matching row $d$, vary $x_b$ and change row $d$ from a different label to $b$, using all exits and holding other rows fixed. Only the reciprocal product at $bd$ contributes to this mixed difference. Its coefficient is one in the designated pair output if it is that reader, and zero otherwise, including in every singleton output.

On $r(X)$ each bit row depends on a single group bit, each linked matching row on its source group bit, and each spare row is fixed. This includes all prefixes. Reciprocal matching products are zero off the links, and on a link both positions depend on the same group. Thus within any selected output all terms on $r(X)$ are unary or constant except the **one fixed reader** in each $v_{ij}$. A coefficient comparison just on $r(X)$ would fail here.

## Splicing a single flip

Give position $a_{bd}$ height $\min(b,d)$ in physical row numbers. Give a prefix the preceding position's height, using the first position at the start. Every measured pair has height difference at most one. Reciprocal positions agree. Even where a list skips its own row, taking the minimum clips the jump to one.

Partition the integer heights into consecutive blocks. For each used pair crossing a block boundary pin the group determining one endpoint on $r(X)$ to zero, doing nothing for a constant endpoint. This pins at most one group per crossing. On all records obtained by taking whole blocks from canonical records with these pins, that endpoint stays constant. Every term of $H,u,v$ is consequently a function of a single block plus possible constants. Assign crossing terms to the block of the other endpoint. On canonical inputs the singleton contribution of each block is affine in the free bits. The only non-unary term of $v_{ij}$ for free $i,j$ is $X_iX_j$ in its reader block.

Take any union of blocks as the left side. For two canonical records respecting the pins, exchange their left sides in both directions. Both resulting splices are legal raw assignments. For each output and the score their sum equals the old sum. Each score is therefore at least $\max H-2\gamma$, since its partner cannot exceed $\max H$.

Fix a free pair $ij$. Compare two canonical words differing only in $X_i$, first at $X_j=0$ and then at $X_j=1$, other bits fixed. Let $a$ be the left contribution to the change of $u_i$ from zero to one. It is the same in both comparisons. The left change of $v_{ij}$ is $z$ in the first and $z+c$ in the second, where $c=1$ if the reader is on the left and zero otherwise. Form a splice by taking the left of the one word and the right of the zero word, and the opposite splice. Their singleton values are $a,1-a$. For $X_j=0$ their pair values are $z,-z$. For $X_j=1$ they are $z+c,1-z-c$. The two lower tests in the first comparison and the two upper tests in the second imply

```math
 -\epsilon\le z\le\epsilon,\qquad
 -\epsilon\le z+c-a\le\epsilon,\qquad |c-a|\le2\epsilon .
 \qquad (3)
```

This uses only four canonical words at a time. The values of the recoded outputs on splices may be fractional.

## How many different pairs have to cross?

For two blocks and $\epsilon\lt1/4$, (3) forbids a free label incident to free readers on opposite sides. All edges of the complete graph on free labels therefore lie on one side, since incident edges have the same side and any two disjoint edges are joined by another edge. With fewer than two free labels there are no free edges. In either case one side has only edges touching pins. If $l$ readers lie on the left and $C$ used pairs cross this cut, then $\min(l,q-l)\le(n-1)C$.

Sum this inequality over all cuts between consecutive heights. Each used pair crosses at most once. For reader heights $h_1\le\cdots\le h_q$ the sum of the minima is $\sum_{j\le\lfloor q/2\rfloor}(h_{q+1-j}-h_j)$ by counting the cuts separating each extreme pair. At most two readers have any height, by the row incidence bounds. This proves (2).

For the larger tolerance range, fix free $i$. Say a block is incident if it contains a reader joining $i$ to another free label. Each incident block contributes at least $\lambda$ to the singleton flip by (3) applied to that block. If there are $k\ge1$ such blocks, take the union of all but one of them. The omitted reader has $c=0$ for this union, so the union contributes at most $2\epsilon$. Hence $(k-1)\lambda\le2\epsilon$ and $k\le1/\lambda$. This handles signed contributions from the nonincident blocks without bounding them individually.

Take integer width $w=\lfloor n^2\lambda^2/256\rfloor$. If zero, (1) is immediate. Otherwise use consecutive blocks of width $w$. Among the $w$ shifts some shift has at most $W/w$ crossings, since each used pair crosses for at most one shift. If $W\lt nw/2$ then more than $n/2$ labels remain free. Let $d_B$ count incident free labels in block $B$ and $p_B$ count its free readers. By the height multiplicity, simplicity and incident block bound,

```math
 p_B\le\min(2w,d_B^2/2)\le d_B\sqrt w,\qquad
 \sum_B p_B\le\sqrt w\, n/\lambda \le n^2/16 .
```

Yet more than $n/2$ free labels give more than $n^2/16$ free pairs for $n\ge4$. This proves (1). The two-side test alone admits $a=1/2$, $z=-1/4$ for $c=1$ and $z=1/4$ for $c=0$ at $\epsilon=1/4$. The many-block estimate is needed to go beyond that test. No optimal threshold for the whole model is claimed.

## A finite scalar test at the same tolerance

Here is a version that does **not** ask for any maximizing configurations from the competing representation. Fix one affine map on unrestricted triangular readings agreeing with the sparse display on all mixed records. Let $H$ be its primary score $A$ and $u_i,v_{ij}$ the selected outputs. For each unordered group pair test the three scalar supports at

```math
 H-v_{ij},\qquad H+v_{ij}-u_i,\qquad H+v_{ij}-u_j .
```

All $3q$ mixed maxima equal $s$. The empty input attains them. On other canonical inputs this follows as an upper bound from the product inequalities. Off the face the integral deficit is at least one, enough to pay any single bonus. These are fixed integer prices of magnitude at most four in the displayed coordinates.

Assume only that all raw maxima are at most $s+\epsilon$. Mixed agreement gives the matching lower bounds automatically. Now count $W$ using only the union of measured pairs with nonzero coefficients **after collecting terms in each of these prices**. Estimates (1) and (2) still hold in their respective ranges. In particular every fixed $\epsilon\lt1/2$ forces $\Omega(n^3)$ distinct pairs. Pure $H$ need not be tested.

To see this put
```math
 v'_{ij}=v_{ij}-(H-s),\qquad u'_i=u_i-2(H-s).
```
The first is $s$ minus the first price and the second is $2s$ minus the sum of the first price and the price subtracting $u_i$. Each adjusted singleton is shared over all partners. These forms use only the counted pairs. The scalar tests are precisely $-\epsilon\le v'_{ij}\le\min(u'_i,u'_j)+\epsilon$ on **all** assignments, and the primed outputs are correct on the canonical words.

The adjustment changes values on other mixed records, so one must recheck the coefficient argument. On those records $H=A$. The bit-row contrasts above force zero bit–bit coefficients in $H$ and force its only bit–matching products to be the prescribed bound products, including the third ports. Each such product is unary on canonical inputs. Thus the primed outputs still have exactly the same termwise unary property and the same single quadratic reader on the free cube. Apply the block proof to the *collected primed forms*, with no score needed for splicing. This proves the scalar version. Allowing a separate recoding for each price would lose the common singleton in (3). An arbitrary lift or signed scalar circuit is under no obligation to supply these affine forms on this host.

## Matching order of growth and the first escape

For clarity, here is how the [historical affine construction](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/sparse-count/raw.md#cost-of-expanding-this-affine-map) meets the exact hypotheses. Keep the literal slots except for the link entries. In a bit row let $D_b$ count changes along consecutive positions spanning its three terminals. For a link between port rows $d,f$, join each endpoint flag to its pair position along its row. For earlier and later positions $a,a'$ at indices $h\lt k$, count

```math
 |a-S_h|+\sum_{j=h}^{k-2}|S_j-S_{j+1}|+|S_{k-1}-(1-a')|,
```

where $S$ are the prefix bits. Add the two row counts and the disagreement between reciprocal pair positions to obtain $C$. Give this link $D=D_b$ if it starts at the third port of $b$, and zero otherwise. Replace its indicator by $1-(y_d+y_f+C+4D)/2$. All tests are measured XORs or their complements. On mixed records the row cost telescopes to $1-a-a'$ and $D=0$, giving the required link indicator.

On unrestricted records the deficit of the old primary price after this substitution is

```math
 \sum_{\rm spares}(1-y)+\sum_{\rm links} C+4\sum_b D_b
 +\sum_{\rm bound}\big(|X_{bh}-y_{bh}|+x_b-X_{bh}\big).
```

Only ports one and three can incur the last signed difference. Together they cost at worst $-2D_b$ per bit. Equality at zero deficit thus forces consistent bit terminals, all bindings, all spare flags and equal link flags by the two complemented tests per link. At nonzero deficit the loss is integral and at least one. Since selected bits and products are binary, the three scalar probes also pass exactly. At zero deficit the resulting link entry is one minus its flag. The entire old exposed display with the sum is recovered, though unused raw bits need not be unique.

Order each noncycle edge's two copies together, each copy adjacent to its three port rows. Sort those eight-row blocks by group-index sum, then lexicographically. Append padding copies with their ports and finally spares. Bit paths and first links have bounded length. Consecutive nonpadding copies internal to a group have neighbor indices differing by at most four. Each sum occurs at most $n$ times, so these links cost $O(n)$ each. The $O(n)$ boundary and padding exceptions cost $O(n^2)$ each. Total length is $O(n^3)$, including expansion in the measured coordinates. Coefficients have bounded magnitude and denominator at most two in the XOR chart. The earlier $39N$ old lift separately charges the compressed outputs by tree tables. It does not bound the number of measured pairs used to produce them.

**Failure test.** Drop agreement away from the canonical records. Place the $n$ representative bit rows first. On each of those rows reward equality only on the consecutive positions addressing the other representatives by subtracting adjacent XORs from zero. Read each row's first such position as its single, and the reciprocal products within this subarray as the pairs. All canonical words maximize, every maximizer gives a correlation word, and $O(n^2)$ pairs suffice. The sparse affine inverse can recreate the canonical display. To realize the scalar control too, subtract half the number of consecutive disagreements from its aggregate output. This makes the primary score exactly $s$ minus that number, paying every off-face bonus. On mixed records with all bit rows one and a reader flag zero, this pair readout returns one instead of zero. Thus even exact face recovery in isolation loses the extra factor. This control makes no assertion about cheap old outputs on unrestricted inputs.

The lower bound leaves open different hosts, nonlinear observations, relaxing agreement on the mixed data, and a superlinear positive price obtained without that face. It charges physical readings before restriction. It cannot be added to the [inequality estimate](positive.md) or used to infer an unrestricted gate cost.

## Verification

[Splice.lean](Splice.lean) proves the scalar adjustment inequalities, the near-optimality implication from score sums, (3) from its four inequalities, the two-side obstruction and its local boundary example, and the incident-block limit from subset tests. With the pinned Lean 4.19.0 and trust zero all six declarations report only `propext`, `Classical.choice` and `Quot.sound`. The coefficient argument, construction of the splices, counting and geometric conclusions are hand proofs. [cuts.py](cuts.py) checks height counts and the exact free-reader property on 42 layouts and 1,707 shifted partitions using `mask.py` and `raw.py` at the above pin. It also tests the flip inequalities on a finite grid. These checks have no independent verdict.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/sparse-order
python3 -B "$d/cuts.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
  "$HOME/.elan/bin/lean" -j 2 --trust=0 -DwarningAsError=true "../$d/Splice.lean")
```
