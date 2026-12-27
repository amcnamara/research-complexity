# Checking a fixed target by the first dependent row

This is a second derivation for the two inequalities in [the pinned statement, equation (1)](https://github.com/amcnamara/research-complexity/blob/b4a855b667c831804812cc37fd76022e6a57308a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-windows/bases.md). I chose the adverse cases and the left-annihilator test before disclosure. The alternate derivation below came **after** disclosure. It keeps the surplus guard and the use of random completions. Fixing a row order gives a useful check on the target condition. The first dependent row singles out a coordinate missed by the completed set, even when its deficiency changes.

Work over $`\mathbb F_2`$ with the specified nonuniform binary monotone gate cost. Write $`1\le g\lt n`$, $`m=2n`$ and $`M=2m(2m-1)`$. Any target membership circuit for the whole interval from $M$ through $`M+g`$ for the given $`M\times 2M`$ matrix already separates the two endpoint sets. The matrix meets the dimension cap, proving the first bound. For the other direction we count copies of a minimum fixed separator of size $`B(n,g)`$. Such circuits exist, for instance by OR over the conjunctions of the columns of bases.

## Use one final form per test

A zero target gives constant true. A target outside the total column span gives constant false. Otherwise let $V$ be that span, of dimension $R$, with nonzero target $`\tau`$. For an interval starting at $l$ use $`a=\max(1,\min(l,n-g))`$. All its positive weights are in $`[a,a+g]`$. If the interval includes zero, also require the OR of the input bits. This costs at most $n$ gates including the final AND. Empty promises cost nothing.

On an enabled set $X$ in the enlarged interval write $S$ for its span and $r$ for the dimension of $S$. Try $`1\le p\le\min(a,R)`$. Use a guard that passes if $`p=a`$ or $`R\le p+g`$ or $`|X|-r\ge a-p`$. Thus $`r\le p+g`$ after the guard and $`p=\min(r,a)`$ passes whenever $`r\ge1`$. The guard costs a dual rank threshold at most the bottom weight of the complementary interval, as checked below.

For each $p$ draw lists $F$ of $`p-1`$ independent uniform samples from the linear forms vanishing at $`\tau`$. For each list require independence on $S$ of $`(F,L)`$ **for every** final form $L$ in a shared finite collection with $`L(\tau)=1`$. OR over $F$, AND with the guard, then OR over $p$. The tests are ranks of evaluations on the original columns.

* If $`\tau\in S`$ and $`r\ge p`$, restriction to $`S/\langle\tau\rangle`$ is uniform on its dual, by extending a basis. With probability at least $`\rho=147/512`$ the list is independent there. In fact $k$ uniform vectors in dimension at least $k$ are independent with probability at least $`\prod_{i=1}^k(1-2^{-i})\ge(1/2)(3/4)(7/8)(1-1/8)`$, bounding the remaining loss by the geometric tail. The empty list always works. Every $L$ completes a good list by evaluation at the target. For each $p$, $`4(n+1)`$ lists suffice by a union bound on $`2^n`$ words.
* If $`\tau\notin S`$, a dependent restriction of $F$ fails for every $L$. Otherwise a uniform final form with the prescribed target value is unrestricted on $S$, by extending from the direct sum with the target line. It lies in the span of the restrictions with probability $`2^{p-1-r}\ge 2^{-g-1}`$ whenever the guard passes. Choose $`16\cdot 2^g(n+1)`$ final forms after fixing the lists. The probability of missing even one required failure is at most $`2^n\cdot4n(n+1)e^{-8(n+1)}\lt1`$. The same collection can therefore serve every branch.

For the nontrivial guard put $`b=n-a-g`$ and use rows spanning the relation space of the original columns. Restricted to the complement of $X$ their rank drops from $`n-R`$ by exactly $`|X|-r`$, the dimension of relations carried by $X$. Dualize a circuit for rank at least $`n-R-a+p+1=b+g-(R-p)+1\le b`$ on the complementary interval. Exchange AND and OR and the two constants. This implements the negation of the answer at complemented bits with positive input wires. A nonpositive threshold makes the guard constant false. In particular there is no need for a positive rank threshold at bottom weight zero.

For any threshold $`1\le p\le h`$ on $`[h,h+g]`$, draw $p$ uniform combinations of rows and then $`h-p`$ independent uniform rows of length $n$. Require full row rank. A rank below $p$ fails identically. At rank at least $p$ the first rows are independent on the word with probability at least $`\rho`$. Conditional on that event the remaining rows have a quotient of dimension at least $`h-p`$ and succeed with probability at least $`\rho`$. An OR of $`O(n+1)`$ fixed trials works for every word by the same union bound. It follows that at most $`O(2^g(n+1)^4)`$ full rank tests are needed, each on $n$ bits with $`1\le h\le n-g`$.

## A prefix certifies which target goes missing

Give the $`h\times n`$ matrix $g$ extra zero columns for a total of $`N=n+g`$. We first build a monotone circuit accepting all its bases of size $h$ and rejecting every deficient set of size $`h+g`$. The extra wires will eventually be set low. A full rank word in the interval contains a basis. Any deficient word there extends to a deficient top word by adding only spare zeros. The final monotone circuit therefore has all required answers. This step uses monotonicity on the padded cube even if individual sample matrices replace the zero entries by other entries.

Keep the first $j$ rows in their given order, for every $`1\le j\le h`$. Replace the remaining $`q=h-j`$ rows by independent uniform rows of length $N$.

* Every original basis has rank $j$ in the prefix. The chance of completing to a basis is at least $`\rho\gt9/32`$.
* On a deficient top word take the **first** $j$ with dependent restricted prefix. Its rank is exactly $`j-1`$ and row $j$ is a sum of earlier rows there. This equality survives any new rows. The selected columns can never synthesize $`e_j`$, since the same equality on coordinates fails on that vector. After restriction the new rows are uniform modulo the prefix in dimension $`q+g+1`$. Except with probability at most $`(2^q-1)2^{-(q+g+1)}\le1/4`$ they raise the rank to exactly $`h-1`$. The bound sums the chances of the first dependence, including zero loss when $`q=0`$.

For each prefix separately take $`T=2^{17}(N+1)`$ trials. For any Bernoulli event $Z$ and $`|s|\le1`$, expansion from degree two gives $`\mathbb E\exp(s(Z-\mathbb E Z))\le1+s^2\le\exp(s^2)`$. Markov's inequality on the product with $`s=\pm1/256`$ bounds a specified one-sided error of $`1/128`$ by $`e^{-2(N+1)}`$. Union over $`2^N`$ words permits a fixed table. Each basis forces at least $`35T/128`$ acceptances. At the first dependent prefix of each deficient top word at most $`33T/128`$ answers could be one. These counts allow every unconstrained answer to go against the construction. Use the threshold $`34T/128`$ for each prefix and AND across prefixes.

A trial with deficient total row rank can return zero throughout. For a full row rank trial, insert **one permanently disabled column** $`e_j`$ and complete it to a column basis using $`h-1`$ existing columns. Change coordinates and order to put this basis first, with $`e_j`$ first among them. The trial now has form $`[I_h\mid A]`$. Every enabled weight and rank is unchanged and the coordinate known to be missed becomes the first unit. Both $h$ and $`N+1-h`$ fit in $m$ since $`g\lt n`$. An auxiliary disabled column suffices for every possible location of the first dependence.

## Trace an annihilator from the sources

Use the stated trees with edge tails in rows. At outgoing roots supply the identity bits, padding with ones, and no second columns. At incoming roots take all identities and supply the extra bits at the second columns, padding with zeros. For every other vertex use just its second column, except that the outgoing leaf for each zero of the zero-padded $A$ gets just its identity. Consequently the number of high wires is $`M-h`$ plus the original weight.

Let $y$ annihilate all selected columns of the large matrix on the left. Incoming root coordinates and unused source coordinates are zero. Let $`\lambda`$ be its values at the used sources. Each selected source identity forces its value to vanish. A retained internal vertex $v$ has the equation

```math
y_v = \sum_{u\to v} y_u .
```

A deleted outgoing leaf instead has value zero. Acyclic order gives **one and only one** internal extension of the source values. Each outgoing path copies its root value up to the leaf, which gates the value by the programmed matrix entry. The crossing edge carries it to the incoming leaf. The two subtrees of any incoming split contain disjoint leaf lists with union the original list, so the predecessors of sink $k$ contribute exactly $`\sum_i\lambda_i A_{ik}`$ in total, including at odd splits. A selected second column at this sink forces this sum to vanish.

Thus restriction is a linear bijection from left annihilators onto those of the enabled small matrix. Nullities of the two transpose maps agree, giving identical rank deficiencies. The bijection preserves the first coordinate. A unit is missed exactly when some annihilator has value one there, by extending a basis of the enabled span. This proves the weight, rank and fixed-target claims for one copy, including the inserted low wire.

Each threshold of $T$ trial bits uses $`O(T^2)`$ binary gates by keeping the predicates for at least $k$ successes in each initial segment. Update by OR of the old predicate and the AND of the new bit with the old predicate for $`k-1`$. Constants handle the boundary. There are $h$ thresholds per full rank call, each with $T$ copies of the supplied separator at most. The preceding OR and AND selections cost at most a constant times the number of terms including constant leaves. Dualization changes no counts. Since $`N\le 2n`$, the total cost is

```math
O\!\left(2^g(n+1)^6 B(n,g) + 2^g(n+1)^7\right).
```

All samples are fixed for the circuit before any word is supplied. With $`n\ge2`$ a single absolute increase of the exponent absorbs the constants. In particular, selection does not enumerate positions of extra bits.

## Reproduction and scope

Run from the checkout root with Python 3.10 or later and the pinned Lean 4.19.0 toolchain with the sibling math checkout built.

```sh
d=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-bases
python3 -B "$d/controls.py"
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Factors.lean")
```

[Finite controls](controls.py) use integer vectors, exact ranks and no imported parent code.

* All four-column matrices in dimension two, targets, words and containing nonempty windows for gaps one to three gave 245,760 comparisons. These test the full family of forms before thinning. In dimensions three and four, 9,918 independent restrictions of spans of vanishing forms gave the predicted final-row behavior. Working with spans removes changes of basis.
* For $`(n,h,\mathrm{width}(A))`$ equal to $`(2,1,2),(3,2,2),(3,1,4),(4,2,4),(5,3,3)`$, all choices of $A$ and input bits gave 49,952 exact comparisons. These build the full sparse columns and compare weight offset, deficiency and membership of the first unit. Transposing the incidence convention on the first 800 comparisons produced 277 wrong deficiencies and 227 wrong target answers.
* For $`[e_1,e_2,e_3,e_3,0]`$ plus the spare zeros, every first dependence index occurs. The table gives exact counts over **all** completions. The lower count is the minimum forced acceptance across bases. The upper count is the maximum possible acceptance across deficient top words first failing at that prefix, taking constant zero for globally deficient trials. On full rank trials the test also reorders coordinates with the disabled unit and checks the actual large matrix.

| Gap | Prefix length | Completions | Lower count | Upper count |
|---:|---:|---:|---:|---:|
| 1 | 1 | 4096 | 1536 | 360 |
| 1 | 2 | 64 | 32 | 4 |
| 1 | 3 | 1 | 1 | 0 |
| 2 | 1 | 16384 | 6144 | 744 |
| 2 | 2 | 128 | 64 | 4 |
| 2 | 3 | 1 | 1 | 0 |

[Factors.lean](Factors.lean) checks the missed unit from a row relation (`missing`), unique extension for rules depending on earlier entries (`extension`), the induced equivalence with a test and a target observation (`restrictEquiv`), and the width bound (`space`). At trust zero the middle two declarations report `propext` and `Quot.sound`. The other two also report `Classical.choice`. The actual tree evaluation, application to rank and duality, counting, concentration and circuit assembly are hand arguments. The finite checks do not certify the asymptotic proof.
