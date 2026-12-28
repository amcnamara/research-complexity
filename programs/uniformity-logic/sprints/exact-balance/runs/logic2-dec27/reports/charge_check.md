# A smaller charge for degree-two saturation

Supervisor · 28 December 2026 · [Realization](../../../../../OBLIGATIONS.md) · receiving calculation

**Retain the [LOCAL argument](https://github.com/amcnamara/research-complexity/blob/201aaf2546474bdd4c9770aeb2eaf92399b2b1d2/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-all/charge.md) as a candidate.** Its deficiency estimate can be strengthened by counting separately at each distance and splitting a unit between two distinct lateral partners. This checks the margin used in the handback. No extra degree restriction is required.

Use one simple subcubic graph of girth at least seven with no leaves and any number of isolates. In one region of order $`n>46`$ formed by edges on seven- and eight-cycles, use the [profiles](../tickets/l2-local-all/reduction.md#the-profile) in the original graph. Let $m$ count `Q-GS` marks, $p$ those choosing a cubic saturated fourth site, $z$ deficient sites and $d$ reserved vertices for tiny sites. A deficient site is unmarked with at most one marked neighbour. For $w$ dissenting sites in the region when the nine majority answers agree, let $e$ count dissenters of types `NP-GS` and `PQ-GS`. Then the strengthened consequence is

```math
 n-2w\ge n/72-2e.
```

## What is inherited

Keep LOCAL's receipt inequality $`4m+p+z+d\le2n`$ and [reservations](../tickets/l2-local-all/regions.md#tiny-sites-cost-less-than-half) giving $`d\le z`$ and $`w\le m+d/3+e`$. These are graph premises for this calculation. In particular the receipt inequality needs the exclusion of three senders.

The key shared-pair step in that exclusion is that an outward site shared by two branches has an edge to each of their third sets. Its single remaining edge must supply both lateral partners. The shared sites therefore come in pairs and cannot participate in a third set. Three pairs would occupy twelve memberships, exhausting the three capacities of at most four. That would close the component within the four-ball. With at most two pairs, sending from all three branches requires two distinct branch pairs and a mutual choice on one. The contradiction in the parent uses the absence of adjacent doubles and the separate exclusion of a degree-two third site. The 4 and 136 local matching cases in [charge.py](../tickets/l2-local-all/charge.py) also gave at most two senders on replay. Coverage of the local cases depends on the graph arguments.

## A second accounting for the deficiency step

Send a new unit from each of the $`m-p`$ marks $q$ choosing a degree-two saturated site $y$. Use both shortest paths $`q,a_i,w_i,x_i,y`$ for $`i=1,2`$. They are internally disjoint by girth. Apply the [deficiency argument](../tickets/l2-local-all/charge.md#finding-the-strict-margin) in this order.

1. If either $`w_i`$ is unmarked, send the whole unit to one such site. It is deficient.
2. Otherwise both $`x_i`$ are unmarked. If $y$ is unmarked, send the whole unit to $y$.
3. Otherwise take the lateral partner $`t_i`$ of each $`x_i`$ in the third layer from $q$. The parent argument makes each $`t_i`$ deficient. The $`x_i`$ cannot be partners of one another since both touch $y$. Their partners are distinct since lateral edges form a matching. Send one half to each.

All recipients are in the region. The two paths form an eight-cycle, and each lateral edge lies on a seven-cycle through $q$. Measure loads in doubled units.

* A cubic recipient can receive from distances two and three only. In either case it has a degree-two site at distance two, namely the relevant $y$ via $`x_i`$. Thus there are at most six sites at distance two and eleven at distance three. Its load is at most $`2\cdot6+11=23`$.
* A degree-two recipient cannot be a lateral partner in case 3. At most four sources can be at distance two. Every distance-four source needs a path through **each** of the two branches of the recipient. There are at most eight nonbacktracking length-four paths per branch, hence at most eight such sources. If there is even one distance-two source, one branch has a degree-two site at depth two, reducing its path count to at most $`2(1+2)=6`$. The load is at most $`\max(2\cdot8,2(4+6))=20`$.

Thus $`2(m-p)\le23z`$. Put $`u=m+d/3`$. The inherited inequalities imply

```math
 n-2u\ge p/2+z/3,\qquad
 u\le p+71z/6,\qquad
 72(n-2u)\ge n .
```

This proves the claim. In particular when $`e=0`$ a region above 144 has score greater than two. This lowers the finite threshold in the parent's strict-majority alternative. Dense dissent on the other two profiles remains open.

## Checks and limits

[ChargeCheck.lean](ChargeCheck.lean) verifies the doubled capacity calculation and final arithmetic under the stated hypotheses. [charge_check.py](charge_check.py) uses the parent's presentations with two capping conventions and tests every available degree-two target. Among 3,697 presentations with repetitions there were 4,312 choices, **all using case 1**. Cases 2 and 3 remain hand arguments. These tests confer no independent verdict.

```sh
d=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports
python3 -B "$d/charge_check.py"
"$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" --trust=0 -DwarningAsError=true -j1 "$d/ChargeCheck.lean"
```
