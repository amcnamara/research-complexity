# Packing the dense row dictionary with old readers

The [unmodified cycles](plain.md) spend essentially all their varying price directions. Allow longer cycles and external row pairs on the **same host** and one can simultaneously charge nearly the entire dense dictionary using fewer outputs. This uses the root and external pairs of [the row argument](../../reports/2026-12-30-015116-rows.md) at `852994d9c6557baa4041336cc4929bfba6617723`. The [aggregate construction](../aggregate-ports/paired.md) at `0cda6127463327a1ecf0581ec1c46d9a6f812175` studies a changed set of visible products. Here we keep the full signed diagonal followed by old scores. The new step is to pack many actual images with simultaneous, integral price corrections, even when an edge appears in many different roles.

## Claim

Use $m$ labels with $`4\mid m`$, $`s=9m/2`$ rows and $r$ restored products on any fixed labels, as in [the dictionary](../face-reuse/observations.md#family-and-charged-resource). Write $`D=3m+r+\binom{s}{2}+sm`$ for the reduced dimension before row equations. Let $`n\ge7`$, $`c=\binom n2`$, $`q=c+n`$ and

```math
 2(n+1)(n-1)+2q\le r\le m .
```

There are $k$ exposed restrictions, defined below, with

```math
 \binom{s}{2}+s(m-3)-n^2\lt kq\le \binom{s}{2}+s(m-3),
```

admitting one joint linear substitution of $k$ independent $`C_n`$ scores **up to affine terms**. Signs can be chosen separately for each restriction, and unused rows can have multiple completions. The substitution uses only matching and exit prices, so it works also after all third products are deleted on these exposed faces. These are $k$ separate supports on one price input. As in [the original placements](plain.md), successive aligned exposures of the sum and the common addition have exactly these differences for every addition.

By [the direct sum](joint.md), at fixed outer depths and polynomial budgets in $m$, taking $`r=\Theta(m)`$ and $`n=\Theta(\sqrt m)`$ gives $`k=\Theta(m)`$ and

```math
 h\ge D-O(m^{3/2}\log m\log\log m).
```

More generally, if $`n/(\log m\log\log m)\to\infty`$, choose the terminal block parameter there a sufficiently large multiple of $`\log m`$. The deficit is $`O(m+k n\log m\log\log m)=o(m^2)`$. This conclusion also applies when all these outputs and the original ones are required together. Do not add the two bounds. Their price directions lie in one space.

## One layout, with external pairs

Give one layout $q$ disjoint ordered pairs of external rows $`(A,B)`$ with one specified fallback exit each. Exclude the own exit of any port row from its fallback. Index pairs by $`0\le i\lt j\le n`$, taking $`X_0=1`$. The root edges give singles and the others give pairs. Discard from the pool of restored labels any label with a port among the external rows. This loses at most $2q$ labels. Use $`2(n-1)`$ remaining labels per group, one group per $`X_i`$.

Expose the signed diagonal on every restored label first. Take the following old restrictions inside it.

* Link the third and second ports along the chains and around the cycle as in [the original layout](plain.md). To keep every copy equal to its group bit, require an internal receiving second flag to be equal or opposite to its own bit according to the predecessor's sign. On the cycle links leave the receiving second unbound. Pin the root's initial copy to one.
* There are $`n-2`$ noncycle clique incidences per group. Use one first port per incidence and the old first-to-first links with lower endpoint bound. These and the cycle readers give every $`Z_{ij}=X_iX_j`$ on configurations as an affine old expression. In particular a complemented sending flag on a cycle edge changes the raw product to the receiving bit minus that product.
* Exactly $n$ first ports remain per group. Use one per incident external pair. Bind its flag to its bit and permit just its own exit or pairing to the assigned external row. Thus $A$ is free exactly at $`X_i=1`$ and $B$ at $`X_j=1`$. When free, each may take the stated fallback or pair with its mate when both are free.
* Give every other row two reserved nonown exits to choose from. Pin unused restored bits to their sign flip and all other unused bits to zero. Their own flags vanish, including on external port rows, as required by the signed diagonal.

These conditions are one old exposure. Give unit reward per row obeying permissions, counting an allowed pair twice, and subtract the binary mismatch costs for all bindings and pins. For opposition use $`1-x-y+2xy`$ at the bound old port. These are all nonnegative penalties and attain zero simultaneously with all row rewards by taking arbitrary free group bits and the allowed fallbacks. Additional unused labels with no restored product require no diagonal condition.

Finally expose the sum of $`E_{AB}-Z_{ij}`$ over the external pairs. Each term is nonpositive on the preceding face, and zero can be attained simultaneously for every assignment. On the resulting face the respective pair and two fallback entries on generators are

```math
 E_{AB}=X_iX_j,\qquad Y_{A\alpha}=X_i-X_iX_j,\qquad
 Y_{B\beta}=X_j-X_iX_j .
```

Here $Y$ denotes an exit. All other varying matching edges are literals of one group bit. This follows for the edges from the spare first ports to the external rows as well. Every product at a port belonging to an unused label is zero. All choices on the unused rows still tie. The projected readings used below are affine functions of the monomials, even though the full face may have many completions. We need neither uniqueness nor a prescribed completion when prices outside the test are present.

## Pack the prices

At each row omit its own exit, or a dummy exit if it has no owner, and reserve two other reference exits. There remain $`m-3`$ eligible exit prices per row. A marked exit always sits at $A$, using that exit as fallback, with $B$ using a reference. For a marked matching edge both fallbacks use references. All marks are distinct in the common display.

1. Make $`k_E=\lfloor\binom{s}{2}/c\rfloor`$ batches of $c$ disjoint edges for the nonroot pairs. In the round-robin factorization, pair a fixed row with $z$ modulo $`s-1`$ and pair $`z-i`$ with $`z+i`$ for $`1\le i\lt s/2`$. Each unordered pair occurs once by uniqueness of the midpoint modulo the odd modulus. Consume factors in batches of $c$. If $`u\lt c`$ edges remain from one factor, at least $`s/2-2u\ge c-u`$ edges in the next factor avoid them. Use those first. Discard fewer than $c$ final edges.
2. In each such layout also mark $n$ exits on distinct rows avoiding the $2c$ assigned rows, for its root pairs. Give each a distinct free mate. This is possible greedily since $`m\ge3n^2`$, $`2q\le s`$, and

```math
 k_E n\le s^2/(n-1)\le(27/8)m^2
 \lt(s-2c-n)(m-3).
```

If fewer than $n$ eligible rows remained outside one batch, at least $`s-2c-n`$ rows would already be exhausted, contradicting this estimate.

3. Of the remaining $`s(m-3)-k_E n`$ exits use $`k_Y=\lfloor(s(m-3)-k_E n)/q\rfloor`$ batches of $q$ exits for complete layouts. Here $`k_Y\ge m`$ by the preceding bounds and $`q\le m/5`$. List exits grouped by row, truncate to $`qk_Y`$ elements and deal cyclically into $`k_Y`$ batches. No row repeats in a batch. Choose mates disjoint from these rows and one another. Use any $n$ marked exits for the root pairs in each layout.

Take $`k=k_E+k_Y`$. The omissions total less than $`c+q=n^2`$ beyond the three reserved exits per row. The separate assignments of physical labels for the cycles can now be made in every layout.

## Remove the interference by a linear substitution

All unmarked prices are zero. Given arbitrary desired monomial prices for all layouts, set marked prices in this order.

* First set every marked matching price to its desired nonroot pair coefficient. In an edge batch the only possible additional effects of any such prices are on singles and constants, since its nonroot external edges are exactly its own marks. In an exit batch, the marked matching prices may also change the nonroot pair coefficients.
* At each nonroot pair in an exit batch let $e$ be the current price of its external edge and $z$ the desired coefficient. Give its marked exit price $`e-z`$. Its value $`X_i-X_iX_j`$ corrects the pair and adds only a single. Such a marked exit is **zero in every other layout**. There it is neither a permitted fallback nor a reference or own exit.
* In each layout compute the resulting single coefficients $`b_j`$ before any root exit prices. These include all contributions of matching links and root external edges. For desired coefficient $`a_j`$ set the root mark at $A$ to $`b_j-a_j`$. Its reading is $`1-X_j`$ and it too vanishes elsewhere. This finishes all singles leaving only affine constants.

Thus one common price vector implements the entire product of independent tests. For each layout all assignments attaining the corresponding monomial score, all their completions and all covers over those readings are retained. Allowing arbitrary full prices in the original tuple only strengthens the demand. This proof never chooses a tie representative.

A layout needs $`O(m)`$ sparse entries with logarithmic indices. The exposing scores are successive, each with bounded coefficients after collection apart from a possible $`O(m)`$ constant. Integer priorities of polynomial magnitude suffice if they are combined using the score ranges. Each test price uses $`O(B+\log m)`$ bits for integral $B$-bit inputs by the literal expansion, and constants obey the same bound. The substitution takes $`O(km)`$ signed affine wires of bounded weight using intermediate sums and fan-out, including affine offsets. Indices cost $`O(\log m)`$ bits each. The physical maxima charge in [the joint model](joint.md) does not count these affine wires or repeat a shared gate per layout. The [fixed host expansion](../one-host/faces.md#forward-dictionary-and-coordinate-selectors) costs $`O(m^2)`$ more operations once. This gives no procedure for evaluating the unrestricted supports.

## Exact instance

[dense.py](dense.py) checks $`n=7,m=r=152`$, with 11,982 layouts, 233,583 matching marks and 101,913 exit marks. Six eligible prices are left over. In 18,039 nonroot exit cases the external edge itself was a matching mark elsewhere. The script checks the assignment of ports, mixed signs and score corrections on 12,236 binary configurations including all core assignments in two layouts. These are incidence and score identities. The general exposure, simultaneous lower bound and dependence on the [two candidate lemmas](joint.md#checks-and-premises) are hand arguments.

```sh
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/shared-readers
python3 -B "$d/dense.py"
```
