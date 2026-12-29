# A residual at exactly the cap, with each dense term tested on both signs

This realizes [the settled coefficient test](settled.md) on the **actual** remaining promise. It answers the [dense-residual question](https://github.com/amcnamara/research-complexity/blob/d65c08cbb186a606215b3d2d705ff61261698642/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-013129-hour-two.md) for one family of circuits. The transformation preserves the expensive layers by sharing coefficients. There is also a simpler way to solve this particular test by discarding the whole extra branch. Both observations matter.

## Scope

At the fixed graph, first-core singleton charge, full closures and physical convention of [the conversion](conversion.md), start with any raw residual $G$ of $u$ binary gates and $`k=\Theta(\ell)`$ NOTs. Take $`k+2\le\lceil\ell\rceil`$, $`u=o(P^8/L)`$, $`\ell=\log_2 P`$, $`L=\log_2\ell`$. The latter size restriction is sufficient and can be replaced by the signed test below.

We construct another raw residual with **exactly** $`P^8`$ gates and $k+2$ NOTs. It has $`\Theta(\ell)`$ consecutive layers, each of order $`P^8/\ell`$, with $`\Theta(P^7)`$ distinct changing inputs per layer and a common raw producer of order $`P^8/\ell`$ feeding them. Fixing any single final product term in these layers to either constant makes a required answer incorrect. Full ordinary replay costs $`\Omega(P^8 L)`$ gates. With settled coefficients, the new circuit together with the reviewed local pair gives **one full decision** with

```math
 H+3=\max(k+2,k_0)+3\ \text{NOTs},\qquad
 O\left(uL+P^8/\ell+P^7\ell L+P^{7/2}\right)=o(P^8)
```

physical gates. This demonstrates the receiver at literal saturation, without claiming the existence of an initial residual at either unbounded saving.

## Specify the mode and the incoming wires

Use the [short path](raw.md#a-maximal-negative-with-a-positive-release) with incompatible pins and the particular release star at the last vertex. Away from the path take just the zero star and one optional nonzero star at each selected vertex. The path lists, excluding the release, are as in the earlier calculation. Pin everything else exactly. Every completion is in $Z$. With release absent the path tables cover it. With release present a coherent row takes one along the path and zero elsewhere. Call the release bit $Y$.

Put $`N=\lfloor v/40\rfloor`$, $`q=\lfloor N/\ell\rfloor`$, $`A=N^7`$. Use disjoint sets of optional ports as follows.

* Seven arrays of length $N$ indexed by a coordinate and its value, and two more arrays of length $N$ for a list of products.
* Eight other arrays, of lengths $`q,N,\ldots,N`$.
* The $k$ enable bits $`a_1,\ldots,a_k`$.

There are $16N+q+k$ such off-path ports, and room at distinct vertices since the path is logarithmic. The mode bit $M$ checks exactly the fixed ports, leaving these and $Y$ free. For $l$ fixed ones and $r$ fixed zeros it costs $l+r-1$ binary gates and two NOTs including $`\neg M`$. AND the fixed ones with the complement of the OR of the fixed zeros. Both sets are nonempty, with $l+r=P-(16N+q+k+1)$.

On $M=0$ run $G$. On $M=1$ run the following test. At each position $j$ select between the two producers by two ANDs and one OR using $`M,\neg M`$. Route the one common NOT output $`s_j`$ to all downstream consumers of **both** computations. The first two NOTs are the mode controls, so $`s_j`$ is physical inversion number $j+2$. There is no duplication of the $k$ NOTs. By induction the selected branch receives its exact values.

## A large common producer and its reference

On the eight other arrays compute $F$ as an OR over all choices of one entry per array of the eightfold AND. This uses $8qA-1$ gates. Compute $F'$ independently as the AND of the eight array ORs, costing $q+7N-1$ gates. The values agree everywhere. The latter price can be increased by exactly one without an identity gate. Split the first array into two nonempty parts and distribute the conjunction of the other seven ORs across their two ORs. Charge this optional change by $`\varepsilon\in\{0,1\}`$. Form the list $`B_1,\ldots,B_{N^2}`$ of all products of one port from each of the two additional arrays in lexicographic order. Prepare all its nonempty prefix ORs too. These two steps cost $`2N^2-1`$ gates. Any one list bit can be isolated by enabling only its two ports in these arrays.

## Comparable adjacent layers

The first test producer is $`a_1`$. At each $`2\le j\le k`$ use one independent term count $`T_j`$ with $`A\le T_j\lt AN^2`$. Write $`T_j=b_j A+r_j`$, $`0\le r_j\lt A`$. Order the $A$ tuples of the first seven arrays lexicographically and number them from one. For tuple $p$ form $`D_{jp}`$ as the conjunction of its seven raw entries, $`a_j`$ and $`s_{j-1}`$. For $`j\ge3`$ include also $`s_{1+((p+j)\bmod(j-2))}`$. Form $`C_{jp}=D_{jp}\land F`$. All $A$ incoming wires depend on the previous NOT. These products use $`(9+[j\ge3])A`$ gates per layer. Prepare the prefix ORs of $`D_{jp}`$ in $A-1$ more gates.

Use the test producer

```math
 U_j=\bigvee_{p=1}^{A}\bigvee_{t=1}^{b_j+[p\le r_j]}(C_{jp}\land B_t).
```

Build the indicated region explicitly with $`2T_j-1`$ gates. Using hats for prefix ORs with index zero giving zero, independently form

```math
 V_j=F'\land\left(
 (\widehat D_{j,A}\land\widehat B_{b_j})\lor
 (\widehat D_{j,r_j}\land B_{b_j+1})\right)
```

for four gates. This reference gives $`V_j=U_j`$ for **every** supplied earlier history, even one made inconsistent by changing an earlier gate. For the last block when $`r_j=0`$ the second term contains zero. On the test branch return

```math
 \left(\bigvee_{j=2}^k (s_j\land V_j)\right)
 \lor\left(Y\land\bigwedge_{j=2}^k(s_j\lor V_j)\right).
```

The left alternative is zero and every disjunction on the right is one. This gives $Y$ in $4k-4$ gates. Use three more binary gates to select this answer or the old output of $G$ by the mode. This proves the residual property.

## No product term can simply be fixed

For a selected $j,p,t$ take $M=1$, $Y=0$, and enable just $`a_j`$. Thus every earlier $`s_i`$ is one. In the first seven arrays make just the designated tuple live by choosing one port in each. Make just $`B_t`$ live and choose one live entry per array for $F$. The chosen product is the only successful term of $`U_j`$ and $`V_j=1`$. Forcing that term to zero makes $`s_j=1`$ and the branch accepts a negative. The same construction isolates any chosen term of $F$ by choosing its eight entries, with the same error on removal.

For the other direction take $Y=1$ and a zero reference at the chosen layer, for example by setting all list entries $`B_t`$ to zero. Forcing the product to one makes $`s_j=0`$ there, so the answer fails. Every other layer still agrees with its own reference, whatever its supplied earlier history. To test a term of $F$ forced high, instead use a live tuple, a live first list entry, only $`a_2`$ enabled and all eight other arrays zero. Now $`V_2=0`$ but $`U_2=1`$, again rejecting a positive. These are tests of individual edits to the given circuit. Distributivity permits joint replacement of many gates, as the following price shows.

## Tune the exact starting price

The enlarged binary count is

```math
 \begin{aligned}
 u_*={}&u+(l+r-1)+(8qA-1)+(q+7N-1+\varepsilon)+(2N^2-1)\\[0pt]
       &+3k+(4k-4)+3\\[0pt]
       &+\sum_{j=2}^k\left((9+[j\ge3])A+(A-1)+4+(2T_j-1)\right).
 \end{aligned}
```

Add $k+2$ unary gates. Let $`C_0`$ denote the constant term of this total as an affine expression in $`\varepsilon,T_2,\ldots,T_k`$. Take $`\varepsilon`$ the parity of $`P^8-C_0`$ and divide $`(P^8-C_0-\varepsilon)/2`$ as equally as possible among the $k-1$ counts. Since $`C_0=o(P^8)`$ we have $`T_j=\Theta(P^8/\ell)`$ uniformly. This satisfies $`A\le T_j\lt AN^2`$ eventually, even for the fixed small fraction $N/P$. This is an asymptotic construction. At any finite order use the displayed range check as well. Now $`u_*+k+2=P^8`$ exactly.

## Physical price after sharing

Use [the full interval schedule](https://github.com/amcnamara/research-complexity/blob/be92ba0c94c3661a3eb96aabe6df069bacb40972/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-residual-cost/price.md) at $`H=\max(k+2,k_0)`$. Put $`d=\lceil\log_2(H+1)\rceil`$ and $`n_j=n(j+1,j+2)`$ using [the visit count](settled.md). The selected regions contain the $`2T_j-1`$ gates of $`U_j`$ alone. Every one has last ancestor $j+1$ and first NOT use $j+2$. The products $`C_{jp}`$ are outside. Each region has the $A$ singleton keys for those changing entrances. The coefficients are precisely the existing prefix ORs $`\widehat B_{b_j}`$ or $`\widehat B_{b_j+1}`$, all positive raw computations. Thus there are **zero** new table gates and $2A-1$ gates per read. The large $F$ remains a single physical producer.

Write $`Q_0`$ for the sum of temporary counts over all unselected binary gates, $`B_0`$ for the reviewed local binary gates retained after selector removal and $E$ for the interval controls, including the new NOTs. The exact comparison of sufficient layout prices is

```math
 \begin{aligned}
 S_{\rm ordinary}&=u_*+Q_0+B_0+E+2+\sum_{j=2}^k n_j(2T_j-1),\\[0pt]
 S_{\rm shared}&=u_*+Q_0+B_0+E+2\\[0pt]
 &\quad+\sum_{j=2}^k\left((1+n_j)(2A-1)-(2T_j-1)\right).
 \end{aligned}
```

For every finite instance require $`S_{\rm shared}\le P^8`$ as well as the starting price and NOT bounds. On the middle half of the positions $`n_j=\Theta(L)`$, giving the stated ordinary cost. On sharing, $`Q_0=O((u+kA+k)L)`$ because no raw table or gate of $F,F'$ has a NOT ancestor. The selected reads cost $O(kAL)$ and $`B_0+E=O(P^{7/2})`$. This proves the claimed asymptotic price. The final two gates compute $`F_-\lor(F_+\land G')`$ on the full closures with $G'$ the enlarged residual.

This is a **realizable dense test at all large orders** by taking the [reviewed full solution](https://github.com/amcnamara/research-complexity/blob/1f42985a23d9f3b842688c7f2759ab1c7040c197/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-windows/review.md) as the initial residual by restriction. Its size is $`O(P^6)`$ with at most $`\lceil\ell\rceil-17`$ NOTs, and one can use its selector or pad up to that bound. This diagnoses the scalable mechanism at a fixed saving. If the initial residual is supplied at $`k\le\ell-\theta L+O(1)`$ for $`\theta=1/2`$ or $1$ in the stated size range, the same construction transfers that coefficient at degree eight. The artificially large network is not a necessary form for a separator. One can omit the entire mode and use the old decision on $Z$ directly. No new unrestricted saving follows from installing the mode.

## Tests and interpretation

Run from the repository root.

```sh
python3 -B programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-changing-layers/saturation.py
```

[saturation.py](saturation.py) uses [the pinned replay dependency](conversion.md#check-the-conversion). The small circuit has two fixed mode ports, four shared NOT positions after the controls, the full seven- and eight-array products and 2,413 input settings. It compares the two layouts for each optional gate choice, including all interval controls. The charges fall from 807,206 to 800,234 and from 807,207 to 800,235, respectively, before local gates and final combination. In each original circuit all 2,220 specified single faults change the required answer on their own test input. The check compares values on both branches, with a toy old computation and an independently supplied positive rank table. It tests no graph construction.

The separate exact integer ledger sets $`P=2^\ell`$ for $`\ell`$ equal to 128, 256, 512 and 1,024. It uses $`u=P^6`$ and the two target values of $k$ with integer rounding. On each of the eight rows it checks that the initial price is exactly $`P^8`$, the ordinary price exceeds the cap and the shared price fits. It uses the lower visit estimate at $H=k+2$ for ordinary replay and the upper envelopes $`H\le\ell+1`$, $`m\le P+1`$, $`B_0\le P^4`$ for sharing. The visit formula is nondecreasing in $H$ at these fixed gate indices and the control price is nondecreasing in both length and rank range. The last two columns printed are the respective bounds divided by the cap, displayed only after the integer checks. These rows test conditional budgets. They assert no realized graph constants, choices of $`k_0`$ or residual decisions at the sample orders. The general construction and limits are hand arguments.
