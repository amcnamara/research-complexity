# A fixed collection of switch tests can have maximal discrepancy

Keep [the order, rank and ceiling](paths.md#fixed-comparison). Give the circuit designer any one of the disjoint geometric schedules in [the two-chain bound](switches.md) at `6019a442661ab3bfafdf0c42a2b4e06ecddbceee`. The following information suffices in advance for each piece.

* Its vertex set, including the extra vertices of the occupied rank groups.
* Its switch vertices and the variable incidence at each.
* The number of high ports on its nonswitch vertices when active.

The nonswitch weight is constant on the prescribed active settings. In particular a parameter equation contributes the same number of ports for either right side. All internal translations preserve the weight. No switch setting, parameter choice, permutation, chosen row or translation is supplied. Then a single scalar with all thresholds in $`O(P^3)`$ monotone gates has

```math
 H=\Theta(P/\ell),\qquad F=F_0,\qquad \Delta_q=1\quad(0\le q\lt T) .
```

In fact the change event is one on every moving trial, zero on every fixed trial. This includes arbitrary changes of the wiring and spaces preserving the displayed information and the projection property below. The construction therefore obstructs deducing the needed discrepancy estimate from joint gate cost and height on a **preselected** schedule. It does not evade every placement chosen after seeing the scalar.

## One flag on a piece

Use the forced projection of [the simultaneous escape](../l3-observation-height/escape.md#checking-every-installation-in-the-stated-family) at `3a60baa0cb214d27c2014763f1ae555378cd8f70`. At the designated nonswitch weight, take the binary affine hull of each nonswitch list, keeping contradiction for an empty list. Require all these constraints using one address variable per edge incident with the piece. Omit every switch vertex. Project the solution set to just the designated variable incidences of the switches.

If the projection is a singleton, return the conjunction, over switch vertices, of the OR of local ports with that required bit on the variable incidence. For empty or nonsingleton projection return zero. Below the designated weight return zero and above it return one. This is monotone on the full cube. At equal weight comparable inputs must coincide on all nonswitch ports, and the remaining expression is positive in the switch ports.

On the installed settings the nonswitch lists are affine and all constraints carrying the active equations occur inside the piece. With switch leaves free the variable bits, in untranslated coordinates, satisfy

```math
 y+\sum_i z_i e_i \in U .
```

The copying trees transmit them to the parameter equations. Independence of the $e_i$ modulo $U$ gives at most one possible vector. Conversely any such vector has an extension by the definition of $U$. The other incidences of a switch leaf do not carry active variables and are irrelevant to this projection. Translation permutes the two values of each designated bit and preserves uniqueness. On the moving coset the forced bits before translation are precisely the indicator of $S$. The conjunction passes with $S$ and fails on deleting $i\in S$. On $U$ they are all zero and both settings pass. This uses only these installed words for correctness of the flag. It need not be a global separator.

At weight $w$ supply the opposite of each nonswitch input by the threshold at $w$ on the other nonswitch inputs. Using unary counting separately per omitted input costs $`O(n^3)`$ at $n$ vertices. With both signs, form all local affine equations and use binary elimination with both polarities to test consistency and the projection. For example row reduce with $O(n)$ rows, variables and pivot stages, retaining a solution and the homogeneous free-variable coefficients. A projected coordinate is forced just when all its free coefficients vanish. The cost is $`O(n^3)`$. Select the allowed ports and conjoin, then AND with the weight lower bound and OR with the strict upper threshold. This is one physical monotone circuit. The input substitutes for opposite signs are used only on the equality slice.

## One scalar for all the tests

Add these flags with unit weights and add the integer part of the rank in **unoccupied** groups divided by $`\lceil\ell\rceil`$. Deleting the switch changes no other term, giving the asserted discrepancies even with the random translations in both experiments. There are $O(\ell)$ pieces, and the unoccupied rank runs to $`T=\Theta(P)`$. Hence there are $`O(P/\ell)`$ values. Releasing padding on unoccupied groups while keeping all occupied groups at top supplies the matching number on one positive chain.

Take $\gamma$ sufficiently small as in the two-chain bound. There is a crossing edge with both ends in unoccupied groups because fewer than half of all crossing incidences are occupied. Use a negative with opposite pins on this edge and a positive with both pinned zero. Keep the remaining pins identical, releasing them one at a time. Both signs are as in [the conflict test](paths.md#one-common-rank-interval). The positive is nested, all ranks through $D-2$ occur, all occupied words agree and the unoccupied rank agrees at each step. Thus $F=F_0$ even with optional rank postprocessing.

The cubic costs sum to $`O(P^3)`$ by disjointness. All unary thresholds of the unoccupied rank, addition and final scalar thresholds fit in another $`O(P^2)`$ gates. For $A=B$ the [grid decoder price](../l3-grid-order/scalar.md#pay-for-the-supplied-code) gives $`O(P^7)=o(P^8)`$ in total. A decoder can also use the original seven-rank decision directly. There is no claim of a saving.

[fixed.py](fixed.py) checks 549,920 cube edges, 4,680 translated settings and 626 paired moving and fixed trials in the independent endpoint model. The known nonswitch projection there is just the list of forced left bits. These finite checks do not certify the linear systems of the host installation.
