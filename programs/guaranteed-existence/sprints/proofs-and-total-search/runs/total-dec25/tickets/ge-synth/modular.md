# Cheap modular certificates can require more degree to become exact

**Decision.** Even simultaneous modular information from *one* short binary proof, together with short Resolution and unary SA, cannot guarantee small exact signed mass at the original degree. This holds for all replacements through a growing interval of extra degrees. A parity test at the first excluded degree gives a cheap replacement. Thus a constant factor in degree matters for the UNARY test. This does not decide unrestricted polynomial simulation.

## Statement

Use integer twin literals, both polarities, target one, all clause weakenings, exact evaluation on every assignment. Count mass as the sum of absolute weights of the violation terms. The lower bound holds also over the reals and hence for the violation part of a formal NSR proof. No extension variables or dynamic rules are allowed in that lower bound.

For $`k\ge1`$ put $`m=2^k-1`$, $b=5k$, $u=4b+k$ and $w=u+1$. There is a CNF on $`n=\Theta(2^u)`$ variables with $`\Theta(n)`$ clauses, all of width $w$, with the following properties.

**Binary proof.** At degree $w$ it has an exact integer proof using all the original violations, with maximum coefficient $`O(2^m)`$, $O(n)$ terms and $O(nm)$ coefficient bits. Every column belongs to a linear dependence. Resolution takes $O(n)$ steps at width $w$.

**Modular proofs.** For every $`q\ge2`$, take the positive representatives modulo $q$ of those same coefficients. They give a certificate on those same columns of the form
```math
\sum_C r_C\chi_C=1+qJ_q,\qquad 1\le r_C\le q,\qquad 0\le J_q(x)\le9.
```
Here $`\chi_C`$ is the indicator of violating $C$, and $`J_q`$ is a nonnegative integer combination of literal monomials. Degree is at most $w$ and unary cost including slack is $O(qn)$. This gives ordinary unary SA already at $q=2$. The residues are compatible across moduli, even when their least common multiple exceeds the original coefficients.

**Lower bound.** For every exact identity of degree strictly below $w+k$, its mass is at least
```math
2^{w-k}\,\frac{2(1+2^m)}{3}.
```
This is exponential in $`\Theta(n^{1/21})`$. At degree $w+k$ a mass $O(nm)$ exact signed identity exists. In particular the obstruction survives any fixed degree factor less than $22/21$ for sufficiently large $k$.

The modular convention is the one in [Li, Pires and Robere, Definitions 16 and 26](https://doi.org/10.4230/LIPIcs.ITCS.2024.74) with $c=1$, using twin terms as in the proof of [Alekseev and Gaevoy, Theorem 37](https://doi.org/10.4230/LIPIcs.ITCS.2026.8). We charge $q$ explicitly. Literal expansion into the positive variables alone can cost $`2^{O(w)}`$, still polynomial here. All proof sizes above refer to twins. Printing a term and its source costs an additional $O(w\log n)$ bits. The constructions run deterministically in polynomial time in $n$ and the output bit or copy budget.

## Labels with uniform small marginals

Take a linear surjection $`H:\mathbb F_2^b\to\mathbb F_2^k`$ whose nonzero row combinations have Hamming weight at least $k$. Greedily add a row outside the balls of radius $k-1$ around the span of previously chosen rows. At most
```math
2^{k-1}\sum_{j=0}^{k-1}\binom{5k}j
\le 2^{k-1}4^k(5/4)^{5k}\lt 2^{5k}
```
words are excluded, by weighting the binomial expansion by $1/4$. Thus enumeration suffices in time polynomial in $n$. A uniform word of any fixed label has uniform marginal on every set of fewer than $k$ bits. Indeed the corresponding coordinate rows are independent modulo the row span of $H$. The same assertion holds for a $k$-bit word conditioned on its parity.

## Clauses by their falsifying cubes

The $u$ base bits comprise four $b$-bit registers indexed by pairs $(a,h)$ of bits, and a $k$-bit tag. Decode each register by $H$, reading its label as an integer from zero to $m$. For each layer $`1\le i\le m`$ and $`h\in\{0,1\}`$, the event $`E_{i,h}`$ says register $`(i\bmod2,h)`$ has label $i$. Realize this event by the disjoint list of $`2^{b-k}`$ **parent cubes** fixing that register to a particular word. At most four events hold at any point.

Define a special row $(i,h)$ by prescribing the following labels and tag parity.

1. The register for $`E_{i,h}`$ has label $i$.
2. Both registers of the opposite parity have label $i-1$. The remaining register has label zero.
3. The tag has parity $`i\bmod2`$.

These rows are disjoint. On that row the only true events are its own and, for $`i\gt1`$, both preceding events. For **each base point outside the rows**, include one more parent cube fixing that whole point, called a filler.

For each parent of width $a$, take two separate blocks of $w-a$ fresh private bits. For each block include as clause violations all the completions of the parent on that block. This defines the original CNF including all private bits. Each block partitions the parent, so the difference of the two block sums is zero and uses every column of this parent. All base points are covered. The fraction of special points is $`2m/2^{4k+1}`$, so fillers alone use $`\Theta(2^u)`$ variables. There are $`2m\,2^{b-k}`$ register parents with $`2\cdot2^{w-b}`$ clauses each and only $`O(k2^b)`$ private variables among them. This proves the counts.

## Certificates

Assign each register parent in layer $i$ coefficient $`c_i`$, where
```math
c_0=0,\qquad c_i=1-2c_{i-1}=\frac{1-(-2)^i}{3}.
```
The sum on each special row is one. Give each filler one minus the sum on its point. To realize any parent weight $c$, use uniform weights $a,c-a$ on its two blocks, with $a=1$ unless $c=1$, when $a=-1$. Both are nonzero. This gives the binary proof. Replacing each weight by its representative in $`\{1,\ldots,q\}`$ keeps the sum congruent to one. It is positive and at most $10q$, since at most five parents fire and each has two active clauses. It depends only on base bits. Dividing the excess by $q$ and using the base point indicators gives the claimed $`J_q`$.

Resolution can merge the private completions in one block, weaken the resulting parents to all their base points and resolve the point clauses to the empty clause. Across register parents there are at most four visits per point. Binary splitting trees take linear work in their leaf counts.

For the cheap exact replacement, retain one block per register parent with coefficient one **only on tags of the same parity as the layer**. Implement this by listing all matching tag words as additional literals, at degree $w+k$. On a special row this keeps just its own event. Correct each other point with its filler using one block and weight one minus the surviving count. There are at most $`2^{k-1}`$ refinements per used register clause and the filler coefficients have magnitude at most one. Thus the total mass is $O(nm)$.

All three algebraic constructions lift to **formal twins** with the stated costs. In each complete private block, merge siblings. Each merge uses the common factor times a complement axiom. For gated terms do this separately per retained tag. Then expand to base points by reverse merges, including the constant one. Per base point there are at most four register visits even with gating, since the tag words are disjoint. This takes $O(n)$ merge or expansion steps for the original or modular proofs and $O(nm)$ for the gated one, with the same maximum product degrees. The multipliers can be kept as lists before collecting. Their coefficients use $O(m)$ bits in the binary construction, magnitude $O(q)$ for the modular construction and constant magnitude for the gated one. No division by the target constant occurs.

## Why every cheaper-degree replacement fails

Average separately over each special row, including **all** private bits uniformly and independently. The four register words and the tag are uniform independently in their prescribed fibers. Consider an arbitrary consistent weakening of a register clause from $`E_{i,h}`$ by $`r\lt k`$ new literals. Its conditional mean is zero on rows not satisfying that event. On **all** rows where that event holds, its mean is exactly
```math
2^{-(b-k)}2^{-(w-b)}2^{-r}=2^{k-w-r}.
```
Indeed, the clause chooses a single word from its fiber and one private block assignment. Every remaining prescribed bit is private or in another register or the tag. Each such group uses fewer than $k$ new bits, so the marginal calculation applies. Fillers and their refinements always give zero. Repetitions, conflicting literals and Boolean side terms provide no other columns.

For a purported identity let $`a_{i,h}`$ sum the signed coefficients from that event times the displayed means, and put $`U_i=a_{i,0}+a_{i,1}`$, $`U_0=0`$. The row equations force
```math
a_{i,h}+U_{i-1}=1,\qquad U_i+2U_{i-1}=2,\qquad
U_m=2c_m=\frac{2(1+2^m)}{3},
```
since $m$ is odd. Each unit of absolute mass contributes at most $`2^{k-w}`$ to $`U_m`$. This proves the bound against every replacement. Equivalently, weight both row distributions at layer $i$ by $`2^{w-k}(-2)^{m-i}`$. Every nonfinal register column cancels against its two next rows, final columns have absolute evaluation at most one and fillers vanish. This gives a signed functional in the sense of [Potechin and Zhang, Proposition 12](https://doi.org/10.4230/LIPIcs.ICALP.2024.117). Exactly $k$ tag literals defeat the marginal argument.

## Checks and scope

Run in this directory with Python 3 and Lean from the repository pin.

```sh
python3 -B check.py
lean +leanprover/lean4:v4.19.0 --trust=0 -DwarningAsError=true Projection.lean
```

[Finite checks](check.py) for $`k=1,2,3,4`$ enumerate all label and parity combinations, compute private partition sizes symbolically, check the dual on projected events, and test $`q=2,3,4,5,6,8,11,97`$. Final coefficients are $1,3,43,10923$. Raw marginal checks cover the tag, registers for $`k\le2`$ and a shorter six-bit example at $k=3$. The code does not enumerate the CNF or all its refinements. [Lean](Projection.lean) proves `ModularLayers.mass` for signed copies **given** the summed row equations and final cap. Use $`D=2^{n-4k-1}`$ as a common denominator and $`B=D2^{k-w}`$. The theorem takes $`m=2r+1`$ and bounds three times list length times $B$ below by $`2D+4^r(4D)`$. The axiom report lists `propext` and `Quot.sound`. Geometry, real weights and proof costs are hand arguments.

The modular construction is a test of the temptation to combine residues from many instances of the intersection theorem. A single common **bounded lift** satisfying all congruences would be different. If its mass is $L$ and the least common multiple exceeds $L+1$, the pointwise error is a multiple of that number of absolute value at most $L+1$, hence zero. Here the lifts vary with the modulus, even though they reduce from one vector. Reopen with a bound on a common lift or a degree-changing operation. The tag construction already gives polynomial size at linear degree overhead.

This example was developed after seeing UNARY's plan for a fixed-degree obstruction, before reading its published proof. Compare `ge-unary/degree.md` at `134f9727602d705d7be97948a4ea90c0eaad2802`. Both use dependencies and forced recurrences. That example separates integer from rational mass at degree three. Here the real lower bound, coherent modular proofs and interval of degrees are the test. No novelty claim or reliance on the reported unrestricted separation.
