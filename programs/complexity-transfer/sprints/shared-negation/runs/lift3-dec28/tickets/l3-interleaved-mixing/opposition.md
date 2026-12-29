# Shared unknowns and incompatible orders

Use [the simultaneous installation](installation.md). In each retained program keep $2r$ live inputs, with $`r=\Theta(n)`$ even and the same across programs, discarding the rest. Here $`n=\Theta(T/\ell)`$, $`T=\lceil\ell^4\rceil`$ and the equation budget is $O(nb)$ incidences for $`b=\lfloor\ell/L^4\rfloor`$. Write $`m=\Theta(P/\ell)`$ for the resulting number of tasks. All equations below are over the two-element field. Each data demand may be zero and may equal one exactly when its permission succeeds. The transmitted bit is $`\tau=1`$.

Count each row of an equation as a separate constraint. To permit deletion add a slack bit to its left side. Allow it either value for a deleted row and only zero for a present row. This implements **reinstatement by removing a tuple**. Reserve $O(n)$ such leaves in the program graph before routing. These are the optional permission leaves of [the rank budget](installation.md#both-signs-and-all-earlier-bounds). Their incidences go through the same occurrence network and can be assigned to any $O(n)$ chosen rows. For any additional rows one may also select a free bit or zero by a dimension-preserving switch. This gives all subsets, with comparability guaranteed for the assigned leaves. Each permission leaf acts on a single bit. Unused incidences there are pinned, so allowing one adds just the tuple supported on its used incidence. Every mask, including intermediate ones, stays inside the same decision. One can reverse a chain when the convention calls for increasing masks.

## Private and shared solutions

Use a vector $z$ of $2r$ **internal** coefficient bits per program, and data demands $x,y$ of length $r$ each. First take the two systems
```math
           z=(x,\tau\mathbf1),\qquad Hz=(\tau\mathbf1,y).
           \qquad (10)
```
Choose any invertible $H$ fixing $`\mathbf1`$ with invertible leading $r$ by $r$ block. Impose the incidence budget on a realization, which can use products of matrices by introducing intermediate variables. For instance take the product of a lower and an upper block unitriangular matrix with even sums on every off-diagonal row in each factor. Both cross blocks can be nonzero and the leading block is identity. An additional common invertible recoding of $z$ in both systems has no effect on feasibility. Permutations on either half and independent orders on all equation lists are allowed.

With **private** coefficient vectors the first system can use $x=0$ and the second $y=0$, regardless of the available data. With one vector the first $r$ output equations determine $x$ uniquely because the last $r$ input bits are fixed. The all-one solution therefore forces every demand to be one. A failed task makes the shared problem infeasible. This describes both signs even with all other programs held successful.

Each of the $4r$ rows shown in (10) is necessary for some mask when the other rows are kept. Dropping an equation tying $x$ or $y$ lets that demand be zero. Dropping a pin on a last input bit allows it to be flipped, after which the leading block still gives the unique first half. Some demand must change, since otherwise all outputs are fixed and invertibility forces the original input. Flipping a first-output pin changes the first half by invertibility of the leading block. For each deletion disable one changed demand, with all others available. The altered solution works and restoring the row makes the system infeasible. This assertion concerns the displayed constraints, with the linear maps implemented exactly.

For orders on the **same** demands use $`z_{\pi(i)}=x_{\pi(i)}`$ in one list and $`z_{\sigma(i)}=\tau`$ in another, now with $m$ demands across all programs. Here indices are local within each program and the local lists can be interleaved arbitrarily across programs. Hold the other list complete. Reinstatement along either list then requires exactly the initial segment of successes in its own order. This gives independent orders, including mutually reversed orders with disjoint proper initial halves, on the same data. A common invertible recoding can mix the coefficients arbitrarily within its incidence budget. A product of invertible binary transformations can use dense resulting rows even when represented sparsely. For example successive partial sums yield the invertible lower triangular matrix of ones on and below the diagonal using linear incidence. No choice of a separate satisfying assignment for each list can detect a failed permission.

## Many systems that pass separately

Here is a different interaction. Use $r$ internal coordinates, take $z=x$ and impose, for $`1\le j\le h`$,
```math
            H_jz+y=\tau\mathbf1,\qquad  h\le b .
            \qquad (11)
```
The $`H_j`$ may be arbitrary independent permutations, or more general linear maps subject to the incidence budget. For permutations, even $h=b$ fits. Even if only the row-to-variable matchings count, the number of ordered choices per layer across the programs is $`\exp(\Omega(m\log n))`$, by counting $r!$ in each program. Their **coefficients are shared across layers**. The count is of choices, without any assertion that they all give different functions.

Take identity and a single cycle of length $r$. Simultaneous feasibility requires $x$ invariant under the cycle, hence it is equivalent to availability of all first demands or all second demands. For the identity and cycle, each separate layer including $z=x$ passes when one first demand is missing and a single second demand is missing outside its two possible images. Indeed put a one in $x$ at the preimage of the missing second demand under that layer and take all other first bits zero. This works for both layers separately for $`r\ge3`$. Joint feasibility fails. In particular the AND of tests with private witnesses, even testing $z=x$ each time, can give the wrong answer.

With the identity present, additional layers may use identity plus a block matrix whose only nonzero block is the lower left $M$. They impose $`M x_{\rm first}=0`$ together with $`y=\mathbf1+x`$. All these maps are invertible. Arbitrary such rows of total permitted incidence are allowed. This includes common equations on many first demands and many degrees of freedom. The construction of [the one full decision](index.md) needs neither an equivalence to independent tasks nor selected solutions for each layer. It recovers the actual projected relations in both signs and enforces all rows together, also on mixtures of (10), (11), partial lists and other equations within the budget.

## Count the same gates across the choices

Fix that circuit, one actual NOT order from its construction, and the **union** of all active words of both residual signs for its region partition. Define $`D_*`$ by the same hard-interval rule as $D$ in [the lower test](grid.md), restricting both signs to this union. One can equally use the union of just the above installations. At the literal $`P^8`$ threshold, on all sufficiently large orders,
```math
                     m\le D_*\le O(P/\ell).
                     \qquad (12)
```
For the lower bound, the full (10) with all pins present gives the product required by the grid argument. On each task a top permits everything, a donor includes the coherent choices, and a covering column forbids demand one. The substitutions are positive even at the root since the optional stars are individually switched by raw permissions. The two propagation obstructions and the rank tests hold for every setting. For the upper bound apply the block separators of [the joint index](index.md#consequence-for-unrestricted-intervals) to the entire union at once. In fact the upper bound works with **either** sign restricted, allowing the choice of sign to depend on the interval. It works with the original $X,Y$ as the ambient sets, or even with $U,V$.

Here is a quantitative way to see repeated use of the pool. Let $`\mathcal I`$ be any finite nonempty collection of balanced two-list tests on the product instances. The grouping, the systems realizing the product and the orders can be chosen **after seeing the circuit**. Among others take every balanced bipartition of the tasks, grouping entire data regions, and arbitrary opposing orders within the two groups. Use one common partition into $`D_*+1`$ bins. For each test choose good donors as in the grid proof and choose either axis per bin for the charge. Take **all** ordinary gates through the actual NOTs that can be mixed for any test. This pays each physical gate once in a union of size at most $`C P\ell^2`$, with zero bypass term. The later computation is unrestricted.

For each gate $e$ and test $`\alpha`$, use the fraction $`q_{e\alpha}`$ of bins from [equation (4)](grid.md#any-physical-cut-and-the-union-of-gates). Equations (1) and (12) give $`\sum_e q_{e\alpha}\ge c m`$ for a fixed $`c\gt0`$ on every test. Gates with total fraction below $`cm|\mathcal I|/(2C P\ell^2)`$ together contribute at most half the required sum over all tests. Since a gate contributes at most $`|\mathcal I|`$, at least $cm/2$ **distinct** gates must each satisfy
```math
        \sum_{\alpha\in\mathcal I} q_{e\alpha}
           \ge \frac{cm|\mathcal I|}{2C P\ell^2}
           =\Omega\!\left(\frac{|\mathcal I|}{\ell^3}\right).
           \qquad (13)
```
These incidences count changing pure supplies to a mixed gate in a clamped prefix through the first split digit. Mere presence in a large syntactic cone would be a weaker conclusion. The donors may vary by test. The circuit receives no grouping and keeps the same NOT order. In particular even a polynomial family with $`|\mathcal I|m\gg P^8`$ can have this reuse. An unweighted sum over independently opposing cuts cannot be a physical gate lower bound. With a cut elsewhere the bypass terms of (2) remain necessary.

The parameter $T$ could instead be $`\lceil\ell^u\rceil`$ for any fixed $`u\gt2`$. The network consumes $`O_u(T/L^3)`$ vertices before routing, the demand tree uses $`O_u(P\ell/T)=o(P/\ell)`$ core vertices and $`\log n=\Theta_u(L)`$. All estimates persist. The gate exponent is independent of $u$ and $h$. The lower tests use the three original premises at each fixed polynomial degree, choosing the task constant for that degree. For each fixed degree greater than six the same comparison as (12) holds with its corresponding price and task constant. The active decision alone and the positive block witnesses fit every degree greater than four eventually. All these conclusions hold on any subsequence on which the hypotheses hold.

The construction rules out a compulsory extra factor, even one diverging arbitrarily slowly, on the tested union. For the full $D$ the [uncovered tails](index.md#consequence-for-unrestricted-intervals) remain. Active words might occur in a hard comparison with both sides unrestricted. Equation (12) does not bound that packing.
