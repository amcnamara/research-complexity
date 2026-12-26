# An independent check using nine positions per input

Both implications hold, including all three changes to the cell requirement. The point of the reverse implication is that the masks and tests can be requested on a **new source**. A random choice of two representations of each input makes the number of cases cheap in total. The resulting circuit is exact on every word.

## Which sources and which witnesses

Use the full cube, one increasing output and the binary gate prices of the [statement](https://github.com/amcnamara/research-complexity/blob/f790b3669636793439510e1fcb79a71b67c9a7f4/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-cells/statement.md). In this note $s$ counts the gates of the supplied one-NOT DAG. Freezing all uses of the NOT to zero or to one gives $A$ and $B$. Positivity of the remaining gates gives $`A\le f\le B`$. For the input $G$ to the NOT, the output is $A$ on $G=1$ and $B$ on $G=0$. Thus $`f=\neg G`$ on $`S=\{A=0,B=1\}`$.

Given a polynomial positive simulation, take $`a=b=1`$ and use that one simulation for **both** masks $`P_1=Q_1=f`$. Coverage holds, the cell is empty, and even zero weights with threshold one and empty lists work. The shared network costs the positive simulation once.

For the reverse implication allow arbitrary signed real coefficients and cutoff, free choice of test and both exception lists. A proof for this version suffices for the other three. Discard inputs absent from the output cone before applying the cell assumption. If the NOT is absent from that cone the source is already positive there. A cone with no raw input gives a constant. Otherwise the cone contains at most $`n\le s+1`$ distinct raw inputs, since a connected cone with $g$ gates has at least $`g+n-1`$ wires and at most $`2g`$. Keep even the inputs used only for the guard. Ignored coordinates can later be restored at no cost.

Replace each of the $n$ bits by a disjoint square of nine raw bits, decoded by

```math
D_i(y)=\bigvee_{r=1}^3\bigwedge_{c=1}^3 y_{irc}.
```

Share each decoder across all uses. This increases size by at most $`8n`$, retains exactly one NOT, and computes the increasing bit $`F=f\circ D`$. The frozen outputs and guard are $`A\circ D,B\circ D,G\circ D`$. Apply the universal cell hypothesis **here**, at size at most $`s+8n`$. Fix the masks of joint size $V$, the $ab$ tests and all lists with at most $K$ entries combined per cell. Discard any entries with the wrong guard value. None can witness a required containment.

## One common choice for all cells

In each square choose one row and one column uniformly and independently, also independently across squares. These choices will be fixed for the entire circuit. The lower and upper words $`\ell(x),r(x)`$ have the following supports in square $i$.

| Input | Lower | Upper |
| --- | --- | --- |
| $`x_i=0`$ | Empty | Everything outside the chosen column |
| $`x_i=1`$ | Chosen row | Entire square |

Both are positive wirings. Both decode to $x$, hence so does every word between them. In particular, put $`x_i`$ at the crossing, ones on the rest of the chosen row and zeros on the rest of the chosen column. The four bits on neither line are free to vary. Different tests may set these four bits differently.

For a single test sort the $`9n`$ positions in decreasing order of absolute coefficient, including zeros, breaking ties before the random choices. In the prefix of length $t$ let $`C_t`$ count crossings and $`F_t`$ count free positions. Define

```math
d=\max_{0\le t\le9n}(C_t-F_t).
```

Guess the original coordinates carried by the first $d$ crossings. Call this set $J$. It has size $d$ since there is one crossing per square. The number of unguessed crossings in each prefix is $`C_t-\min(C_t,d)\le F_t`$. Match each in turn to a distinct earlier free position. Its partner has at least its absolute weight. Thus the sum of absolute coefficients on unguessed crossings is at most that on the free positions.

Fix a guess $`\sigma\in\{0,1\}^J`$. Write $k$ for the fixed contribution to the score, $`[u,v]`$ for the extreme scores on unguessed crossings and $`[l,h]`$ for the extremes on free positions. Each bit of weight $w$ contributes width $`\max(w,0)-\min(w,0)=|w|`$, so $`v-u\le h-l`$. If $`k+u+h\ge\tau`$ for cutoff $`\tau`$, set the free bits to achieve $h$. The test is one everywhere on the guessed face, ties included. Otherwise achieve $l$. Now $`k+v+l\le k+u+h\lt\tau`$, forcing zero. Extremes are attainable by setting each free bit separately. This argument makes no assumptions about score gaps or coefficient lengths. Only a fixed choice of branch will be used in the positive circuit.

## How many guesses suffice

For one prefix and one square, mark the positions in that prefix. Let $m$ be the number marked, $c$ the indicator of a marked crossing and $g$ the number of marked free positions. For a nonempty pattern,

```math
\mathbb E\,2^{c-g}\le 8/9. \qquad (1)
```

Here is a counting proof. Sum over the nine possible crossings. Then $`\sum c=m`$ and $`\sum g=4m`$. Since $`2^c=1+c`$, it suffices to prove $`\sum(1+c)(1-2^{-g})\ge m+1`$.

* If all marks are in one row or column, then $`g\le2`$. One mark gives four terms of at least one half. For $`m\ge2`$, use $`1-2^{-g}\ge3g/8`$ to obtain at least $`3m/2\ge m+1`$.
* Otherwise two marks differ in both row and column. Indeed two in a row force every mark to be in that row if there is no such pair, and with at most one per row all must then share a column. Taking either member of a differing pair as crossing makes the other free. Thus $`\sum c(1-2^{-g})\ge1`$. If always $`g\le3`$, the remaining sum is at least $`\sum g/4=m`$.
* If some $g=4$, a whole two-by-two subsquare is marked. Each of its four marks has a free opposite mate when chosen as crossing. This gives $`\sum c(1-2^{-g})\ge2`$. The other sum is at least $`m-9/16`$ by $`1-2^{-g}\ge g/4-1/16`$ for $`0\le g\le4`$.

The empty pattern contributes one in expectation. Every prefix of length $t$ meets at least $`\lceil t/9\rceil`$ squares. Independence across squares for this fixed prefix and the bound of a maximum by a sum give

```math
\mathbb E\,2^d
\le\sum_{t=0}^{9n}\mathbb E\,2^{C_t-F_t}
\le 1+9\sum_{j=1}^\infty(8/9)^j=73. \qquad (2)
```

Sum over the tests. Some common choice of rows and columns has $`\sum_{i,j}2^{d_{ij}}\le73ab`$. There is no independence requirement between tests or prefixes.

## A positive circuit from the guesses

Set $`p_i(x)=P_i(\ell(x))`$ and $`q_j(x)=Q_j(r(x))`$. On $S$ every true input hits a row and every false input misses a column by coverage at the respective endpoints. For any $`x\in S`$ with $`p_i(x)=1,q_j(x)=0`$, **every** intermediate word belongs to that expanded cell. This follows from positivity of the masks and the common decoded word.

For one cell and one guess define a positive local bit $`R_\sigma`$. It must agree with $f$ only on the indicated part of $S$ matching the guess. Use the cell's lists in the expanded domain.

* For forced zero use $`R_\sigma(x)=\bigwedge_z A(x\cup D(z))`$. If $`f(x)=1`$, each increased word has output one and guard one. If $`f(x)=0`$, the guard is one on the intermediate word with forced test zero. Some listed $z$ lies below it, so $`D(z)\le x`$ and this term is $`A(x)=0`$.
* For forced one use $`R_\sigma(x)=\bigvee_w B(x\cap D(w))`$. Each decreased word has guard zero and hence gives zero when $`f(x)=0`$. If $`f(x)=1`$, the intermediate word has guard zero and test one. Some listed $w$ contains it, so $`x\le D(w)`$ and that term is $`B(x)=1`$.

Empty conjunction and disjunction give one and zero. Listed words need only the designated guard value and the required containment. The decodings of list entries are constants.

Let $`x^\sigma`$ set all coordinates of $J$ to the guess. Enable it by $`e_\sigma(x)=\bigwedge_{j\in J:\sigma_j=1}x_j`$. For each cell use its own set of coordinates and write

```math
C_{ij}(x)=\bigvee_\sigma
\left(e_\sigma(x)\land B(x^\sigma)\land p_i(x^\sigma)\land R_\sigma(x^\sigma)\right).
```

The output is

```math
A(x)\lor\left(B(x)\land\bigvee_i\bigwedge_j(q_j(x)\lor C_{ij}(x))\right). \qquad (3)
```

Outside $S$ the outer gates suffice. For a true word in $S$ choose a passing row. Whenever a column mask fails, the matching guess is enabled and supplies one. For a false word in $S$ fix a failing column. Every enabled guess has $`x^\sigma\le x`$, so $`f(x^\sigma)=A(x^\sigma)=q_j(x^\sigma)=0`$. If the retested upper cofactor and row mask both pass, the guessed word is back in the required part of $S$ and its local bit is zero. Otherwise the conjunction already rejects. This rules out every row in that column without using a negative literal.

## Accounting and scope

A sufficient positive gate bound is

```math
2s+2+V+2ab+73ab\left[n+(K+1)s+V+5\right]. \qquad (4)
```

Allow two original frozen copies and two outer gates. One copy of the entire mask network with upper inputs supplies all column masks. The disjunctions with the column masks and the row and column aggregation cost at most $`2ab`$. For each guess, charge at most $n$ for enabling, a separate copy of the mask network for the row, and at most $`K+1`$ frozen circuits of size at most $`s-1`$ for the local bit and the retested cofactor. The list reduction adds at most $K$ gates. Three conjunctions and at most one gate per guess for the disjunction fit the remaining allowance. All assignments and insertions of constants are free wirings.

Since $`s+8n\le9(s+1)`$, any common polynomial bound on the expanded resources gives a single polynomial in $`s+1`$ in (4), taking a nondecreasing polynomial majorant if needed. No test is evaluated by the resulting circuit. This proves the implication for unrestricted signed real tests with corrections and hence for all four versions. The argument requires tests on raw bits. It does not assert a simulation from a certificate available just on one unexpanded source.

## Formal checks

[Grid.lean](Grid.lean) proves (1) for all 512 patterns including the separate empty case, by summing the nine terms scaled by 16. It checks the endpoints and free positions up to row and column permutation, and the prefix count after guessing. The first three checks use no axioms and the count uses `propext` and `Quot.sound`.

[Scores.lean](Scores.lean) proves the real weighted inequality by prefix summation given the ordered magnitudes and running count invariant. It checks the single-bit width identity and the tie-inclusive choice of extreme given the range comparison. [Transfer.lean](Transfer.lean) proves the guard identity, both local correction rules and (3) for abstract ordered data with the stated coverage, matching and local correctness assumptions. The axiom reports for these two files use only `propext`, `Classical.choice` and `Quot.sound`. The application to a wired DAG, the product expectations and extraction in (2), the construction of the ordered data and the cost and polynomial arguments are by hand.

Run from the repository root. The first two files use the repository toolchain. The final command uses the built sibling math checkout with Lean 4.19.0 and the indicated Mathlib revision.

```sh
d=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-cells
(cd lean && "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true "../$d/Grid.lean")
(cd lean && "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true "../$d/Transfer.lean")
```

```sh
set -eo pipefail
d=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-cells
base=$PWD
export PATH="$HOME/.elan/bin:$PATH"
cd ../math
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean -t0 -DwarningAsError=true -j 2 --root="$base/$d" "$base/$d/Scores.lean"
```
