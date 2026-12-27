# Initial values determine the bounded-degree family

**SOURCE · tape-dec27 · source.** Let $`n=2^p\ge8`$, $`N=2^n`$, $`d=n-p`$ and $`M=2^d=N/n`$. Use the [December order and Boolean gates](../tape-source-carry/changes.md) at `62f51111af668bba28de96e2ac912706b2d21ded`. The table consists of $M$ consecutive rows of $n$ bits each, with all lanes present. Index bits are numbered from the least significant. The $p$ low address bits specify the lane. The remaining $d$ bits specify the row.

Let $`V=\mathbb F_2^n`$. Write $`\mathcal R(d,k)`$ for the tables whose $n$ lanes are arbitrary multilinear binary polynomials of degree at most $k$ in those $d$ row bits. Put

```math
B(m,k)=\sum_{i=0}^k \binom mi,\qquad
|\mathcal R(d,k)|=2^{nB(d,k)} .
```

Binomial coefficients past the end are zero. For the cardinality, the monomials indexed by sets of size at most $k$ are independent as functions. Evaluating on indicator vectors of those same sets gives the inclusion matrix, triangular with ones on the diagonal in nondecreasing cardinality order. Choose the coefficients separately in each lane.

## An exact characterization

Consider any list $x$ of $`2^m`$ vectors, beginning at index zero. Its child for $`0\le h\lt m`$ is the list

```math
x^{(h)}(t)=x((2t+1)2^h)+x((2t+1)2^h-1),
\qquad 0\le t\lt 2^{m-h-1}.
\qquad (1)
```

These are the consecutive increments grouped by the number of trailing zeros in the **new** index. The supervisor proposed recursing on these lists. Keep the starting vector of every list, including the root, through depth $k$. A node with no remaining bits has a singleton list. Require that each list at depth $k$ be constant, allowing an arbitrary start there too.

**Claim.** This condition is equivalent to membership in $`\mathcal R(d,k)`$. The starts are independent coordinates on the family.

First consider a monomial of positive degree. At the two indices in (1) the high bits equal $t$. The low $`h+1`$ bits are fixed to two different patterns. A monomial using none of these low bits cancels. All other terms lose at least one variable on restriction. The constant also cancels. Iteration proves necessity.

Conversely, the initial vector and all children determine any list over $V$. Every positive index occurs exactly once in (1), so its value is determined from the previous one and one increment. This reconstruction applied from the leaves upward has no compatibility constraint between children. In particular, arbitrary starts and constant leaves give a unique table. The count of starts for depth zero is one. For depth $`k+1`$ the child dimensions are precisely $`0,\ldots,d-1`$, each once, giving

```math
1+\sum_{a=0}^{d-1}B(a,k)=B(d,k+1).
```

This follows by summing Pascal's recurrence. The tables satisfying the condition thus number $`2^{nB(d,k)}`$, proving equality by necessity. Omitting the starts of nonroot lists would give the wrong dimension even for $`k=1`$.

## Where these values occur in input order

Label a node by the set $T$ of original bit positions selected along its path, from low to high. The child in (1) deletes the low $`h+1`$ bits before recursing. Thus every set of at most $k$ positions labels exactly one node. Write $`m=0`$ for the root and $`m=1+\max T`$ otherwise. The entries of that node become determined at the successive rows

```math
i=\sum_{a\in T}2^a+2^m t,\qquad 0\le t\lt 2^{d-m}.
\qquad (2)
```

At the root this is ordinary row order. Passing to a child restricts the parent ordinal to $`(2u+1)2^h`$, adding just bit $`m+h`$ to $T$ and giving (2) for the child. This proves the assertion by induction.

Consequently the nodes incident on a row are the initial sets of its set bits, of sizes from zero through the smaller of its weight and $k$. A node receives its first value precisely when there are no set bits remaining above it. In particular a row of weight less than $k$ ends at a shorter initial list. At each point only the immediately preceding entry of a visited list can be needed to form the new difference. This is a statement about a common causal history for all rows, without supplying an address or any coefficients as input.

## Charging the original catalogue

The catalogue $Y$ counts binary AND, binary OR and unary NOT at cost one. Inputs, constant wires, choosing an output and fanout are free. Each fixed word in $`\mathcal R(d,k)`$ has a Boolean circuit of size at most

```math
(4n+1) B(d,k)+2np+2n\le7n B(d,k)
\qquad(k\ge1).
\qquad (3)
```

For each nonsingleton nonempty monomial take one AND with a previously available product. This costs at most $`B(d,k)`$ gates altogether. Wiring selects each lane's fixed subset sum with at most $`4B(d,k)`$ gates per lane, since an XOR costs at most four. A conjunction of $p$ literals for each lane costs at most $`2np`$ gates including NOTs. The last ANDs and ORs cost at most $`2n`$. Use $`B(d,k)\ge d+1\ge p+1`$ for the last inequality. In particular $`B(d,2)\le(d+1)^2\le n^2`$ gives the requested inclusion at $`S=2^{21}n^3`$.

The physical history claim only requires the actual inclusion $`\mathcal R(d,k)\subseteq Y`$. Equation (3) is a sufficient price. Conversely if $`H=(2\lfloor\log_2 S\rfloor+6)S+\lfloor\log_2 S\rfloor+2`$ and $`nB(d,k)\gt H`$, inclusion is impossible by [the full gate description count](../tape-source-orbit/orbit.md#all-thresholds-in-the-window) in the December window. This last test uses every word in the family, allowing a different circuit for each.

## First missing field power

A binary linear substitution on row bits cannot increase degree, by expansion and multilinear reduction. An invertible substitution preserves the degree of each lane, by applying its inverse. The [December source and transformed YES proof](../tape-source-orbit/orbit.md) at `1d7b9ceaeadb3200f067cf95050aed8131ea33c1` use the field $`\mathbb F_{2^n}`$ in a fixed binary basis. Write $`x=\iota(Au)`$ for the field argument obtained by padding the transformed row address. In characteristic two each $`x^{2^j}`$ is binary linear in $u$. Hence the degree of $`x^s`$ as a vector function is at most the binary weight of $s$. In particular **every cubic $P$**, after any binary row change, lies in the degree-two family. This covers the [cubic failure of the affine comparison](../tape-source-carry/scope.md#first-failure-for-the-polynomial-family).

For $`1\le t\le d`$, the power $`s=2^t-1`$ has binary degree exactly $t$ on every such injective row space. In the product $`\prod_{j=0}^{t-1}x^{2^j}`$ take the coefficient of any $t$ distinct input variables with respective direction vectors $`v_1,\ldots,v_t`$ in the field. All factors must choose different variables, so multilinear reduction leaves the coefficient

```math
\det \big(v_i^{\,2^j}\big)_{1\le i\le t,\ 0\le j\lt t}
```

because signs disappear. Singularity would give a nonzero polynomial $`\sum_j a_j X^{2^j}`$ vanishing on every $`v_i`$. By additivity it would vanish on all $`2^t`$ elements of their binary span, exceeding its degree. Thus some output lane has a nonzero coefficient of order $t$.

It follows that, for $`k\lt d`$, the first ordinary power exceeding the binary degree bound is $`X^{2^{k+1}-1}`$, in particular $`X^7`$ at $`k=2`$. Earlier exponents have weight at most $k$. This is an exact first failure of the history characterization for the bigger promise. It does not show that every sound history must exclude this word.

## Raising the degree through the full source

Let $`2^{21}n^3\le S\le N/(64n)`$, $`r=\lfloor S/(64n^2)\rfloor`$, $`g=\lfloor\log_2 r\rfloor`$, $`K=gr`$ and $`l=\lfloor\log_2 K\rfloor`$. The field polynomial degrees are strictly below $K$. We have $`r\ge 2^{15}n`$ and $`K\le S/(64n)\lt 2^d`$. Thus $`p\le l\lt d`$. The calculation above gives **maximum binary degree exactly $l$** on this source, attained by $`X^{2^l-1}`$.

For all sufficiently large lengths, asking for all of $`\mathcal R(d,l)`$ already contradicts catalogue soundness throughout this window.

* If $`2l\ge d`$, then $`nB(d,l)\ge N/2\gt H`$ by binomial symmetry and $`H\le3nS`$.
* If $`2l\lt d`$ and $`l\ge4p`$, then $`B(d,l)\ge\binom{2l}l\ge 4^l/(2l+1)\gt768 n^2 2^l`$ eventually, since $`2^l\ge n^4`$.
* In the remaining case $`p\le l\lt4p`$, eventually $`d/l\ge16`$. The product formula gives $`\binom dl\ge(d/l)^l\ge16^l\gt768 n^2 2^l`$.

In the last two cases use $`H\le3nS`$ and $`S\lt64n^2(r+1)\le128n^2K`$ to get $`H\lt nB(d,l)`$. The full December set imposes extra coefficient relations. Dropping all of them while retaining only the necessary binary degree would accept a NO even with unlimited time.

## Verification

[Initials.lean](Initials.lean) proves coverage of the actual odd-multiple indices, determination by the initial vector and all children for any additive commutative group, and the upper bound on the number of consistent tables. [Catalogue.lean](Catalogue.lean) proves the gate arithmetic, the quadratic specialization and the final entropy comparison from its combinatorial premise. All ten axiom reports used only `propext`, `Classical.choice` and `Quot.sound`. Degree reduction, monomial independence, the ordered incidence interpretation, field argument, asymptotic estimates and gate wiring are by hand.

Use Lean 4.19.0 and built mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` with the scratch directory and built libraries on `LEAN_PATH`. From scratch with the two files copied there, run

```sh
lean -j2 -t0 -DwarningAsError=true -o Initials.olean Initials.lean
lean -j2 -t0 -DwarningAsError=true -o Catalogue.olean Catalogue.lean
```
