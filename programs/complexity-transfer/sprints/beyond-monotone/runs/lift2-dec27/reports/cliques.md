# Dense small sets can have cheap one-NOT separators

**Supervisor calculation, 27 December 2026.** In the [total addition experiment](https://github.com/amcnamara/research-complexity/blob/218a4d248726c84ef68d0cecc3b9065e6e5134fc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-total-edits/upper.md), the largest edge excess of a small set gives an upper bound on the log cost. It need not give a matching lower bound, even on four-regular expanders with one public charge. The same order of excess is compatible with polynomial and superpolynomial size under the assumptions below.

Use a simple four-regular base graph $F$ on $n$ vertices. Replace each vertex by a copy of $`K_4`$, assigning its four incident edges bijectively to the four sites. Denote the resulting simple four-regular graph by $G$, with $`v=4n`$ and $`P=16v`$ ports. The charge on a base vertex is the sum modulo two of the four site charges. In particular a singleton charge upstairs gives a singleton downstairs. Keep the odd total, the full downward Bob closure and all coherent Alice words with at most $b$ extra ports **in total**. Answers outside these sets are free. Use the [two-address convention](../../../CONTROL.md) with both cells independent. Write $`C_k(F,b)`$ for minimum exact size at most $k$ NOTs, including input complements, producers and all binary AND and OR gates once each, with free inputs, constants, wires, depth and fan-out.

## Two monotone maps

For every integer $`b\ge0`$ and every $`k\ge0`$,

```math
\begin{aligned}
C_k(G,b)&\le C_k(F,4b)+4080n,\\[0pt]
C_k(F,b)&\le C_k(G,4b)+42n .
\end{aligned}
```

**Folding.** Given an input on $G$, enable an exterior tuple at a base vertex if the four local rows can realize that tuple with consistent addresses on all six internal edges. Take the disjunction over 64 internal assignments, each a conjunction of four port bits. This costs at most $`16(64\cdot3+63)=4080`$ binary gates per clique.

A coherent assignment projects to one downstairs. If its four local rows have $`1+d_i`$ enabled tuples, let $`d=\sum_i d_i`$. At most $`\min(16,\prod_i(1+d_i))`$ exterior tuples are possible. This is at most $`1+4d`$, using $`2^d`$ for $`0\le d\le3`$ and the cap 16 for $`d\ge4`$. Summing over cliques gives the first edit budget. On a negative take the witnessing Bob tables on the exterior edges only. For any surviving exterior tuple sum the four valid local equations of its chosen filling. Each internal table entry occurs twice with the same address, so the tuple satisfies the base equation. The fillings can differ across tuples because the exterior witness is fixed.

**Lifting.** Number the sites from zero to three. For a base tuple $t$, use $`t_i`$ on exterior edge $i$ and on spoke $`0i`$ for $`i=1,2,3`$. Set the three edges among noncentral sites to address zero. Use $`t_0`$ on the remaining exterior edge. Enable the union of the resulting local tuples over all present base ports. The center is a permutation of the base ports. Each of the other sites uses two ORs on eight ports, with all its other tuples zero. This costs $`3\cdot2\cdot7=42`$ gates. Coherence lifts, and each additional base port adds at most four tuples.

Given Bob's base tables $`B_i`$, keep them on the exterior. On spoke $`0i`$ use $`B_i(a)+c_i`$ modulo two at each address $a$, where $`c_i`$ is the charge of site $i$. Use zero tables on the remaining edges. Every lifted tuple at site $`i\ne0`$ satisfies its required parity. At the center the base equation and the three offsets leave exactly $`c_0`$. All subsets of a column therefore lift to negative words. Both maps are positive wirings with the stated binary costs. Neither pays a new NOT. This is a comparison for arbitrary redesign.

**Expansion.** Suppose the base has edge expansion at least $`\alpha\gt0`$. In a set of at most $`2n`$ sites let $f$ cliques be full and $p$ be partial. The boundary $B$ is at least $`3p`$ internally. Since $`f\le n/2`$, at least $`\alpha f-4p`$ edges leave full cliques for empty ones. Hence $`f\le7B/(3\alpha)`$ and the set size is at most $`4f+3p\le(28/(3\alpha)+1)B`$.

## Consequence for the edit parameter

Let $`D_H(b)=\max_{\lvert S\rvert\le b}(e_H(S)-\lvert S\rvert)`$, with $`e_H(S)`$ the number of induced edges. In **every** such replacement graph,

```math
2\lfloor b/4\rfloor\le D_G(b)\le b\qquad (1\le b\le v).
```

Take whole cliques for the lower estimate and count degrees for the upper estimate. Set $`b=\lfloor(\log_2 n)^2\rfloor`$.

* **Easy family.** Take the sparse base below. Then $`D_F(4b)=O(\log n)`$. By [ESCAPE's upper argument](https://github.com/amcnamara/research-complexity/blob/218a4d248726c84ef68d0cecc3b9065e6e5134fc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-total-edits/upper.md), $`C_1(F,4b)\le n^{O(1)}2^{O(D_F(4b))}`$, so folding gives $`C_1(G,b)\le v^{O(1)}`$. This uses the local upper argument as a premise. It needs no external lifting result.
* **Hard family.** Take [ESCAPE's fixed hard base](https://github.com/amcnamara/research-complexity/blob/c5d61e035bfa5644245f6269606ac4d99f25faf2/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-total-edits/lower.md#one-graph-chosen-before-the-budget) with singleton charge. Conditional on its sparse matching separation and expanding core premises, the second inequality with $`\lfloor b/4\rfloor`$ in place of $b$ gives $`C_1(G,b)\ge 2^{\Omega(b)}-42n=2^{\Omega(b)}`$. The upper bound follows also from $`D_G(b)\le b`$.

The two families can use the same lower expansion constant, graph orders, port counts and budgets. On both, $`D_G(b)=\Theta(b)`$. The easy family alone rules out a universal positive linear lower exponent in this parameter under the local upper argument. The hard comparison shows why discarding all short cycles as harmless would also need justification. A useful upper test is to minimize the estimate over available bounded-size contractions with a proved edit cost.

**Overlap with simultaneous work.** [HOST's ternary comparison](https://github.com/amcnamara/research-complexity/blob/a3fb60633e35d62abe007938a50fd8395cd0c8be/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-product/dense.md) also folds a four-clique for a different product gadget. The extra issue here is to bound additions in both directions with every vertex replaced. [ESCAPE's simultaneous sparse estimate](https://github.com/amcnamara/research-complexity/blob/10250e6b99b46f114bc4bf30da705db28543be7b/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-total-edits/sparse.md) extends the contrast. For # Dense small sets can have cheap one-NOT separators

**Supervisor calculation, 27 December 2026.** In the [total addition experiment](https://github.com/amcnamara/research-complexity/blob/218a4d248726c84ef68d0cecc3b9065e6e5134fc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-total-edits/upper.md), the largest edge excess of a small set gives an upper bound on the log cost. It need not give a matching lower bound, even on four-regular expanders with one public charge. The same order of excess is compatible with polynomial and superpolynomial size under the assumptions below.

Use a simple four-regular base graph $F$ on $n$ vertices. Replace each vertex by a copy of $`K_4`$, assigning its four incident edges bijectively to the four sites. Denote the resulting simple four-regular graph by $G$, with $`v=4n`$ and $`P=16v`$ ports. The charge on a base vertex is the sum modulo two of the four site charges. In particular a singleton charge upstairs gives a singleton downstairs. Keep the odd total, the full downward Bob closure and all coherent Alice words with at most $b$ extra ports **in total**. Answers outside these sets are free. Use the [two-address convention](../../../CONTROL.md) with both cells independent. Write $`C_k(F,b)`$ for minimum exact size at most $k$ NOTs, including input complements, producers and all binary AND and OR gates once each, with free inputs, constants, wires, depth and fan-out.

## Two monotone maps

For every integer $`b\ge0`$ and every $`k\ge0`$,

```math
\begin{aligned}
C_k(G,b)&\le C_k(F,4b)+4080n,\\[0pt]
C_k(F,b)&\le C_k(G,4b)+42n .
\end{aligned}
```

**Folding.** Given an input on $G$, enable an exterior tuple at a base vertex if the four local rows can realize that tuple with consistent addresses on all six internal edges. Take the disjunction over 64 internal assignments, each a conjunction of four port bits. This costs at most $`16(64\cdot3+63)=4080`$ binary gates per clique.

A coherent assignment projects to one downstairs. If its four local rows have $`1+d_i`$ enabled tuples, let $`d=\sum_i d_i`$. At most $`\min(16,\prod_i(1+d_i))`$ exterior tuples are possible. This is at most $`1+4d`$, using $`2^d`$ for $`0\le d\le3`$ and the cap 16 for $`d\ge4`$. Summing over cliques gives the first edit budget. On a negative take the witnessing Bob tables on the exterior edges only. For any surviving exterior tuple sum the four valid local equations of its chosen filling. Each internal table entry occurs twice with the same address, so the tuple satisfies the base equation. The fillings can differ across tuples because the exterior witness is fixed.

**Lifting.** Number the sites from zero to three. For a base tuple $t$, use $`t_i`$ on exterior edge $i$ and on spoke $`0i`$ for $`i=1,2,3`$. Set the three edges among noncentral sites to address zero. Use $`t_0`$ on the remaining exterior edge. Enable the union of the resulting local tuples over all present base ports. The center is a permutation of the base ports. Each of the other sites uses two ORs on eight ports, with all its other tuples zero. This costs $`3\cdot2\cdot7=42`$ gates. Coherence lifts, and each additional base port adds at most four tuples.

Given Bob's base tables $`B_i`$, keep them on the exterior. On spoke $`0i`$ use $`B_i(a)+c_i`$ modulo two at each address $a$, where $`c_i`$ is the charge of site $i$. Use zero tables on the remaining edges. Every lifted tuple at site $`i\ne0`$ satisfies its required parity. At the center the base equation and the three offsets leave exactly $`c_0`$. All subsets of a column therefore lift to negative words. Both maps are positive wirings with the stated binary costs. Neither pays a new NOT. This is a comparison for arbitrary redesign.

**Expansion.** Suppose the base has edge expansion at least $`\alpha\gt0`$. In a set of at most $`2n`$ sites let $f$ cliques be full and $p$ be partial. The boundary $B$ is at least $`3p`$ internally. Since $`f\le n/2`$, at least $`\alpha f-4p`$ edges leave full cliques for empty ones. Hence $`f\le7B/(3\alpha)`$ and the set size is at most $`4f+3p\le(28/(3\alpha)+1)B`$.

## Consequence for the edit parameter

Let $`D_H(b)=\max_{\lvert S\rvert\le b}(e_H(S)-\lvert S\rvert)`$, with $`e_H(S)`$ the number of induced edges. In **every** such replacement graph,

```math
2\lfloor b/4\rfloor\le D_G(b)\le b\qquad (1\le b\le v).
```

Take whole cliques for the lower estimate and count degrees for the upper estimate. Set $`b=\lfloor(\log_2 n)^2\rfloor`$.

* **Easy family.** Take the sparse base below. Then $`D_F(4b)=O(\log n)`$. By [ESCAPE's upper argument](https://github.com/amcnamara/research-complexity/blob/218a4d248726c84ef68d0cecc3b9065e6e5134fc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-total-edits/upper.md), $`C_1(F,4b)\le n^{O(1)}2^{O(D_F(4b))}`$, so folding gives $`C_1(G,b)\le v^{O(1)}`$. This uses the local upper argument as a premise. It needs no external lifting result.
* **Hard family.** Take [ESCAPE's fixed hard base](https://github.com/amcnamara/research-complexity/blob/c5d61e035bfa5644245f6269606ac4d99f25faf2/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-total-edits/lower.md#one-graph-chosen-before-the-budget) with singleton charge. Conditional on its sparse matching separation and expanding core premises, the second inequality with $`\lfloor b/4\rfloor`$ in place of $b$ gives $`C_1(G,b)\ge 2^{\Omega(b)}-42n=2^{\Omega(b)}`$. The upper bound follows also from $`D_G(b)\le b`$.

The two families can use the same lower expansion constant, graph orders, port counts and budgets. On both, $`D_G(b)=\Theta(b)`$. The easy family alone rules out a universal positive linear lower exponent in this parameter under the local upper argument. The hard comparison shows why discarding all short cycles as harmless would also need justification. A useful upper test is to minimize the estimate over available bounded-size contractions with a proved edit cost.

4b\le n`$, on its sparse base the folded upper log cost is # Dense small sets can have cheap one-NOT separators

**Supervisor calculation, 27 December 2026.** In the [total addition experiment](https://github.com/amcnamara/research-complexity/blob/218a4d248726c84ef68d0cecc3b9065e6e5134fc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-total-edits/upper.md), the largest edge excess of a small set gives an upper bound on the log cost. It need not give a matching lower bound, even on four-regular expanders with one public charge. The same order of excess is compatible with polynomial and superpolynomial size under the assumptions below.

Use a simple four-regular base graph $F$ on $n$ vertices. Replace each vertex by a copy of $`K_4`$, assigning its four incident edges bijectively to the four sites. Denote the resulting simple four-regular graph by $G$, with $`v=4n`$ and $`P=16v`$ ports. The charge on a base vertex is the sum modulo two of the four site charges. In particular a singleton charge upstairs gives a singleton downstairs. Keep the odd total, the full downward Bob closure and all coherent Alice words with at most $b$ extra ports **in total**. Answers outside these sets are free. Use the [two-address convention](../../../CONTROL.md) with both cells independent. Write $`C_k(F,b)`$ for minimum exact size at most $k$ NOTs, including input complements, producers and all binary AND and OR gates once each, with free inputs, constants, wires, depth and fan-out.

## Two monotone maps

For every integer $`b\ge0`$ and every $`k\ge0`$,

```math
\begin{aligned}
C_k(G,b)&\le C_k(F,4b)+4080n,\\[0pt]
C_k(F,b)&\le C_k(G,4b)+42n .
\end{aligned}
```

**Folding.** Given an input on $G$, enable an exterior tuple at a base vertex if the four local rows can realize that tuple with consistent addresses on all six internal edges. Take the disjunction over 64 internal assignments, each a conjunction of four port bits. This costs at most $`16(64\cdot3+63)=4080`$ binary gates per clique.

A coherent assignment projects to one downstairs. If its four local rows have $`1+d_i`$ enabled tuples, let $`d=\sum_i d_i`$. At most $`\min(16,\prod_i(1+d_i))`$ exterior tuples are possible. This is at most $`1+4d`$, using $`2^d`$ for $`0\le d\le3`$ and the cap 16 for $`d\ge4`$. Summing over cliques gives the first edit budget. On a negative take the witnessing Bob tables on the exterior edges only. For any surviving exterior tuple sum the four valid local equations of its chosen filling. Each internal table entry occurs twice with the same address, so the tuple satisfies the base equation. The fillings can differ across tuples because the exterior witness is fixed.

**Lifting.** Number the sites from zero to three. For a base tuple $t$, use $`t_i`$ on exterior edge $i$ and on spoke $`0i`$ for $`i=1,2,3`$. Set the three edges among noncentral sites to address zero. Use $`t_0`$ on the remaining exterior edge. Enable the union of the resulting local tuples over all present base ports. The center is a permutation of the base ports. Each of the other sites uses two ORs on eight ports, with all its other tuples zero. This costs $`3\cdot2\cdot7=42`$ gates. Coherence lifts, and each additional base port adds at most four tuples.

Given Bob's base tables $`B_i`$, keep them on the exterior. On spoke $`0i`$ use $`B_i(a)+c_i`$ modulo two at each address $a$, where $`c_i`$ is the charge of site $i$. Use zero tables on the remaining edges. Every lifted tuple at site $`i\ne0`$ satisfies its required parity. At the center the base equation and the three offsets leave exactly $`c_0`$. All subsets of a column therefore lift to negative words. Both maps are positive wirings with the stated binary costs. Neither pays a new NOT. This is a comparison for arbitrary redesign.

**Expansion.** Suppose the base has edge expansion at least $`\alpha\gt0`$. In a set of at most $`2n`$ sites let $f$ cliques be full and $p$ be partial. The boundary $B$ is at least $`3p`$ internally. Since $`f\le n/2`$, at least $`\alpha f-4p`$ edges leave full cliques for empty ones. Hence $`f\le7B/(3\alpha)`$ and the set size is at most $`4f+3p\le(28/(3\alpha)+1)B`$.

## Consequence for the edit parameter

Let $`D_H(b)=\max_{\lvert S\rvert\le b}(e_H(S)-\lvert S\rvert)`$, with $`e_H(S)`$ the number of induced edges. In **every** such replacement graph,

```math
2\lfloor b/4\rfloor\le D_G(b)\le b\qquad (1\le b\le v).
```

Take whole cliques for the lower estimate and count degrees for the upper estimate. Set $`b=\lfloor(\log_2 n)^2\rfloor`$.

* **Easy family.** Take the sparse base below. Then $`D_F(4b)=O(\log n)`$. By [ESCAPE's upper argument](https://github.com/amcnamara/research-complexity/blob/218a4d248726c84ef68d0cecc3b9065e6e5134fc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-total-edits/upper.md), $`C_1(F,4b)\le n^{O(1)}2^{O(D_F(4b))}`$, so folding gives $`C_1(G,b)\le v^{O(1)}`$. This uses the local upper argument as a premise. It needs no external lifting result.
* **Hard family.** Take [ESCAPE's fixed hard base](https://github.com/amcnamara/research-complexity/blob/c5d61e035bfa5644245f6269606ac4d99f25faf2/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-total-edits/lower.md#one-graph-chosen-before-the-budget) with singleton charge. Conditional on its sparse matching separation and expanding core premises, the second inequality with $`\lfloor b/4\rfloor`$ in place of $b$ gives $`C_1(G,b)\ge 2^{\Omega(b)}-42n=2^{\Omega(b)}`$. The upper bound follows also from $`D_G(b)\le b`$.

The two families can use the same lower expansion constant, graph orders, port counts and budgets. On both, $`D_G(b)=\Theta(b)`$. The easy family alone rules out a universal positive linear lower exponent in this parameter under the local upper argument. The hard comparison shows why discarding all short cycles as harmless would also need justification. A useful upper test is to minimize the estimate over available bounded-size contractions with a proved edit cost.

O(\log n+b/\log_2(n/(2b)))`$. Thus on one such replacement family the log cost is # Dense small sets can have cheap one-NOT separators

**Supervisor calculation, 27 December 2026.** In the [total addition experiment](https://github.com/amcnamara/research-complexity/blob/218a4d248726c84ef68d0cecc3b9065e6e5134fc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-total-edits/upper.md), the largest edge excess of a small set gives an upper bound on the log cost. It need not give a matching lower bound, even on four-regular expanders with one public charge. The same order of excess is compatible with polynomial and superpolynomial size under the assumptions below.

Use a simple four-regular base graph $F$ on $n$ vertices. Replace each vertex by a copy of $`K_4`$, assigning its four incident edges bijectively to the four sites. Denote the resulting simple four-regular graph by $G$, with $`v=4n`$ and $`P=16v`$ ports. The charge on a base vertex is the sum modulo two of the four site charges. In particular a singleton charge upstairs gives a singleton downstairs. Keep the odd total, the full downward Bob closure and all coherent Alice words with at most $b$ extra ports **in total**. Answers outside these sets are free. Use the [two-address convention](../../../CONTROL.md) with both cells independent. Write $`C_k(F,b)`$ for minimum exact size at most $k$ NOTs, including input complements, producers and all binary AND and OR gates once each, with free inputs, constants, wires, depth and fan-out.

## Two monotone maps

For every integer $`b\ge0`$ and every $`k\ge0`$,

```math
\begin{aligned}
C_k(G,b)&\le C_k(F,4b)+4080n,\\[0pt]
C_k(F,b)&\le C_k(G,4b)+42n .
\end{aligned}
```

**Folding.** Given an input on $G$, enable an exterior tuple at a base vertex if the four local rows can realize that tuple with consistent addresses on all six internal edges. Take the disjunction over 64 internal assignments, each a conjunction of four port bits. This costs at most $`16(64\cdot3+63)=4080`$ binary gates per clique.

A coherent assignment projects to one downstairs. If its four local rows have $`1+d_i`$ enabled tuples, let $`d=\sum_i d_i`$. At most $`\min(16,\prod_i(1+d_i))`$ exterior tuples are possible. This is at most $`1+4d`$, using $`2^d`$ for $`0\le d\le3`$ and the cap 16 for $`d\ge4`$. Summing over cliques gives the first edit budget. On a negative take the witnessing Bob tables on the exterior edges only. For any surviving exterior tuple sum the four valid local equations of its chosen filling. Each internal table entry occurs twice with the same address, so the tuple satisfies the base equation. The fillings can differ across tuples because the exterior witness is fixed.

**Lifting.** Number the sites from zero to three. For a base tuple $t$, use $`t_i`$ on exterior edge $i$ and on spoke $`0i`$ for $`i=1,2,3`$. Set the three edges among noncentral sites to address zero. Use $`t_0`$ on the remaining exterior edge. Enable the union of the resulting local tuples over all present base ports. The center is a permutation of the base ports. Each of the other sites uses two ORs on eight ports, with all its other tuples zero. This costs $`3\cdot2\cdot7=42`$ gates. Coherence lifts, and each additional base port adds at most four tuples.

Given Bob's base tables $`B_i`$, keep them on the exterior. On spoke $`0i`$ use $`B_i(a)+c_i`$ modulo two at each address $a$, where $`c_i`$ is the charge of site $i$. Use zero tables on the remaining edges. Every lifted tuple at site $`i\ne0`$ satisfies its required parity. At the center the base equation and the three offsets leave exactly $`c_0`$. All subsets of a column therefore lift to negative words. Both maps are positive wirings with the stated binary costs. Neither pays a new NOT. This is a comparison for arbitrary redesign.

**Expansion.** Suppose the base has edge expansion at least $`\alpha\gt0`$. In a set of at most $`2n`$ sites let $f$ cliques be full and $p$ be partial. The boundary $B$ is at least $`3p`$ internally. Since $`f\le n/2`$, at least $`\alpha f-4p`$ edges leave full cliques for empty ones. Hence $`f\le7B/(3\alpha)`$ and the set size is at most $`4f+3p\le(28/(3\alpha)+1)B`$.

## Consequence for the edit parameter

Let $`D_H(b)=\max_{\lvert S\rvert\le b}(e_H(S)-\lvert S\rvert)`$, with $`e_H(S)`$ the number of induced edges. In **every** such replacement graph,

```math
2\lfloor b/4\rfloor\le D_G(b)\le b\qquad (1\le b\le v).
```

Take whole cliques for the lower estimate and count degrees for the upper estimate. Set $`b=\lfloor(\log_2 n)^2\rfloor`$.

* **Easy family.** Take the sparse base below. Then $`D_F(4b)=O(\log n)`$. By [ESCAPE's upper argument](https://github.com/amcnamara/research-complexity/blob/218a4d248726c84ef68d0cecc3b9065e6e5134fc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-total-edits/upper.md), $`C_1(F,4b)\le n^{O(1)}2^{O(D_F(4b))}`$, so folding gives $`C_1(G,b)\le v^{O(1)}`$. This uses the local upper argument as a premise. It needs no external lifting result.
* **Hard family.** Take [ESCAPE's fixed hard base](https://github.com/amcnamara/research-complexity/blob/c5d61e035bfa5644245f6269606ac4d99f25faf2/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-total-edits/lower.md#one-graph-chosen-before-the-budget) with singleton charge. Conditional on its sparse matching separation and expanding core premises, the second inequality with $`\lfloor b/4\rfloor`$ in place of $b$ gives $`C_1(G,b)\ge 2^{\Omega(b)}-42n=2^{\Omega(b)}`$. The upper bound follows also from $`D_G(b)\le b`$.

The two families can use the same lower expansion constant, graph orders, port counts and budgets. On both, $`D_G(b)=\Theta(b)`$. The easy family alone rules out a universal positive linear lower exponent in this parameter under the local upper argument. The hard comparison shows why discarding all short cycles as harmless would also need justification. A useful upper test is to minimize the estimate over available bounded-size contractions with a proved edit cost.

o(b)`$ whenever # Dense small sets can have cheap one-NOT separators

**Supervisor calculation, 27 December 2026.** In the [total addition experiment](https://github.com/amcnamara/research-complexity/blob/218a4d248726c84ef68d0cecc3b9065e6e5134fc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-total-edits/upper.md), the largest edge excess of a small set gives an upper bound on the log cost. It need not give a matching lower bound, even on four-regular expanders with one public charge. The same order of excess is compatible with polynomial and superpolynomial size under the assumptions below.

Use a simple four-regular base graph $F$ on $n$ vertices. Replace each vertex by a copy of $`K_4`$, assigning its four incident edges bijectively to the four sites. Denote the resulting simple four-regular graph by $G$, with $`v=4n`$ and $`P=16v`$ ports. The charge on a base vertex is the sum modulo two of the four site charges. In particular a singleton charge upstairs gives a singleton downstairs. Keep the odd total, the full downward Bob closure and all coherent Alice words with at most $b$ extra ports **in total**. Answers outside these sets are free. Use the [two-address convention](../../../CONTROL.md) with both cells independent. Write $`C_k(F,b)`$ for minimum exact size at most $k$ NOTs, including input complements, producers and all binary AND and OR gates once each, with free inputs, constants, wires, depth and fan-out.

## Two monotone maps

For every integer $`b\ge0`$ and every $`k\ge0`$,

```math
\begin{aligned}
C_k(G,b)&\le C_k(F,4b)+4080n,\\[0pt]
C_k(F,b)&\le C_k(G,4b)+42n .
\end{aligned}
```

**Folding.** Given an input on $G$, enable an exterior tuple at a base vertex if the four local rows can realize that tuple with consistent addresses on all six internal edges. Take the disjunction over 64 internal assignments, each a conjunction of four port bits. This costs at most $`16(64\cdot3+63)=4080`$ binary gates per clique.

A coherent assignment projects to one downstairs. If its four local rows have $`1+d_i`$ enabled tuples, let $`d=\sum_i d_i`$. At most $`\min(16,\prod_i(1+d_i))`$ exterior tuples are possible. This is at most $`1+4d`$, using $`2^d`$ for $`0\le d\le3`$ and the cap 16 for $`d\ge4`$. Summing over cliques gives the first edit budget. On a negative take the witnessing Bob tables on the exterior edges only. For any surviving exterior tuple sum the four valid local equations of its chosen filling. Each internal table entry occurs twice with the same address, so the tuple satisfies the base equation. The fillings can differ across tuples because the exterior witness is fixed.

**Lifting.** Number the sites from zero to three. For a base tuple $t$, use $`t_i`$ on exterior edge $i$ and on spoke $`0i`$ for $`i=1,2,3`$. Set the three edges among noncentral sites to address zero. Use $`t_0`$ on the remaining exterior edge. Enable the union of the resulting local tuples over all present base ports. The center is a permutation of the base ports. Each of the other sites uses two ORs on eight ports, with all its other tuples zero. This costs $`3\cdot2\cdot7=42`$ gates. Coherence lifts, and each additional base port adds at most four tuples.

Given Bob's base tables $`B_i`$, keep them on the exterior. On spoke $`0i`$ use $`B_i(a)+c_i`$ modulo two at each address $a$, where $`c_i`$ is the charge of site $i$. Use zero tables on the remaining edges. Every lifted tuple at site $`i\ne0`$ satisfies its required parity. At the center the base equation and the three offsets leave exactly $`c_0`$. All subsets of a column therefore lift to negative words. Both maps are positive wirings with the stated binary costs. Neither pays a new NOT. This is a comparison for arbitrary redesign.

**Expansion.** Suppose the base has edge expansion at least $`\alpha\gt0`$. In a set of at most $`2n`$ sites let $f$ cliques be full and $p$ be partial. The boundary $B$ is at least $`3p`$ internally. Since $`f\le n/2`$, at least $`\alpha f-4p`$ edges leave full cliques for empty ones. Hence $`f\le7B/(3\alpha)`$ and the set size is at most $`4f+3p\le(28/(3\alpha)+1)B`$.

## Consequence for the edit parameter

Let $`D_H(b)=\max_{\lvert S\rvert\le b}(e_H(S)-\lvert S\rvert)`$, with $`e_H(S)`$ the number of induced edges. In **every** such replacement graph,

```math
2\lfloor b/4\rfloor\le D_G(b)\le b\qquad (1\le b\le v).
```

Take whole cliques for the lower estimate and count degrees for the upper estimate. Set $`b=\lfloor(\log_2 n)^2\rfloor`$.

* **Easy family.** Take the sparse base below. Then $`D_F(4b)=O(\log n)`$. By [ESCAPE's upper argument](https://github.com/amcnamara/research-complexity/blob/218a4d248726c84ef68d0cecc3b9065e6e5134fc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-total-edits/upper.md), $`C_1(F,4b)\le n^{O(1)}2^{O(D_F(4b))}`$, so folding gives $`C_1(G,b)\le v^{O(1)}`$. This uses the local upper argument as a premise. It needs no external lifting result.
* **Hard family.** Take [ESCAPE's fixed hard base](https://github.com/amcnamara/research-complexity/blob/c5d61e035bfa5644245f6269606ac4d99f25faf2/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-total-edits/lower.md#one-graph-chosen-before-the-budget) with singleton charge. Conditional on its sparse matching separation and expanding core premises, the second inequality with $`\lfloor b/4\rfloor`$ in place of $b$ gives $`C_1(G,b)\ge 2^{\Omega(b)}-42n=2^{\Omega(b)}`$. The upper bound follows also from $`D_G(b)\le b`$.

The two families can use the same lower expansion constant, graph orders, port counts and budgets. On both, $`D_G(b)=\Theta(b)`$. The easy family alone rules out a universal positive linear lower exponent in this parameter under the local upper argument. The hard comparison shows why discarding all short cycles as harmless would also need justification. A useful upper test is to minimize the estimate over available bounded-size contractions with a proved edit cost.

\log n=o(b)`$ and # Dense small sets can have cheap one-NOT separators

**Supervisor calculation, 27 December 2026.** In the [total addition experiment](https://github.com/amcnamara/research-complexity/blob/218a4d248726c84ef68d0cecc3b9065e6e5134fc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-total-edits/upper.md), the largest edge excess of a small set gives an upper bound on the log cost. It need not give a matching lower bound, even on four-regular expanders with one public charge. The same order of excess is compatible with polynomial and superpolynomial size under the assumptions below.

Use a simple four-regular base graph $F$ on $n$ vertices. Replace each vertex by a copy of $`K_4`$, assigning its four incident edges bijectively to the four sites. Denote the resulting simple four-regular graph by $G$, with $`v=4n`$ and $`P=16v`$ ports. The charge on a base vertex is the sum modulo two of the four site charges. In particular a singleton charge upstairs gives a singleton downstairs. Keep the odd total, the full downward Bob closure and all coherent Alice words with at most $b$ extra ports **in total**. Answers outside these sets are free. Use the [two-address convention](../../../CONTROL.md) with both cells independent. Write $`C_k(F,b)`$ for minimum exact size at most $k$ NOTs, including input complements, producers and all binary AND and OR gates once each, with free inputs, constants, wires, depth and fan-out.

## Two monotone maps

For every integer $`b\ge0`$ and every $`k\ge0`$,

```math
\begin{aligned}
C_k(G,b)&\le C_k(F,4b)+4080n,\\[0pt]
C_k(F,b)&\le C_k(G,4b)+42n .
\end{aligned}
```

**Folding.** Given an input on $G$, enable an exterior tuple at a base vertex if the four local rows can realize that tuple with consistent addresses on all six internal edges. Take the disjunction over 64 internal assignments, each a conjunction of four port bits. This costs at most $`16(64\cdot3+63)=4080`$ binary gates per clique.

A coherent assignment projects to one downstairs. If its four local rows have $`1+d_i`$ enabled tuples, let $`d=\sum_i d_i`$. At most $`\min(16,\prod_i(1+d_i))`$ exterior tuples are possible. This is at most $`1+4d`$, using $`2^d`$ for $`0\le d\le3`$ and the cap 16 for $`d\ge4`$. Summing over cliques gives the first edit budget. On a negative take the witnessing Bob tables on the exterior edges only. For any surviving exterior tuple sum the four valid local equations of its chosen filling. Each internal table entry occurs twice with the same address, so the tuple satisfies the base equation. The fillings can differ across tuples because the exterior witness is fixed.

**Lifting.** Number the sites from zero to three. For a base tuple $t$, use $`t_i`$ on exterior edge $i$ and on spoke $`0i`$ for $`i=1,2,3`$. Set the three edges among noncentral sites to address zero. Use $`t_0`$ on the remaining exterior edge. Enable the union of the resulting local tuples over all present base ports. The center is a permutation of the base ports. Each of the other sites uses two ORs on eight ports, with all its other tuples zero. This costs $`3\cdot2\cdot7=42`$ gates. Coherence lifts, and each additional base port adds at most four tuples.

Given Bob's base tables $`B_i`$, keep them on the exterior. On spoke $`0i`$ use $`B_i(a)+c_i`$ modulo two at each address $a$, where $`c_i`$ is the charge of site $i$. Use zero tables on the remaining edges. Every lifted tuple at site $`i\ne0`$ satisfies its required parity. At the center the base equation and the three offsets leave exactly $`c_0`$. All subsets of a column therefore lift to negative words. Both maps are positive wirings with the stated binary costs. Neither pays a new NOT. This is a comparison for arbitrary redesign.

**Expansion.** Suppose the base has edge expansion at least $`\alpha\gt0`$. In a set of at most $`2n`$ sites let $f$ cliques be full and $p$ be partial. The boundary $B$ is at least $`3p`$ internally. Since $`f\le n/2`$, at least $`\alpha f-4p`$ edges leave full cliques for empty ones. Hence $`f\le7B/(3\alpha)`$ and the set size is at most $`4f+3p\le(28/(3\alpha)+1)B`$.

## Consequence for the edit parameter

Let $`D_H(b)=\max_{\lvert S\rvert\le b}(e_H(S)-\lvert S\rvert)`$, with $`e_H(S)`$ the number of induced edges. In **every** such replacement graph,

```math
2\lfloor b/4\rfloor\le D_G(b)\le b\qquad (1\le b\le v).
```

Take whole cliques for the lower estimate and count degrees for the upper estimate. Set $`b=\lfloor(\log_2 n)^2\rfloor`$.

* **Easy family.** Take the sparse base below. Then $`D_F(4b)=O(\log n)`$. By [ESCAPE's upper argument](https://github.com/amcnamara/research-complexity/blob/218a4d248726c84ef68d0cecc3b9065e6e5134fc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-total-edits/upper.md), $`C_1(F,4b)\le n^{O(1)}2^{O(D_F(4b))}`$, so folding gives $`C_1(G,b)\le v^{O(1)}`$. This uses the local upper argument as a premise. It needs no external lifting result.
* **Hard family.** Take [ESCAPE's fixed hard base](https://github.com/amcnamara/research-complexity/blob/c5d61e035bfa5644245f6269606ac4d99f25faf2/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-total-edits/lower.md#one-graph-chosen-before-the-budget) with singleton charge. Conditional on its sparse matching separation and expanding core premises, the second inequality with $`\lfloor b/4\rfloor`$ in place of $b$ gives $`C_1(G,b)\ge 2^{\Omega(b)}-42n=2^{\Omega(b)}`$. The upper bound follows also from $`D_G(b)\le b`$.

The two families can use the same lower expansion constant, graph orders, port counts and budgets. On both, $`D_G(b)=\Theta(b)`$. The easy family alone rules out a universal positive linear lower exponent in this parameter under the local upper argument. The hard comparison shows why discarding all short cycles as harmless would also need justification. A useful upper test is to minimize the estimate over available bounded-size contractions with a proved edit cost.

b=o(n)`$, even though the small-set excess stays linear in $b$. The other family gives # Dense small sets can have cheap one-NOT separators

**Supervisor calculation, 27 December 2026.** In the [total addition experiment](https://github.com/amcnamara/research-complexity/blob/218a4d248726c84ef68d0cecc3b9065e6e5134fc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-total-edits/upper.md), the largest edge excess of a small set gives an upper bound on the log cost. It need not give a matching lower bound, even on four-regular expanders with one public charge. The same order of excess is compatible with polynomial and superpolynomial size under the assumptions below.

Use a simple four-regular base graph $F$ on $n$ vertices. Replace each vertex by a copy of $`K_4`$, assigning its four incident edges bijectively to the four sites. Denote the resulting simple four-regular graph by $G$, with $`v=4n`$ and $`P=16v`$ ports. The charge on a base vertex is the sum modulo two of the four site charges. In particular a singleton charge upstairs gives a singleton downstairs. Keep the odd total, the full downward Bob closure and all coherent Alice words with at most $b$ extra ports **in total**. Answers outside these sets are free. Use the [two-address convention](../../../CONTROL.md) with both cells independent. Write $`C_k(F,b)`$ for minimum exact size at most $k$ NOTs, including input complements, producers and all binary AND and OR gates once each, with free inputs, constants, wires, depth and fan-out.

## Two monotone maps

For every integer $`b\ge0`$ and every $`k\ge0`$,

```math
\begin{aligned}
C_k(G,b)&\le C_k(F,4b)+4080n,\\[0pt]
C_k(F,b)&\le C_k(G,4b)+42n .
\end{aligned}
```

**Folding.** Given an input on $G$, enable an exterior tuple at a base vertex if the four local rows can realize that tuple with consistent addresses on all six internal edges. Take the disjunction over 64 internal assignments, each a conjunction of four port bits. This costs at most $`16(64\cdot3+63)=4080`$ binary gates per clique.

A coherent assignment projects to one downstairs. If its four local rows have $`1+d_i`$ enabled tuples, let $`d=\sum_i d_i`$. At most $`\min(16,\prod_i(1+d_i))`$ exterior tuples are possible. This is at most $`1+4d`$, using $`2^d`$ for $`0\le d\le3`$ and the cap 16 for $`d\ge4`$. Summing over cliques gives the first edit budget. On a negative take the witnessing Bob tables on the exterior edges only. For any surviving exterior tuple sum the four valid local equations of its chosen filling. Each internal table entry occurs twice with the same address, so the tuple satisfies the base equation. The fillings can differ across tuples because the exterior witness is fixed.

**Lifting.** Number the sites from zero to three. For a base tuple $t$, use $`t_i`$ on exterior edge $i$ and on spoke $`0i`$ for $`i=1,2,3`$. Set the three edges among noncentral sites to address zero. Use $`t_0`$ on the remaining exterior edge. Enable the union of the resulting local tuples over all present base ports. The center is a permutation of the base ports. Each of the other sites uses two ORs on eight ports, with all its other tuples zero. This costs $`3\cdot2\cdot7=42`$ gates. Coherence lifts, and each additional base port adds at most four tuples.

Given Bob's base tables $`B_i`$, keep them on the exterior. On spoke $`0i`$ use $`B_i(a)+c_i`$ modulo two at each address $a$, where $`c_i`$ is the charge of site $i$. Use zero tables on the remaining edges. Every lifted tuple at site $`i\ne0`$ satisfies its required parity. At the center the base equation and the three offsets leave exactly $`c_0`$. All subsets of a column therefore lift to negative words. Both maps are positive wirings with the stated binary costs. Neither pays a new NOT. This is a comparison for arbitrary redesign.

**Expansion.** Suppose the base has edge expansion at least $`\alpha\gt0`$. In a set of at most $`2n`$ sites let $f$ cliques be full and $p$ be partial. The boundary $B$ is at least $`3p`$ internally. Since $`f\le n/2`$, at least $`\alpha f-4p`$ edges leave full cliques for empty ones. Hence $`f\le7B/(3\alpha)`$ and the set size is at most $`4f+3p\le(28/(3\alpha)+1)B`$.

## Consequence for the edit parameter

Let $`D_H(b)=\max_{\lvert S\rvert\le b}(e_H(S)-\lvert S\rvert)`$, with $`e_H(S)`$ the number of induced edges. In **every** such replacement graph,

```math
2\lfloor b/4\rfloor\le D_G(b)\le b\qquad (1\le b\le v).
```

Take whole cliques for the lower estimate and count degrees for the upper estimate. Set $`b=\lfloor(\log_2 n)^2\rfloor`$.

* **Easy family.** Take the sparse base below. Then $`D_F(4b)=O(\log n)`$. By [ESCAPE's upper argument](https://github.com/amcnamara/research-complexity/blob/218a4d248726c84ef68d0cecc3b9065e6e5134fc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-total-edits/upper.md), $`C_1(F,4b)\le n^{O(1)}2^{O(D_F(4b))}`$, so folding gives $`C_1(G,b)\le v^{O(1)}`$. This uses the local upper argument as a premise. It needs no external lifting result.
* **Hard family.** Take [ESCAPE's fixed hard base](https://github.com/amcnamara/research-complexity/blob/c5d61e035bfa5644245f6269606ac4d99f25faf2/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-total-edits/lower.md#one-graph-chosen-before-the-budget) with singleton charge. Conditional on its sparse matching separation and expanding core premises, the second inequality with $`\lfloor b/4\rfloor`$ in place of $b$ gives $`C_1(G,b)\ge 2^{\Omega(b)}-42n=2^{\Omega(b)}`$. The upper bound follows also from $`D_G(b)\le b`$.

The two families can use the same lower expansion constant, graph orders, port counts and budgets. On both, $`D_G(b)=\Theta(b)`$. The easy family alone rules out a universal positive linear lower exponent in this parameter under the local upper argument. The hard comparison shows why discarding all short cycles as harmless would also need justification. A useful upper test is to minimize the estimate over available bounded-size contractions with a proved edit cost.

\Omega(b)`$ in this range under the stated lower-bound assumptions. Count the sparse base observation once. The next argument gives a separate check at the displayed single scale without a spectral premise.

## A sparse base for the easy case

Here is an elementary existence check at the single scale needed above. Take two independent uniform undirected Hamilton cycles on $n$ labelled vertices. Count edges with multiplicity until simplicity is imposed. Put $`\ell=\log_2 n`$.

**Simplicity.** Given the first cycle, let $X$ count its edges in the second. For fixed $`j\le5`$ specified edges of the first cycle forming $p$ paths, contracting each path and choosing its direction gives probability

```math
\frac{2^p}{(n-1)(n-2)\cdots(n-j)}.
```

For $`j\ge1`$ all but $`O_j(n^{j-1})`$ of the $`\binom{n}{j}`$ choices are disjoint. Thus $`\mathbb E\binom{X}{j}\to 2^j/j!`$. Inclusion-exclusion through order five gives $`\liminf\Pr[X=0]\ge\sum_{j=0}^5(-2)^j/j!=1/15`$.

**Expansion.** A nonempty proper set of order $`s\le n/2`$ with $i$ runs in a cycle sends $`2i`$ edges across its cut. The count of such sets for a fixed cycle is

```math
\frac ni\binom{s-1}{i-1}\binom{n-s-1}{i-1}
=\frac{ni}{s(n-s)}\binom{s}{i}\binom{n-s}{i}.
```

Choose a run start and positive run and gap lengths, then divide by the number of starts. Set $`\lambda=1/100`$. At most $`2s(e^2 n/(\lambda^2s))^{\lambda s}`$ sets have $`i\le\lambda s`$, using $`\binom{m}{i}\le(em/i)^i`$ and monotonicity of the latter estimate in $`i\le m`$. Independence and $`\binom ns\ge(n/s)^s`$ bound the expected number with so few runs in both cycles by

```math
4s^2\left[(e^2/\lambda^2)^{2\lambda}(s/n)^{1-2\lambda}\right]^s.
```

The bracket is below $`0.64`$ throughout and tends to zero for each fixed $s$. The sum tends to zero by the summable geometric tail. With probability tending to one the union therefore has expansion at least $`2\lambda`$.

**Small sets.** Take $`1\le s\le4\ell^2`$, $`d=\lceil32\ell\rceil`$. A specified set of $`s+d`$ distinct internal edges labelled by their cycle has probability at most $`(4/n)^{s+d}`$ for large $n$. A cycle label demanding anything other than a union of paths is impossible on so few vertices. Otherwise use the same contraction count separately for the two cycles. There are at most $`s(s-1)`$ available labelled edges. The union bound over vertex and edge choices is at most

```math
\binom ns\binom{s(s-1)}{s+d}(4/n)^{s+d}
\le(4e^2)^s(4es/n)^d.
```

The base-two logarithm of the right side is at most $`(4\log_2(4e^2)-32+o(1))\ell^2`$. Summing over $s$ still gives a vanishing probability. Together with the positive simplicity probability this yields a simple expanding base for every sufficiently large $n$ with $`D_F(4b)\le d`$. This elementary estimate is included to isolate the premise used in the replacement argument. It claims no priority for sparse random graphs.

## Scope and replay

[Run the local checks](cliques.py) with `python3 -B cliques.py`. They check the shared-address and parity identities for 4,096 internal cases and 65,536 choices of base table, tuple and local charge, the lifting and folding behavior of all 65,535 nonempty port sets, and all 65,536 row-size profiles above a positive. The expansion, probability bounds, global implication and physical prices are hand arguments. The upper and lower arguments used here were pinned before the simultaneous sparse estimate appeared. The [hour-one review](2026-12-27-154842-hour-one.md) concerns earlier promises and gives no verdict here. The circuit obligation remains scoped to one NOT for the separation. Independent review and attribution of the replacement observation remain open.
