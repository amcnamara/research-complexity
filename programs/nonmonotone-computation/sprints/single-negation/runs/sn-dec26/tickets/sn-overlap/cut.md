# A forced matrix inside every small producer

Use the [source](source.md) with $`n=12t`$ positions, $`k=6t`$, alphabet size $`12t\le q\lt24t`$, and selector $`(1,0)`$. Fix **any** positive producer computing $B$ exactly, with $g$ paid binary gates. Assume a support-only language $L$ on it has $`J_L=f`$. We prove that for every sufficiently large prime $t$,

```math
 g\le q^{t/8}
 \quad\Longrightarrow\quad
 \text{some physical gate needs at least }q^{(3/4-o(1))t}
 \text{ all-one rectangles}.
```

All estimates are uniform over the producer and language. A proof can have arbitrarily many occurrences of the same gate. Only one occurrence per test word is selected, and we charge the common physical matrix.

## Cut proofs of rejected words

Each of the $`q^k`$ pure codewords with this selector is minimal for $B$ and false for $f$. Choose one enabled producer proof for each. Its support is exactly the word with the selector, since removing any label defeats occupancy or selection. **None** of these proofs is accepted. The argument uses contexts of complete proofs, including rejected ones.

Give a subtree weight equal to the number of different data positions in its support. At a selected OR the weight is unchanged and at an AND it is at most the sum of the two weights. The root has weight $n$ and a leaf at most one. Descend while a child exceeds $`6t`$. At the stopping node of weight above $`6t`$, some child has weight between $`3t`$ and $`6t`$ inclusive. Select its occurrence. It is a binary gate.

Write $S$ for the set of data positions inside and $W$ for those outside that occurrence. We have $`S\cup W=[n]`$. Group the chosen proofs by physical gate and the pair $`(S,W)`$. The selector must be supplied inside or outside. To keep it present under **every** splice, also group by whether it occurs inside, outside or both. Thus at most

```math
 M=3^{n+1}g
```

groups suffice. Fix one with at least $`q^k/M`$ different codewords. Its subproofs and contexts may all be spliced with each other in the matrix of this gate. For a row from word $x$ and a column from word $y$, the new support has $`x_i`$ at positions of $S$ and $`y_i`$ at positions of $W$, taking the set union where these overlap. The selector remains $`(1,0)`$. Let $`I=S\cap W`$.

## Why many positions must be used twice

Suppose $x$ and $y$ in the group agree on $I$. Then the splice is pure. It enables its own proof, hence satisfies $B$ and must be a codeword. It agrees with $y$ on $W$, which contains at least $`n-|S|\ge k`$ positions. Interpolation therefore forces that entire word to be $y$. Consequently $x$ and $y$ agree on all of $S$.

Since $`|S|\le k`$, each assignment on $S$ extends to exactly $`q^{k-|S|}`$ codewords in the whole code. The observation above bounds the multiplicity of an assignment on $I$ in our group by the same number. Thus there are at least $`q^{|S|}/M`$ distinct projections onto $I$, so

```math
 |I|\ge |S|-\log_q M
 \ge 3t-t/8-o(t).
```

Here $`\log_q(3^{n+1})=o(t)`$ because $q$ grows with $t$. The bound concerns **actual** repeated positions, without assuming any wire disjointness.

## Selecting a submatrix

Choose $`m=2t-1`$ positions of $I$ and fix all other positions of $I$ to common values by taking a largest fiber of its projections. The resulting set $U$ of strings on the chosen positions satisfies

```math
 |U|\ge \frac{q^{|S|}}{M q^{|I|-m}}\ge q^{m-t/8-o(t)}.
```

Pick one representative codeword of the group for each such string. Use its row and its column. Distinct strings give distinct rows as proof objects and distinct contexts since their symbols occur on both sides. Positions outside $I$ need not have fixed values. Each contributes only a singleton in every splice.

By the [distance and parity estimate](distance.md), there is a choice of $t$ positions among the $m$ and common fixed values at the others such that the remaining family $V$ of length-$t$ strings has at least $`q^{(7/4-o(1))t}`$ ordered pairs differing at every position and having odd binary inner product. Restrict to those rows and columns indexed by $V$. Now every splice has at most $t$ doubles. It has exactly $t$ if and only if the two strings differ at every coordinate. Then the sum of pair colors is precisely the binary inner product of their concatenated symbols.

By [compulsory acceptance](source.md#where-acceptance-is-compulsory), the restricted matrix is **exactly**

```math
 \mathcal M_{xy}
 ={\bf1}\{x_i\ne y_i\text{ for all }i\}\,
  {\bf1}\{\langle x,y\rangle=1\},\qquad x,y\in V.
```

An odd entry has a minimal true support even when this particular proof came from splicing two rejected ones. The implication would fail if another proof with that support could carry its own private acceptance bit.

## Paying for the matrix

Every rectangle in the original matrix restricts to a rectangle here. A monochromatic rectangle for binary inner product on $`\ell t`$ bits has at most $`2^{\ell t}=q^t`$ pairs by [orthogonality](distance.md#parity-with-forbidden-equalities). Hence covering these ones takes at least $`q^{(3/4-o(1))t}`$ rectangles at this gate. The calculation counts indexed pairs and remains valid if equal rows or columns are first merged, since any cover lifts back to the original indices.

For larger $g$ the gate cost already exceeds $`q^{t/8}`$. Since $`N=\Theta(t^2)`$ and $`q=\Theta(t)`$, the claimed superpolynomial cost follows. There was no charge for evaluating a rectangle side, no constraint on a gate's depth or consumers, and no use of the formula size of its unfolding.
