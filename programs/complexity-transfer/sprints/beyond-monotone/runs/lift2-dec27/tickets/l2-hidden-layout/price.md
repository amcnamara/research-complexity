# The additive cost and the sharp cap

**REVERSE · reuse · candidate.** In the [fixed comparison](tree.md#fixed-comparison) require acceptance on every word in $U$ and rejection on the chosen negative set, exactly. Other outputs are free. Pay once for each physical binary AND, binary OR and unary NOT, including negated inputs and every producer. Depth, fan-out, inputs, constants and wires are free. Optimize all gates and all auxiliary signals together.

Use $`C_k`$ for minimum size with at most $k$ NOTs. Use $`J_m`$ for the minimum size of one monotone DAG giving nested cuts $`B_i=[r\ge i]`$ on the cube for $`1\le i\lt m`$ and increasing decisions $`D_0,\ldots,D_{m-1}`$. Here $`r=\sum_i B_i`$ and only $`D_{r(x)}(x)`$ is required correct on each promised word. Allow empty ranks. Put $`B_m=0`$. These output names are local to the counting argument.

### Joint conclusion

Let $`\mathcal C`$ be either minimum, at **any** fixed budget $`k\ge0`$ or $`m\ge1`$, possibly depending on $P$. Write $`s_H=\mathcal C(U_H,B_\Pi)`$, $`s_0=\mathcal C(U,Z)`$ and $`s_2,s_T,s_G`$ for the costs against the three [unions](tree.md#fixed-comparison) in order. Then

```math
s_H\le s_0,\qquad
s_0+4n-3L+5\le s_2\le s_T\le s_G\le s_H+18n+34L+p-22. \qquad (1)
```

In particular, even **one** hidden bit selecting between two opposite tree labelings costs $`\Theta(P)`$ extra physical gates relative to the optimized fixed-label problem. All host swaps together cost at most $O(P)$ extra, without adding any ranks or NOTs. This is an additive comparison of minima. The construction never recovers a label string.

## One hidden bit costs linearly many gates

By [the copying face](https://github.com/amcnamara/research-complexity/blob/ded5c640b9b81e1f0e050a75ca735938c3a088cb/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-remote/flag.md#the-map-on-all-words), $`\Phi(U_H)\subseteq U`$ and $`\Phi(B_\Pi)\subseteq Z`$. Restriction to this one face costs no gates and recovers the source requirement, proving $`s_H\le s_0`$. By [the two upper counts](tree.md#physical-costs), $`s_0\le s_H+4n+12L-1`$ and the last inequality of (1) holds. The point of the lower proof is to count gates **lost** in the same restriction.

### A family of sensitive neighbors

For each source vertex $u$ form one word $`y^u`$.

* At the root allow every tuple giving flag one. At other internal sites require equality of all retained flag incidences. All unused positions are free.
* At $u$ allow only flag zero with the zero source tuple. Other positions there are free. Make every other vertex completely full.

The decoded source star at $u$ is empty. This gives a witness with zero slopes, odd only at $u$, hence membership in $`B_\Pi`$, even if $u$ is a singleton part. To check the host requirement, take the source word with that star empty and all others full. Its copied face word lies below $`y^u`$. Every witness of $`y^u`$ therefore has the compulsory path by the [switch argument](https://github.com/amcnamara/research-complexity/blob/ded5c640b9b81e1f0e050a75ca735938c3a088cb/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-remote/flag.md#all-witnesses-have-the-same-compulsory-path). At least one witness exists by [the decoder implication](https://github.com/amcnamara/research-complexity/blob/ded5c640b9b81e1f0e050a75ca735938c3a088cb/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-remote/decoder.md#why-the-directions-agree). Thus $`y^u\in Z`$. The argument works in the original logical coordinates including all prescribed public swaps.

Use $`y^u`$ and its simultaneous tree flip for each $u$, at most $2L$ negatives in $`Z_2`$. An absent port is sensitive for such a word if adding it alone gives a member of $U$.

1. All eight root ports with outgoing zero are sensitive for $`y^u`$. Set all flags zero, source addresses zero and choose unused addresses freely. The flipped word gives the opposite eight.
2. At a nonroot internal vertex $w$ on the route to $u$, any tuple with incoming one and outgoing zero towards $u$ is sensitive. Above $w$ use flag one. On each subtree below $w$ use the value specified by the new tuple, including the zero on the route to $u$. Other leaves are full. Set all source addresses zero and match unused positions as desired. The flipped word gives the symmetric test. Taking the union over $u$, for a vertex with $d$ children this exposes every port with some child disagreeing with the incoming bit. For $d=1,2,3$ there are respectively $8,12,14$ such ports, at least $8+3(d-1)$.
3. At $u$ every tuple giving flag one is sensitive for $`y^u`$. Extend its source addresses arbitrarily and put flag one everywhere. The flipped word therefore exposes the eight flag-zero ports at $u$.

We count only positions fixed to constants by the **original** copying face. All internal sites qualify, and all eight flag-zero ports per leaf qualify. Summing $d-1$ over internal vertices gives $L-1$, the root term being zero. Thus at least

```math
F=16+8(n-1)+3(L-1)+8L=8n+11L+5 \qquad (2)
```

distinct fixed inputs are sensitive across this short family. Each input is counted once even if many neighbors use it.

### Deleting gates without charging a shared wire twice

Take an arbitrary valid implementation on $`U,Z_2`$ of size $s$. In its DAG mark as frozen all input bits fixed by $`\Phi`$, all constants and all gates with only frozen predecessors, inductively. Call a gate a boundary gate when it has both a frozen and an unfrozen predecessor. Each frozen gate becomes constant, and each boundary gate is an AND or OR with a constant and reduces to a wire or a constant. Delete all such gates once, preserving outputs and all sharing by substitutions. This leaves a valid implementation on the entire source promise. For the joint model the substituted cuts are still nested on the source cube and the reached decision is unchanged there.

Consider the undirected components made from frozen nodes and boundary gates with just the wires from frozen predecessors to these gates. Use a single node per raw input, identifying any repeated occurrences. In a component with $f$ frozen inputs, $g$ gates and $b$ boundary gates, connectivity needs at least $f+g-1$ wires, where constants can be ignored in that lower count. There are at most $2g-b$ wires since a boundary gate has only one frozen predecessor. Thus $`g\ge f-1+b`$. Whenever $`b\ge1`$ all counted inputs in this component are paid for by **distinct deleted gates**.

A component with no boundary has no route to an output outside itself. If it contains a counted input, some output in it must change on the corresponding sensitive pair. In an ordinary circuit this is impossible since the sole output is nonconstant even on the face. For a joint DAG, at most $2L+1$ such components can contain counted inputs, irrespective of $m$.

* Nonconstant cut outputs in different such components would be nonconstant nested functions of disjoint sets of raw inputs. Setting the smaller function to one and the larger to zero independently contradicts nesting on the whole cube. Thus at most one component can account for any changing cut.
* For each of the at most $2L$ test negatives, if no cut changes on a sensitive pair, both endpoints use the same decision, namely the one at that negative's rank. That particular wire must change. All such pairs from this negative use just the same wire, accounting for at most one more boundary-free component.

Consequently $`s\ge s_H+F`$ in the ordinary model and $`s\ge s_H+F-2L-1`$ in the joint model. Subtraction of the fixed-label upper cost proves (1), with the stronger difference $4n-L+6$ for ordinary circuits. Since $`n\ge L=\Theta(P)`$ both differences are linear. No decomposition into separately optimized ranks is used.

For the optional exclusion by the older [uniqueness filter](https://github.com/amcnamara/research-complexity/blob/79d997fc471f24135a695d148b0d44f9291dbf96/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-escape/bob.md#the-producer-of-the-single-negation), the same linear difference follows with an additive constant adjustment. In every test word restrict one unused edge at an interior path site to its prescribed zero at both ends. All stars remain nonempty and the copied word is still below it. The witness lifted from the empty source star has slope one on the path. Toggling the fixed unused slope gives two genuine nonidle labels at that site, both surviving the filter. Ignore the two endpoints in the sensitivity count, losing at most 32 inputs. All other additions still have their row completions by setting this unused edge to zero. For the upper use the same computation. No uniqueness condition is used in (1).

## At the literal cap

The only lower inputs are exactly the three in [the uniform review](https://github.com/amcnamara/research-complexity/blob/a5152c21b5bcc4cd3d59f9aecc257d41ff818359/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md#inputs-to-the-implication), used as follows.

1. The [simultaneous induced packing](https://github.com/amcnamara/research-complexity/blob/ded5c640b9b81e1f0e050a75ca735938c3a088cb/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-remote/layout.md#fixed-choices-and-sizes) gives one bounded-degree simple skeleton at every large order $N$ with disjoint induced $t$-vertex expanders covering a fixed positive fraction for each integer $`\lceil\log_2 N\rceil\le t\le N`$. All constants are fixed.
2. The [full Index lift](https://github.com/amcnamara/research-complexity/blob/ded5c640b9b81e1f0e050a75ca735938c3a088cb/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-remote/layout.md#preserve-the-simultaneous-estimate) at $`q=2^{32784}`$ sends a full-product size $s$ rectangle DAG to a rational polynomial calculus derivation of one of degree at most $`d=256\lceil\log_2(2s)\rceil`$. Count every physical node including sinks and allow overlap, enlargement and reuse.
3. The connected odd Tseitin degree premise at the same pin excludes that derivation on simple connected sources of order at least four if every inclusive middle-third cut has more than $3d$ crossing edges.

Use the [pinned packed test](https://github.com/amcnamara/research-complexity/blob/ded5c640b9b81e1f0e050a75ca735938c3a088cb/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-remote/price.md#where-the-improved-coefficient-is-lost) at $`t=\lceil C\ell\rceil`$ with the **original** constant satisfying $`\kappa C\gt11`$. It retains $`\Theta(P/\ell)`$ disjoint pieces. The saved-row comparison uses only $`U_H,B_\Pi`$ and forces size above $`P^8`$ when $`2^k`$ or $m$ is at most the number of pieces. By restriction the same holds on every union. The [common shifted unary construction](https://github.com/amcnamara/research-complexity/blob/17a9fb58ded087884bb27097a467809a4fcc1828/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/bands.md#the-shift-by-a-whole-interval) on those source parts gives $`J_m=o(P^8)`$ with $`m=1+\lfloor p/\lfloor c\ell\rfloor\rfloor`$ for sufficiently small fixed $`c\gt0`$. It uses the affine feasibility tests on the source projections. The [balanced selector](https://github.com/amcnamara/research-complexity/blob/17a9fb58ded087884bb27097a467809a4fcc1828/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/rank.md#select-one-decision) costs at most $6(m-1)$ further gates including at most $`\lceil\log_2 m\rceil`$ NOTs. The decision circuit and the joint DAG each need the preprocessing (2) of [the common map](tree.md#physical-costs) just once. All these costs fit the **literal** cap for every large order.

Thus for every $`Z\subseteq Y\subseteq V\cap R^{-1}(B_\Pi)`$, including $`Z_2,Z_T,Z_G`$,

```math
K_8(P;U,Y)=\ell-\log_2\ell+O(1),\qquad
\min\{m:J_m(U,Y)\le P^8\}=\Theta(P/\ell).
```

There is no size rescaling in this statement. In particular (1) gives an extra price for hidden labels without forcing a larger leading NOT budget.
