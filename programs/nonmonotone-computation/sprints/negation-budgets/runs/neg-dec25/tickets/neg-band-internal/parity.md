# A limit for distribution tests at any arity

On the [first control](arity.md) increasing the number of children overcomes the binary obstruction. Here even unlimited arity fails. The new example has a positive separator using one fresh parity computation on pairs of positive wires.

**Claim.** Put $`k=2^t`$ for $`t\ge2`$. There are sources on $`N=16k^2`$ ports with the fixed guard $`C_{t+2}`$, every input essential, one NOT, and linear gate count both before and after positive redesign. Every [proof by (1)](votes.md#the-distribution-test) using conjunctions of original tap tests to name the two sides of each state needs at least

```math
\frac12(32/31)^{k/8} \qquad (12)
```

distinct states. All taps of **both** original positive branches and the entire guard are allowed. Both values can be tested, and both sides can use different arbitrary conjunctions, without length restriction. Merges can use arbitrary real nonnegative weights, with unrestricted fan-in and sharing. The bound applies to the robust distribution rule. It does not claim this for a merge that exploits unspecified replies of a particular child circuit.

## A positive computation in two orders

Take $`G=(L\lor L')\land(P\lor Q)`$ where each child is $`C_{t+1}`$. Use one bottom OR in $Q$ for each of the $`2k^2`$ positions $`D_{rc}^a`$, one data port and one other port called its mate. Here $`r,c\in[k]`$, $`a\in\{0,1\}`$. Put the two ORs for a cell under the same bottom AND. The data port itself, without its mate, is used by the branches.

A pair of positive bits encodes a subset of $`\{0,1\}`$. A missing pair encodes the empty set and a double encodes both choices. To add two sets modulo two compute

```math
(u_0,u_1)\star(v_0,v_1)=
((u_0\land v_0)\lor(u_1\land v_1),\space
 (u_0\land v_1)\lor(u_1\land v_0)).
\qquad (13)
```

Each output records existence of a sum of that value. This representation is associative and commutative by the set interpretation. It costs six binary gates per merge. Use disjoint halves of a line when merging along it. Let $`b_1=1`$ and the other target column parities be zero.

* For $B$, first mask each data bit to $`G\lor D_{rc}^a`$. Compute the possible parities in each row by (13). Require that every row admits zero.
* For $A$, first mask each bit to $`G\land D_{rc}^a`$. Compute the possible parities in each column. Accept when some column admits $`1-b_c`$.

Thus $A$ vanishes at low words and $B$ is one at high words, giving $`A\le B`$. Use $`F=A\lor(B\land\neg G)`$. Compute $G$ once, share it with the masks and its single NOT, and use products and sums over line outputs only in the indicated final operations. The source costs $`N-1`$ guard gates, $`4k^2`$ masks, at most $`12k(k-1)`$ gates for (13), two final aggregations of $`k-1`$ gates, one NOT and two selector gates.

For the positive separator $J$, compute whether the **unmasked** cells admit an even total. If $`x\in U`$, choose an even orientation in every row. Together these give an even total. If $`y\in V`$, every complete choice has column parities $`b_c`$ and hence odd total. With no complete choice $J$ also vanishes. This covers all words including doubles. Thus $`A\lor(B\land J)`$ suffices, proving global monotonicity and positive size $`O(N)`$. At most $`6(k^2-1)`$ new gates compute $J$. Alternatively one may recompute the row circuit with the guard masks removed. Its row success tests already give a separator by this same parity argument. Both constructions introduce gates evaluated outside the original masked computations.

**Essentiality.** A data port is pivotal by forcing $`L=L'=0`$ and using a complete single choice of even parity per row containing that port. Removing it empties a cell. To expose another port, use a minimal one of the guard through it, following the given port at ORs on its path. Inside $Q$ fill selected bottom ORs using mates only, so all data ports are initially zero. If the given port is outside $Q$ then use $P$ where possible, or the required path through the other guard children. Add a single full column of data with the wrong parity, choosing a different column from the specified mate if the pivotal port is a mate. This leaves the guard pivotal. Indeed any bottom $`C_1`$ in $Q$ outside the minimal one still fails since only one of its two ORs can get a data bit. The distinguished mate has its data port off. With the pivotal port on the wrong column forces acceptance. With it off the guard is low and every row has a missing cell.

## A row and column slice

Set $P$ and every mate to one. On the left set $`L,L'`$ uniformly to zero and put an arbitrary bit matrix $x$ with even rows on the data ports, using exactly one present port per cell. On the right set $`L,L'`$ uniformly to one and use any matrix $y$ with column parities $b$, also with one port per cell. These words belong to $U$ and $V$ respectively.

On this slice each nonconstant original tap on the left is a predicate of one row. On the right it is a predicate of one column. The following stronger facts will be useful.

1. Under the uniform law of the applicable line with prescribed parity, **each value of a nonconstant tap has probability at most $`3/4`$**. A cell or a proper nonempty partial sum has balanced parity, by flipping one bit inside and one outside the subset. The only intermediate products in (13) test two such partial sums together. On a proper subline the two parities are independent fair bits. At the last merge they are individually fair with fixed joint parity, so a product is constant or has probability one half. The completed line outputs and all final aggregates are constant on the corresponding side.
2. Only data ports can separate a nonempty terminal. Every masked row computation is all ones on the right, and every masked column computation all zeros on the left. Every non-data guard tap is constant on each side and cannot decrease, since the mates are on. The frozen output gates are constant on each side as well.

If cofactor copies are separately charged, their identical tap values make no extra predicates. The NOT itself is never available as a positive tap.

## Eliminating states that inspect many lines

For each state count on the left the distinct rows touched by nonconstant tests in its label, and on the right the distinct columns so touched. A constant contradiction just makes the corresponding side empty. Call the state large if either count is at least $`k/8`$.

Select each row and column independently with probability $`1/8`$, obtaining sets $I,J'$ respectively. With probability at least $`1/2`$ both sets have size at most $`k/2`$, by Markov and the union bound. Whenever both bounds hold, fix all entries in the union of the selected lines to **common** values on the two sides. Use the uniform law subject to the prescribed parity on every selected line. The left rows and right columns left over are still independent within their own sides, each with a residual prescribed parity on its unfixed entries.

For fixed $`I,J'`$ of those sizes, the marginal on the selected rows consists of independent uniform even rows. Indeed after choosing the rows, each selected column has the same number $`2^{k-|I|-1}`$ of completions. The column marginal similarly consists of independent uniform columns with the target parities. In particular the common fixing is always possible.

For a state large on the left designate one nonconstant test in each of its touched rows. If the state survives with both sides nonempty, every designated test whose row is selected must pass. By the row marginal, for fixed sets this probability is at most $`(3/4)^a`$, where $a$ counts selected touched rows. Averaging over the independent selections, the probability of survival **and** the two size bounds is at most $`(1-1/32)^{k/8}`$. The column argument is identical. No independence between the two sides is needed. With fewer states than (12), some fixing obeys both size bounds and leaves no large state with both sides nonempty. We use that fixing below.

## Why a different coupling for each child suffices

On the remaining submatrix call a state viable when it has a common assignment on the union of its touched rows and columns that satisfies the two labels and the line parities there. Include the previously fixed entries in all tests and parities. There is no demand that this assignment extend to a **single** globally consistent matrix. It always extends separately to each side for a small state, since rows and columns outside its support are available. The root is viable. One may take its labels empty, since its sides are the full domains.

At a viable small state fix such an assignment, including the full touched lines even on the opposite side. There are more than $`3k/8`$ live lines on each shore. Take $`\mu`$ to be the uniform law on completions satisfying the remaining row parities and $`\nu`$ its column counterpart. These are measures on the two parent sides. At a terminal they preclude separation by any tap. Indeed a cell is either fixed in common or marginally fair on both sides, since every live line still has at least two entries. The other taps cannot separate by fact 2.

At a nonterminal (1) supplies a child with

```math
\mu(X_i)+\nu(Y_i)>1. \qquad (14)
```

It has both sides nonempty under the initial restriction and so is small. Let $D,E$ be its newly touched live rows and columns. Each is a proper subset of the live lines in its direction. Under $`\mu`$ the rectangle $`D\times E`$ is a uniform bit matrix, since a proper subset in any row is uniform under one parity constraint. Under $`\nu`$ the same holds by columns.

Couple the two laws to agree on that rectangle. First draw the rectangle and then complete the two sides conditionally. By (14) there is positive probability of satisfying both child labels. Take the newly touched rows from the left sample and the newly touched columns from the right sample. They agree on overlaps, as well as with all previously fixed entries. Retain just the child's required lines and the original common fixing. This witnesses viability of the child.

Thus a viable node can never be terminal and always has a viable child. This contradicts finiteness and acyclicity. In particular, a common coupling for **all** children would be an unjustified strengthening. The test picks a child from the marginals first. That order permits the smaller coupling and proves (12).

The failure survives unbounded use of source-gate conditions and weighted votes. A new test describing the parity across many rows at once can destroy the argument. Its value is inexpensive to compute on the paired positive inputs. This is the precise loss in restricting the names of intermediate domains.
