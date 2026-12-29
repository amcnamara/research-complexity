# What free completion still has to cancel

There is a separate statement for the decision, without a common weight or any hypothesis on its rank. In the [selectable model](reduction.md#prints-and-admissible-choices) take **any** observation scheme with $`t=o(r)`$, including any physical redesign. Even the wire and product limits can be dropped for quadratic ternary responses. On the tree of the all-zero input take any two opposite sets of $`k=\lfloor r/3\rfloor`$ data sites. Use the maximum-mask restriction and all $`K\ge2^{k-4t}`$ diagonal labels it supplies. Use an arbitrary binary filling on that product. We only use the entries forced to be equality at $`Q=0`$.

Suppose the binary matrix is presented as a sum of $D$ binary rectangles, with addition modulo two. This includes **every** width-$D$ cut factorization. If $D$ is polynomial in the print length, exponentially many reached zeros in almost every row must have at least

```math
\Omega(r/\log r)
```

contributing rectangles. In fact, even if each contributing term is given a sign depending on the term and the row, the signs can be chosen to make the diagonal one but **cannot** make the signed sums small on all these zeros. A single collection of exceptional rows works for every such choice of signs with fixed column vectors. This conclusion is about the bit after cancellation. It does not assume the separator returns gate traces or any other labels.

## A general form for integer matrices

Use $`V(n,j)=\sum_{i=0}^{\min(n,j)}\binom ni`$. Let $`W_1,\ldots,W_b`$ be integer matrices on the label square, of rational ranks at most $`d_1,\ldots,d_b`$. Each has odd diagonal and is even on reached off-diagonal entries. No sign, magnitude or parity condition is imposed anywhere else. Choose powers $`p_i=3^{h_i}`$, and define

```math
F=V(k,4t)\prod_{i=1}^b\binom{d_i+p_i-1}{p_i-1}.
```

Given any integer $`J\ge1`$, all but at most $`JF`$ rows $x$ have **at least** $J$ different columns $`y\ne x`$ with

```math
Q(x,y)=0,\qquad
W_i(x,y)-W_i(x,x)\in p_i(2\mathbb Z+1)
\quad\text{for every }i .
\qquad (10)
```

In particular the same zeros require large differences for several lifts at once. For rational rank one may fix any rational column features of dimension $`d_i`$ and allow all row linear combinations giving integral entries and the required parities. The exceptional set can be taken uniformly over all such row choices when the column features are fixed. Indeed if more than $`JF`$ rows admit choices violating the conclusion, make those choices independently and fill the remaining rows with any admissible ones. This gives a single counterexample with the same rank bounds.

### Proof

Use a nonnegative integer $`a_i(x)`$ congruent to $`-1-W_i(x,x)`$ modulo $`p_i`$, large enough to make every $`a_i(x)+W_i(x,y)`$ nonnegative. Form the integer matrix

```math
C_i(x,y)=\binom{a_i(x)+W_i(x,y)}{p_i-1}.
```

As a polynomial in the $`d_i`$ rational column coordinates from a factorization of $`W_i`$, each row has degree at most $`p_i-1`$. Thus its rational rank is bounded by the displayed binomial factor in $F$, the number of monomials. All larger minors vanish as integers. Consequently the rank over $`\mathbb F_3`$ after reduction is at most the same number, even if a rational factorization had denominators divisible by three.

Modulo three the entry is one exactly for equal residues of $`W_i(x,y)`$ and $`W_i(x,x)`$, and zero otherwise. Indeed for $`n=p_i q+u`$ with $`0\le u\lt p_i`$, the coefficient of $`z^{p_i-1}`$ in

```math
(1+z)^n=(1+z^{p_i})^q(1+z)^u
```

over the ternary field is $`[u=p_i-1]`$. This is also `ternary` in [Layers.lean](../bit-reached-rank/Layers.lean) at `dfb324f053c5abc5e8a2c25ee075e914b1bb98f7`.

Multiply the reduced matrices entrywise with $`[Q=0]`$. This indicator has ternary rank at most $`V(k,4t)`$ by the degree bound and grouping multilinear row monomials. The product has rank at most $F$ by expanding the factorizations, and its diagonal is one. Its other nonzero entries are exactly the cells in (10), since even minus odd is odd and every $`p_i`$ is odd.

Take the rows with at most $J$ nonzeros including the diagonal. A basis selected from these rows has at most $F$ members. The union of their supports has size at most $`JF`$ and covers the diagonal positions of **all** the selected rows, since the other rows in their span vanish outside that union. This proves (10).

## Rectangles, signs and exceptional counts

Write a binary presentation as $`R(x,y)=\sum_{i=1}^D u_i(x)v_i(y)`$ in characteristic two. Regard these factors as zero-one integers and set

```math
W(x,y)=\sum_{i=1}^D \varepsilon_i(x)u_i(x)v_i(y),\qquad \varepsilon_i(x)\in\{-1,1\}.
```

Its rational rank is at most $D$. The diagonal has an odd number of contributing terms in every row. Assign opposite signs in pairs and give the unpaired term positive sign. Then $`W(x,x)=1`$. At cells supplied by (10) the signed value has absolute value at least $`p_1-1`$ for every such balancing, with the witnessing columns allowed to depend on it. At least that many terms therefore occur. Their ordinary count is even and they cancel in the binary sum. Signs can be chosen after the tree and the completion. More generally even the support of each left factor may change subject to the given column dictionary and the required parities.

For $`D\le r^C`$ with $`C\ge1`$ fixed, take the largest power of three at most $`k/(16(C+2)\log_2 r)`$. It exceeds a third of that quantity. In the single-lift bound,

```math
\log_2 F\le o(k)+(p_1-1)\log_2(D+p_1)\le k/8
```

eventually since $`4t=o(k)`$. With $`J=\lfloor2^{k/2}\rfloor`$ the exceptional count is at most $`2^{5k/8}`$ out of $`K\ge 2^{k-o(k)}`$. This proves the stated scale also for polynomial $D$ in $`N=\Theta(r\log r)`$. If instead $`\log_2 F=o(k)`$, as for polynomial widths and $`\sum_i p_i=o(r/\log r)`$, choose $`J=\lfloor K/(rF)\rfloor`$. All but at most $`K/r`$ rows then have $`2^{k-o(k)}`$ such columns. All bounds hold with rows and columns transposed.

In particular any single exact lift with polynomial rational rank and diagonal one must have large integer values on many reached zeros. This is a restriction on the allowable lift. Duplicating an all-one rectangle in pairs could trivially cause high multiplicity in a particular list. The quantifier here covers *every* binary factorization meeting the width bound, including any redesign deleting such pairs. Nevertheless a large number of nonzero summands need not imply a large bond, much less a large circuit with physically shared gates. These terms are algebraic contributions after contracting the two sides. An ordinary linear-size decision circuit on the synthetic prints is still available.

## What was checked

The modular calculation is related to [Liu, Lemma 1](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v16i1n17/pdf/#page=2) on two indexed families with restricted intersection sizes modulo prime powers, following [Babai, Frankl, Kutin and Štefankovič](https://doi.org/10.1006/jcta.2000.3149). In the unsigned rectangle case the counts here are intersections too. The argument above needs row-dependent signed or arbitrary integer entries of bounded rational rank, restrictions only on a ternary locus, and quantitative multiplicities of collisions across an entire row. All of these implications are proved here.

[Rows.lean](Rows.lean) verifies `rare`, the sparse-row count for arbitrary linear tests, and `gap`, the absolute difference for integral lifts of opposite parity. The rank factorizations, modular reduction by minors, asymptotic counts and applications are by hand. The axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. Replay with [the same toolchain](reduction.md#the-change-in-asymptotic-target).

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-common-weight
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Rows.lean")
```
