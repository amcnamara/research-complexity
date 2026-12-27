# Independent check of one Hamming approximation for all shifts

**Confirmed.** Fix $`N\ge1`$ and $`0\lt\alpha\lt1`$. Let $H$ be Hamming distance on all ordered pairs of binary words of length $N$ and $J$ the all-ones matrix. One real matrix $C$ and one list of nonnegative outer products work for every $`0\lt\epsilon\le1`$, before choosing any predicate. At $`\epsilon=1`$ the construction uses no single-bit terms. On distinct words the approximation exceeds $`H-\epsilon J`$ by between zero and $`\epsilon\alpha`$, with zero error at distance one.

I reviewed only the assigned statement at `3ac7fd3c4666e987337caa63d5821bc6addb690e` in [tree.md](https://github.com/amcnamara/research-complexity/blob/3ac7fd3c4666e987337caa63d5821bc6addb690e/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-universal/tree.md), [common.py](https://github.com/amcnamara/research-complexity/blob/3ac7fd3c4666e987337caa63d5821bc6addb690e/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-universal/common.py) and [Merge.lean](https://github.com/amcnamara/research-complexity/blob/3ac7fd3c4666e987337caa63d5821bc6addb690e/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-universal/Merge.lean). All three SHA-256 digests match the [review record](../../results/bt-review-five.json). The frozen disclosure includes my earlier context, grid and two depth reviews, the program's Hamming rank leads and familiarity with parity, interpolation and rank. I had not seen this proof.

## One draw must cover all differences

Let $`n=2^{\lceil\log_2 N\rceil}`$, $`\beta=\min(\alpha,1/16)`$, $`s=\lceil4/\beta\rceil`$ and take the least power of two $`q\ge1+16/\beta`$. Pad the words with zeros. Use binary vectors of dimension $`\log_2 q`$ as labels. At a node spanning $b$ bits keep a list of $M=sb$ linear maps. Every nonzero difference must vanish in at most $`\beta M`$ positions. Every unit difference must survive in all positions.

Use a balanced binary tree. At a leaf repeat one linear injection $s$ times. At a merge double each child's list. Pair the lists by a uniform permutation, transform each right label by its own independent uniform invertible linear map, and add. For a difference confined to one child the zero fraction is preserved exactly. This takes care of all unit differences. It is safe to test even the padded coordinates.

**Independent test of the pairing.** Fix the two child lists and a difference nonzero on both sides. Let $A$ and $B$ be the zero positions on the left and right before pairing. Write $Z$ for the zero positions in the parent. For every subset $R$ of positions,

```math
\Pr(R\subseteq Z)\le\prod_{i\in R}p_i,\qquad p_i=\begin{cases}\beta&i\in A,\\[0pt]1/(q-1)&i\notin A.\end{cases}
```

The partners of $`R\cap A`$ must all lie in $B$. After $j$ successful draws the next probability is $`(|B|-j)/(M-j)\le\beta`$, stopping at zero if there are too few partners. Condition on any permutation satisfying these requirements. For each remaining required position a zero right label makes cancellation impossible. A nonzero right label has uniform image on the nonzero vectors because any two nonzero vectors extend to bases. The transformations are independent even for identical list entries. This yields the joint bound despite dependence between partner choices.

Summing over subsets gives a single moment estimate.

```math
\mathbb E\,2^{|Z|}=\sum_R\Pr(R\subseteq Z)\le\prod_i(1+p_i)\le\exp\left(\sum_i p_i\right)\le4^b.
```

Indeed $`\sum_i p_i\le\beta^2 M+M/(q-1)\le\beta M/8\le b`$, using $`4\le\beta s\le4+\beta`$. By linearity there are at most $`2^b`$ differences to test. If every draw lost at least $4b$ positions on some two-sided difference, the sum of the powers of two would always be at least $`2^{4b}`$. Its expectation is at most $`8^b`$, a contradiction. Fix a successful draw. Then $`|Z|\lt4b\le\beta M`$ for all two-sided differences at once. The argument applies at each parent with its previously fixed children. Neither the word pair nor the predicate is needed to choose the tree.

The pin's two-tail argument passes the rounding check too. With $`k=\lceil\beta M/2\rceil`$, two counts below $k$ sum to at most $`2(k-1)\lt\beta M`$. Both tail bases are bounded by $`e/8\lt1/2`$ and $`k\ge2b`$, giving a union bound strictly below one for every internal node.

## Counting nonnegative products

For one pairing, let $u$ and $v$ be the differences between row and column labels on its two children, with the right transformation already applied. The local amount to pay is

```math
[u\ne0]+[v\ne0]-[u+v\ne0].
```

A direct two-equation count checks the normalization. If either difference vanishes, no binary linear functional $`\chi`$ takes value one on both. For equal nonzero differences there are $q/2$ such functionals. For distinct nonzero differences there are $q/4$ because the two vectors are linearly independent over $`\mathbb F_2`$. Multiplying these counts by $4/q$ gives respectively zero, two and one, precisely the three possible local amounts.

For each nonzero $`\chi`$, split the simultaneous disagreements into four rectangles. Each selects a specified pair of bits on the row labels and the complementary pair on the column labels. This gives four nonnegative outer products per functional, regardless of $q$. Every nonempty rectangle requires a mismatch in **both** child blocks. Hence no individual paid term leaks onto a diagonal or a distance-one entry, even after padding.

Write $`D_v`$ for mean label disagreement at a node. Equal duplication, bijective pairing and invertibility give the average local amount $`D_{\rm left}+D_{\rm right}-D_v`$. At a node of span $b$ each rectangle therefore has weight $`4/(qsb)`$. The averages telescope to $`H-D_{\rm root}`$ because the leaf disagreements sum to $H$. There are $n/b$ nodes of this span, so each level uses $sn$ pairings. Counting even repeated terms separately gives at most $`4(q-1)sn\log_2 n`$ outer products.

## Ordinary rank and simultaneous shifts

Let $`C=J-D_{\rm root}`$, the mean of the $sn$ root label equality matrices. Diagonal entries are one. The list invariant gives $`0\le C(x,y)\le\beta\le\alpha`$ off the diagonal, and zero on neighbors.

For an independent ordinary-rank check fix any reference label $z$. For any row and column labels $a,c$,

```math
[a=c]=\frac1q+\sum_{j\ne z}\left([a=j]-\frac1q\right)\big([c=j]-[c=z]\big).
```

Adding the omitted term changes nothing. The centered row entries sum to zero, so the sum reduces to $`[a=c]-1/q`$. All maps can share one constant column. This gives $`\mathrm{rank}(C)\le1+(q-1)sn`$, including for repeated maps and for restrictions missing entire label fibers. The centered factors have signs and serve only to bound ordinary rank.

Append to the merge list the two oriented mismatches at each of the $N$ original bits. Give each appended term weight $`1-\epsilon`$ and each merge term its unit-shift weight times $`\epsilon`$. Both weights are nonnegative, and the sum is

```math
(1-\epsilon)H+\epsilon(H-D_{\rm root})=H-\epsilon J+\epsilon C.
```

The list has at most $`4(q-1)sn\log_2 n+2N`$ terms. At $`\epsilon=1`$ all appended weights vanish. If $N=1$, then $n=1$, $C$ is the identity and $H=J-C$, so the unit-shift matrix is zero. Restricting the row and column factors to any predicate's full yes and no sets preserves the identity and can only delete nonzero terms. Empty classes cause no exception.

## Replay and coverage

Run from the repository root with Lean 4.19.0 and the built mathlib revision `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -eo pipefail
rev=3ac7fd3c4666e987337caa63d5821bc6addb690e
tickets=programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets
export LEAN_PATH="$(python3 -c 'from pathlib import Path; print(":".join(str(d.resolve()) for d in Path("../math/.lake/packages").glob("*/.lake/build/lib/lean") if d.is_dir()))')"
for file in Rank.lean CommonDraw.lean; do
  (cd lean && ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true --stdin) < "$tickets/bt-review-five/$file"
done
git show "$rev:$tickets/bt-universal/Merge.lean" | (cd lean && ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true --stdin)
git show "$rev:$tickets/bt-universal/common.py" | python3 -B -
python3 -B "$tickets/bt-review-five/rectangles.py"
```

The pinned four Lean declarations cover the local binary identity, its sum given the character counts, level cancellation and interpolation. [CommonDraw.lean](CommonDraw.lean) checks the moment and existence of one outcome for all tests from the stated joint inequalities and their numerical budget. [Rank.lean](Rank.lean) checks the real factorization for arbitrary row and column labelings. All seven declarations passed with only `propext`, `Classical.choice` and `Quot.sound`. The permutation law, its application up the tree and the full correspondence between tree positions and charged rectangles remain hand arguments.

The pinned Python replay passed on four, seven and eight bits. [rectangles.py](rectangles.py) independently enumerates actual row and column supports, counts nonempty products with multiplicities before merging equal supports, and checks the constant and linear coefficients in the shift on every entry. It tests all 276 predicate restrictions through three bits, including both constant predicates at each length. The four-bit trees deliberately allow some two-bit differences to collide. In the four-bit case the collision fraction reaches $1/16$.

| Original bits | Tolerance | Nonzero merge products | Unit-shift budget | Predicate cuts tested |
|---|---|---:|---:|---:|
| 1 | $1/16$ | 0 | 0 | 4 |
| 2 | $2/3$ | 65,536 | 261,632 | 16 |
| 3 | $3/50$ | 278,528 | 1,095,584 | 256 |
| 4 | $1/16$ | 432,128 | 1,046,528 | Full cube only |

A separate eight-position example tests all 256 subset bounds with a toy alphabet of four labels. The two left zero positions both receive zero partners with probability $1/28$, below the independent estimate $1/16$. The script also checks exact overlap moments at the proof constants for spans two and four.

The correction may be positive on distinct words. The review does not establish a factorization of the uncorrected shifted distance on arbitrary predicate rectangles. It makes no claim about an efficient algorithm to select the lists, later revisions or priority.
