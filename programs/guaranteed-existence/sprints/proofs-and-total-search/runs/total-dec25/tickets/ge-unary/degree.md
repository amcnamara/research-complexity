# The first degree at which integer multiplicity can be exponential

For an explicit list of $k$ violation subcubes on $n$ used variables, a **real** identity of degree at most two suffices to construct an integer one on the same list with at most $4n+2$ signed copies. At degree three there are bounded-occurrence 3-CNFs with a one-dimensional space of dependencies, a linear-mass rational identity and a quadratic-bit integer identity, yet **every degree-three integer identity** costs exponentially many copies. On those same CNFs one more degree suffices for linear unary mass.

These are hand proofs for the `binary` obligation. Degree always includes the axiom. A column is the indicator of a clause violation with any consistent added literals. Repeated literals collapse, contradictory products vanish, and each surviving column keeps its source clause. Equality to one means pointwise equality on the Boolean cube with both polarities available. Signed copies count total absolute integer coefficient mass after optional merging. The proofs below also work with explicit complement axioms as explained at the end.

## A path through the supplied columns at degree two

Make vertices for $0,1$ and both literals of every used variable. For each affine expression $L-M$ realized by the following rules connect $L$ to $M$ and their complements to each other. Label both edges by the realizing signed sum, reversing signs as needed.

* A constant or literal column gives its difference with zero.
* Group two-literal columns by their unordered variable pair. Two distinct patterns differing at one position sum to their common literal. Two opposite patterns give $`LM-\bar L\bar M=L-\bar M`$.

The edge labels span every affine polynomial in the column span. Indeed, on each variable pair the quadratic coefficient of each pattern is $+1$ or $-1$. Its total must vanish by uniqueness of multilinear representation, independently for each pair. Fix one present pattern as pivot. Each other pattern cancels its quadratic coefficient against the pivot by one of the two rules. The residual pivot coefficient must be zero. This works over the reals.

If $0$ and $1$ were disconnected, their components would be interchanged by complementation. Assign values zero and one there, respectively, and $1/2$ on all other components. This respects every complement and kills every edge difference, contradicting that they span the constant one. This evaluation is applied **after** quadratic cancellation. A simple path from $0$ to $1$ now telescopes to one with at most $2n+1$ edges and at most two signed copies per edge. No higher degree appears even if the input degree is zero or one.

After reading the binary input, group by variable pair and deduplicate with sorting. There are at most four patterns per group. Sorting and graph search cost $`O(k\log(2k))`$ comparisons and $O(k+n)$ graph operations on input identifiers. A source pointer and sign per copy suffice. Here $`n\le 2k`$ after ignoring unused variables. Merged coefficients have magnitude at most $4n+2$. No basis or coefficient search is necessary. The hypothesis allows arbitrary dependence, for example both literals for every variable simultaneously.

## Realizing a zero-one system by width-three violations

Let the zero-one matrix $E$ have $`m\ge 2`$ rows, $q$ nonzero columns and $s$ ones. Number rows from one. We construct a CNF by specifying the **falsifying** cubes of its clauses. Use variables $`x_j`$ for the columns and $`y_1,\ldots,y_{m-1}`$ for cuts, with constants $`y_0=1,y_m=0`$. In each column split the rows into singleton ones and maximal nonempty intervals of zeros. Denote its number of blocks by $`h_j`$, at least two. For a block $(l,r]$ of value $e$, set

```math
D_{lr}=y_l\bar y_r,\qquad U_{lr}=\bar y_l y_r,\qquad
M_{ej}=\begin{cases}x_j&e=0,\\ \bar x_j&e=1.\end{cases}
```

Use $`x_j`$ and, for every block, $`D_{lr}M_{ej}`$ and $`U_{lr}M_{ej}`$. Simplify constants and omit identically zero cubes. Pad every cube of width $`b\lt 3`$ by taking all $`2^{3-b}`$ patterns of $3-b$ new bits **private to that cube**. These bits are ordinary variables of the fixed CNF in every comparison. The sum of a padded group is its original indicator. All clauses now have exactly three distinct variables. At degree three no proper refinement survives.

**Exact correspondence.** For any $`Ew=\mathbf 1`$, give each padded copy of $`x_j`$ weight $`w_j`$. Give each falling block cube weight $`(2e-1)w_j`$ and each rising one its negative, including every pad pattern. Their combined value for column $j$ is

```math
w_j\left[x_j+\sum_{(l,r]}(y_l-y_r)(e-x_j)\right]
= w_j\sum_{i=1}^m E_{ij}(y_{i-1}-y_i).
```

This uses $`(2e-1)M_{ej}=e-x_j`$ and telescoping, with no monotonicity assumption on the bits. Summing over $j$ gives one.

Conversely, evaluate at row $i$ by setting $`y_k=[k\lt i]`$, $`x_j=E_{ij}`$ and all pad bits to zero. Only the all-zero pads of $`x_j`$ for ones in that row fire. Thus their coefficients solve $`Ew=\mathbf 1`$ for **any** degree-three refutation, including ones that skip clauses or use repeated signed copies.

In fact all coefficients are forced given $w$. Varying a private pad with its base cube active forces equality within that group. Write the resulting falling and rising weights as $f,g$ on an internal block. The multilinear coefficient on $`x_j y_l y_r`$ forces $f+g=0$ since no other block for $j$ has these endpoints. Boundary blocks have only a falling term. Write $`b_{lr}=(2e-1)f`$. The coefficient function multiplying $`x_j`$ must vanish, so

```math
w_j=\sum_{(l,r]} b_{lr}(y_l-y_r).
```

At each cut position between consecutive blocks the two adjacent weights agree, and the first is $`w_j`$. This proves uniqueness of the lift. The same argument with right-hand side zero identifies the entire dependence space with the kernel of $E$.

Each $j$ uses four clauses for $`x_j`$ and two per block, including boundary pads. Put $`W_j=4+2h_j`$. The total clause count is at most $6q+4s$ since $`h_j\le 1+2\sum_i E_{ij}`$. Mass is exactly $`\sum_j W_j|w_j|`$. There are $m-1+5q$ variables, including two private bits per $`x_j`$ and one per boundary block. A cut bit occurs in at most four clauses per column with a one immediately before or after that cut. The construction uses sorted lists of one positions and gaps, with no enumeration of assignments.

## A dependent obstruction with an exact integer optimum

Take $`t\ge 1`$ stages and use $m=3t$ rows and $q=3t+1$ unknowns. Each stage $`0\le i\lt t`$ gives these three rows in order, with distinct named unknowns except as shared in the displays.

```math
a_i+c_i=1,\qquad b_i+c_i=1,\qquad a_i+b_i+a_{i+1}=1.
```

Thus $`b_i=a_i`$, $`c_i=1-a_i`$, and $`a_{i+1}=1-2a_i`$. The solution space is an affine line parametrized by $`z=a_0`$, with

```math
3a_i-1=(-2)^i(3z-1).
```

Each row and column has at most three ones. The CNF has $18t+4$ variables, at most $46t+6$ clauses and at most 24 occurrences per variable. All degrees and costs below use this very CNF.

* With $z=2$ every weight is nonzero. This supplies a dependent full-support integer proof. Maximum magnitude is $`O(2^t)`$, so $O(t)$ bits per coefficient and $`O(t^2)`$ bits total suffice, including $`O(t\log(2t))`$ bits for clause descriptions. Doubling and subtraction along the chain and copying to clauses take polynomial bit time.
* With $z=1/3$ all weights have magnitude at most $2/3$, giving rational mass $O(t)$. Consequently a real linear dual bounded by one in absolute value on these columns has objective at most $O(t)$.
* For every integer $z$, $`|3z-1|\ge 1`$ forces $`3|a_t|+1\ge 2^t`$. Hence even a replacement allowed to use **all** degree-three columns needs mass $`\Omega(2^t)`$. Scaling a small rational proof changes the target constant.
* The optimal integer choice is $z=0$. For $`i\ge 1`$, both $`|a_i(0)|`$ and $`|c_i(0)|`$ where present are at most $`2^{i-1}`$ by the displayed formula (check $i=1$ directly). Their slopes have absolute value $`2^i`$, so zero minimizes each magnitude over integer parameters. At stage zero moving away from zero costs $`(W_{a_0}+W_{b_0})|z|`$ and saves at most $`W_{c_0}|z|`$. Each weight factor is between 8 and 18, and $`W_{c_0}\le 14`$ since that column has only two ones. This gives strict optimality.

**One extra degree.** For each row choose any $j$ with $`E_{ij}=1`$. The block is a singleton. Its signed pair gives $`(y_{i-1}-y_i)\bar x_j`$ after summing pads. Add $`y_{i-1}x_j-y_i x_j`$ using at most eight signed one-literal refinements of padded $`x_j`$ clauses, simplifying constants. The row now contributes $`y_{i-1}-y_i`$. Summation gives one with at most $10m$ copies at degree four, in linear list operations. This is optimal in order even at unrestricted degree. Use all $m$ row tests with each of the four common settings of the two-bit pads of all $`x_j`$ groups. Each weakening can cover at most three of these $4m$ tests because it must come from a particular padded $`x_j`$ with at most three ones. So any signed proof needs at least $4m/3$ copies. This family obstructs exact degree preservation only.

## Scope and verification

With formal independent twins, replace each barred variable by one minus its counterpart successively, accounting for the removed complement axiom times the remaining factors. Each term of degree $d$ creates at most $`2^d-1`$ signed side terms per unit weight without raising degree. The final multilinear equality is formal by uniqueness. Here $`d\le 4`$, so even this elementary completion has constant overhead. Conversely all side terms vanish in the row tests. The exact optimum above counts clause multiplicities only.

[Projection.lean](Projection.lean) proves the exponential bound for arbitrary integer column identities given the three active sets per stage. The clause construction, verification of those active sets, optimality and the path conversion are hand arguments. The pinned Lean 4.19.0 check of `UnaryProjection.projected` reports precisely `propext`, `Classical.choice` and `Quot.sound`. From this directory with the checkout's sibling math environment use

```sh
python3 -B degree.py
file="$PWD/Projection.lean"
cd "$(git rev-parse --show-toplevel)/lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```

[degree.py](degree.py) expands both degrees exactly, tests the projected active sets at four pad settings, checks the counts through $t=32$ on the listed samples and computes rank through $t=16$. At $t=16$ it finds rank 637 on 638 clauses, integer mass 5,024,354 at $z=2$, minimum integer mass 1,004,866, rational mass 276 at $z=1/3$ and 476 degree-four copies before merging. Finite tests do not establish the general bound.

The comparison is with [Göös et al., v3, §2.5 question 3 and Appendix A Theorem 16](https://arxiv.org/pdf/2205.02168v3), which allows an exponential magnitude upper bound at fixed degree and asks about polynomial simulation allowing degree overhead. [Braulov, Filmus and Smal, v1, Definitions 2.1–2.2 and Theorems 3.4, 4.1](https://arxiv.org/pdf/2612.37676v1) use Signed versus Weighted Hitting for the two semantic costs and report an unrestricted separation by Cavalar, Göös, Riazanov, Sofronova and Sokolov via personal communication. That attribution supplies no proof used here. The exact degree threshold and the construction above are independent deductions. Priority remains open.
