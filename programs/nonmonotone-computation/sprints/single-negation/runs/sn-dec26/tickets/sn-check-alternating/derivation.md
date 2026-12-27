# Extracting a decision from two errors or a cover

This is my derivation from the assigned statement, written before reading the linked proof. I used the full cube and arbitrary positive circuits with fan-out. The cost counts physical binary AND and OR gates. Constants, wires and identified inputs are free. All choices below are nonuniform. For increasing nonconstant $f$ the two constant words have opposite answers, so we can realize any fixed outer bit at no cost.

## The two tests

Use the four circuits and budgets of the question, with $`m=a+b+1+d`$. Put

```math
 A(X)=U(P(X)),\qquad B(X)=\neg V(Q(\bar X)).
```

Both are positive at cost at most $`2c`$ each. Use the duals of the two circuits in the second test, exchanging AND with OR and zero with one. There is no inversion to pay for. Bounding each constituent separately by $c$ is safe even if the joint price allows sharing. The short witnesses and positivity give $`B\le F\le A`$ throughout the cube.

Here is what an erroneous answer implies.

* If $`F(L)=0`$ and $`A(L)=1`$, then $`|P(L)|\ge a+1`$. Otherwise the entire set $`P(L)`$ and the short rejecting witness inside $`Q(\bar L)`$ violate the intersection condition.
* If $`F(H)=1`$ and $`B(H)=0`$, then $`|Q(\bar H)|\ge b+1`$ by the reversed argument. Disjointness yields $`|P(H)|\le m-b-1=a+d`$. Equality of the two banks after complementation is unnecessary.

In particular the naive tests can fail on long supports. The counts are of distinct **label indices**, including separate indices driven by the same wire.

## When both errors occur

Suppose the two errors above have $`L\le H`$, and there is a substitution $`X(z)`$ of constants and input wires between them satisfying $`F(X(z))=f(z)`$ everywhere. By positivity the only labels that can vary are

```math
 D=P(H)\setminus P(L),\qquad |D|\le d-1 .
```

The case $`d=0`$ already contradicts the counts. For $`d=1`$ no label can vary, which cannot represent a nonconstant answer. To see why and to handle all larger differences, define a function on **all** subsets $S$ of $D$ by

```math
 h(S)=1\quad\Longleftrightarrow\quad
 \exists I\subseteq P(L)\cup S,\quad |I|\le a,\quad U(I)=1.
```

This function is increasing. On the realized variable labels it accepts every required one by coverage. At any required zero an accepting $I$ would miss a short rejecting $J$ and contradict intersection. This uses the condition on short sets even when the sets are off the bank image.

Tabulate $h$ as a positive circuit. With no labels the answer is constant. With $j$ labels use the zero restriction OR the last bit AND the one restriction. This works by monotonicity and costs at most $`2(2^j-1)`$ gates by induction. The bank $P$ after substitution costs at most $c$. For $`j\le d-1`$ the sum is at most $`c+2^d`$. No cost for evaluating $U$ is hidden in this bound. Its truth values specify the finite table nonuniformly, and the table circuit itself is paid for.

## The three-word operation and the square

Start with $`G(u,v,w)=u\lor(v\land w)`$. Write $0$ and $1$ for constant words where appropriate.

1. Since $`F(x,0,0)=f(x)`$, either $`A(x,0,0)`$ decides $f$ or choose a false word $x$ on which it gives one.
2. With that fixed $x$, we have $`F(x,y,1)=f(y)`$. Either $`B(x,y,1)`$ decides $f$ or choose a true $y$ on which it gives zero.
3. Both errors now bracket $`X(z)=(x,y,z)`$, between $`L=(x,0,0)`$ and $`H=(x,y,1)`$. The free word computes exactly $f$. Apply the preceding table bound.

For the square keep one free position in the first row and two in the second row. Set the rest of those rows to ones and every other row to zeros. This realizes the three-word operation for every $`r\ge2`$, including the case of exactly two rows. Make this substitution **before** the two error tests. The original witnesses remain valid at every substituted input, regardless of how the banks mix the blocks. Thus each of the two assigned comparisons follows separately from $`\max\{2c,c+2^d\}\le 2c+2^d`$.

## An arbitrary mixed outer function

Assume $G$ is nonconstant and increasing, and is neither AND nor OR on any subset of the coordinates. Its true sets have at least two distinct minimal members, since a unique minimal member gives AND. Some minimal true set $T$ has size at least two, since otherwise the answer is OR. Let $R$ be another, and fix $`i\in T\setminus R`$. This is possible by incomparability. No relevance assumption on the other coordinates is needed.

Form $`X(x,y,z)`$ by putting $x$ in every block of $`T\setminus\{i\}`$, $z$ at $i$, and $y$ elsewhere. Let $`D_1`$ and $`D_0`$ denote the true and false words for $f$. Use the following three facts.

* For $`x\in D_1,y\in D_0`$, changing $z$ gives $`F(X(x,y,z))=f(z)`$ by minimality of $T$.
* For fixed $`x\in D_1`$, the row test $`A(X(x,w,0))`$ accepts every true $w$. The active coordinates contain $R$.
* For fixed $`y\in D_0`$, the column test $`B(X(w,y,1))`$ rejects every false $w$. Only $i$ is active and its singleton is a proper subset of $T$.

In the table of all $`(x,y)\in D_1\times D_0`$, mark a pair for its row if the row test rejects $y$, and for its column if the column test accepts $x$. Both marks may hold. A pair with neither mark gives both errors around the free word $z$ and hence the bound $`c+2^d`$.

Suppose every pair has at least one mark. Keep sets of surviving rows and columns, initially all of each. As long as both are nonempty, some row marks at least half the surviving columns or some column marks at least half the surviving rows. Otherwise summing the two kinds of marks gives fewer than the number of pairs. Select such a line and delete the opposite indices it marks. The product of the remaining counts drops by at least a factor of two at each step. It starts below $`2^{2n+1}`$, so at most $`2n+1`$ choices suffice to empty one side.

If the columns run out, AND **only** the chosen row tests. They accept every true word, and each false word was rejected when its column was deleted. If the rows run out, OR **only** the column tests by the dual argument. A circuit using $j$ chosen tests costs at most $`2cj+j-1`$. Thus this case gives at most $`(2n+1)(2c+1)`$. Taking the maximum over the two cases proves the general bound at every length. No external quantitative premise or assumption of independent bank outputs enters the derivation.

## Checked finite selection lemma

[Choose.lean](Choose.lean) treats arbitrary finite row and column sets and two relations. The theorem `half` proves the deletion step by double counting the unmarked pairs for each relation. The theorem `select` proves by induction that a product strictly below $`2^p`$ gives a cover by at most $p$ rows or by at most $p$ columns, including empty sides. The theorem `cube` specializes to side sizes at most $`2^n`$. The proof allows double marks. The reported axioms are `propext`, `Classical.choice` and `Quot.sound`. The interpretation by circuits, the interval construction and the gate counts above are hand arguments.

```sh
s=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26
d=$s/tickets/sn-check-alternating
p=$s/tickets/sn-alternating-copies
pg=programs/nonmonotone-computation
set -eo pipefail
root=$PWD
export PATH="$HOME/.elan/bin:$PATH"
cd ../math
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
lean -t0 -DwarningAsError=true -j 2 --root="$root/$d" "$root/$d/Choose.lean"
```
