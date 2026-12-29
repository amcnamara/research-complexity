# The two directions share one width budget

**MERGE · reuse · hand proof, pending review.** Work throughout with [equation (1)](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md#the-sufficient-statement) at $M=16P$, $h=g$, $m=M+2g$, $`16\le g\le\log_2 P`$. In particular the augmented binary matrix $`C=[B\mid t]`$ on $2M+1$ columns has full row rank, both minimum supports above $M/32$, and every subset $J$ has rank at least $`\min(m,|J|)-P-3g-\lceil3\sqrt M\rceil`$. The promise on the ordinary mask $T$ is

```math
 M\le |T|\lt M+g,\qquad g\le d=|T|-r\le7g,\quad
 r=\mathrm{rank}(B_T),\quad e=m-r .
```

The required bit is $`f=[t\in\mathrm{span}(B_T)]`$. We use globally increasing Boolean outputs, with arbitrary monotone completions away from their stated promises. The robustness quantifier is important. A fixed combiner must work for **every simultaneous choice** of completions. This is the local oracle convention of [Krajíček and Oliveira](https://arxiv.org/abs/1704.06241) specialized to strips. There is no bound on the number or overlap of strips, or on their share of the input pairs. Only an explicit supplier can turn an upper bound in this model into physical gates.

## Sharp threshold for ordinary and dual decisions

In the first model give the receiver every increasing Boolean function of $d,r$ for free, in particular every allowed weight, nullity and rank threshold. Each other wire is a positive decision required to equal $f$ on the promise intersected with an interval of at most $p$ consecutive values of $d$, or at most $q$ consecutive values of **marked rank**

```math
 a=\mathrm{rank}([B_T\mid t])=r+1-f .
```

A zero width gives no such decisions. Equivalently the second type uses the nullity of the actual marked dual on the complementary mask. A dual representation has kernel the row space of $C$. Among row functionals zero on $`B_T`$, the condition of also killing $t$ cuts the dimension by $1-f$. A functional zero on $`B_T`$ and one on $t$ exists exactly for $f=0$. Thus its nullity on ordinary $`\bar T`$ is $m-a=e-1+f$, and the dual mark is spanned exactly for $1-f$. Syntactically exchanging AND with OR and the two constants throughout a dual decision gives a positive circuit on $T$ with the desired signs. It costs the same size for a separate copy. This does not give an input complement for free, nor does it put the dual matrix itself in the specified class.

**Claim.** Such receivers suffice for every instance, without raw inputs, exactly when

```math
                       p+\max(q-1,0)\ \ge\ g .                         \qquad (2)
```

If the second decisions are instead promised on $q$ values of **unmarked** rank $r$ (equivalently corank $e$), the criterion is $`p+q\ge g`$. In particular, combining both directions really can halve the largest required width. Unlimited single-level tests in both directions fail as $g$ grows.

For each possible pair $`d_0,r_0`$ of a positive input include a term requiring

```math
  d\ge d_0,\qquad r\ge r_0,\qquad
  Q_{[d_0,d_0+p)},\qquad R_{[r_0,r_0+q)} .
```

Use all numerically possible pairs and omit an empty type. Take their OR. A positive input satisfies its own term since $a=r$. On a negative passing the two guards put $`i=d-d_0`$, $`j=r-r_0`$. Both are nonnegative and $`i+j\le g-1`$. By (2), $`i\lt p`$ or $`j+1\lt q`$. In the first case the ordinary decision must reject, and in the second the marked-rank decision must reject. The unmarked version uses $j$ in place of $j+1$. This works with arbitrary errors outside the promised strips. It costs $`O(g^2)`$ binary gates **plus** the actual joint price of the $O(g)$ different guards and strip outputs. Reusing each wire along the other coordinate is essential to this count. For instance $`O(P^6)`$ per distinct output would suffice. This accounting includes no implementation of a guard yet.

For the converse let $i=p$ and $`j=\max(q-1,0)`$, using $j=q$ for unmarked rank. Suppose $`i+j\lt g`$. We exhibit one admissible matrix with a positive $X$ of weight $M$, nullity $g$, and a negative $Y$ of weight $M+i+j$, nullity $g+i$, rank increased by $j$. Every free wire is ordered from $X$ to $Y$. For a query at increasing coordinate $c$ on $[l,u]$ take the global extension

```math
                   [c\gt u]\ \lor\ \big([c\ge l]\land f\big).            \qquad (3)
```

All these extensions are simultaneously increasing, including on the gap. No strip contains both endpoint coordinates. If the query can give one at $X$, it gives one at $Y$. Every positive circuit on the wires is then ordered the wrong way. This proof also permits arbitrary additional increasing functions as the promised answers, each localized to one such strip, using that function in (3). The same monotonicity argument even allows only a subset of each strip to carry requirements. Negative uses of a promised output would invalidate the argument and the physical model.

## One matrix, both signs

Here and below, use $K$ forced ordinary unit columns and an arbitrary fixed small system on the remaining $m-K$ rows. Add independent uniform top $K$ coordinates to every column of that system, including the mark, and $F$ independent uniform disabled columns on all rows to reach $2M$ ordinary columns. The units are always enabled in the test. After contraction the exact small system remains. All choices of its mask use the **same** matrix.

For clarity the sufficient estimates from the [middle interval construction](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md) are as follows. They require no randomness of the fixed bottom. Suppose $`K\ge2M/3`$, $`m-K\le P+3g`$, $`m-K-F\le-M/2`$. With $`b=\lceil3\sqrt M\rceil`$, the respective bad probabilities are at most

```math
      2^{M/3-K},\qquad 2^{M/3+m-K-F},\qquad 4\cdot2^{2M+1-b^2}.
```

Indeed there are fewer than $`2^{M/3}`$ subsets through size $M/32$ eventually by the binomial bound. Each nonempty such sum either consists of units alone or has uniform top. For each short pattern on units and disabled positions, at most $`2^{m-K}`$ functionals have the prescribed unit bits, and each nonzero one realizes the disabled pattern with probability $`2^{-F}`$. This also excludes row rank loss. After eliminating the selected units in any column subset, the remaining top rectangle is uniform. A loss of $b$ from the smaller dimension $l$ requires one of at most $`4\cdot2^{b(l-b)}`$ kernel subspaces of dimension $b$ on that side, each killed with probability at most $`2^{-bl}`$ (impossible if $`l\lt b`$). This count follows by dividing ordered independent lists by the number of bases, using $`\prod_{i=1}^b(1-2^{-i})\ge1/4`$. Union over the subsets gives the third estimate and rank at least $`\min(K,|J|)-b`$. This proves all three global hypotheses simultaneously.

For the pair above take $K=M-g-1$. Use two ordinary columns with bottom values the first and second coordinate vectors, mark the first vector with a separate column, and supply $2g-1$ zeros and $g-1$ further fresh unit directions in the bottom system. This fits in $3g+1$ rows and leaves $F=M-2g+1$. The three estimates apply for all sufficiently large orders. Besides the forced units let $X$ use the first vector and $g$ zeros. Let $Y$ use the second, $g+i$ zeros and $j$ fresh directions. Only $X$ spans the mark. This single contraction realizes all required choices.

* On comparable masks adding a column raises one of $d,r$ by one and leaves the other unchanged. A positive followed by a negative is impossible on an inclusion chain. Here the negative bottom with the second vector extends by arbitrary runs of both increments through the window. Adding the first vector instead changes the sign, increases rank and keeps $a$ fixed. Raw comparability must be distinguished from order of observed data.
* At equal weight, exchanging just the two vectors gives identical $d,e$ on opposite signs. Replacing the first by one more zero instead raises **both** $d,e$ by one. The rank guard can now reject in that direction. The obstruction needs the ordered pairs above, including the tie when $i=j=0$.

The simple pair is easily separated by one raw bit. The next result avoids drawing any cost conclusion from that pair.

## Raw gates must carry a smaller full instance

Give the combiner direct access to **all** raw inputs as well. Count its binary gates, even those taking mixed inputs or reusing earlier side information. Give it the strip and threshold outputs free. For **any** smaller instance of (1), at order $`P'\le P/64`$ and width $`16\le w\le\log_2 P'`$, suppose

```math
       i+j+14w\le g,\qquad i=p,\qquad j=\max(q-1,0) .                 \qquad (4)
```

There is an instance at the large parameters on which every robust combiner yields an ordinary positive solution to the smaller instance with **no more than its own counted gates**. For unmarked intervals use $j=q$. In particular for any fixed relative deficit in (2), take $P'$ a fixed fraction of $P$ (round down to a permitted order), $`w=\lfloor(g-i-j)/14\rfloor`$. This retains growing width of the same order and the same polynomial degree. This is a transfer between worst cases. It does not establish a numerical lower bound for the smaller problem.

Write $n=16P'$, and include the entire smaller augmented matrix in the bottom system, along with padding. Set

```math
 A=g-w,\qquad K=M-n-A,\qquad Z=i+6w,\qquad H=j+7w .
```

Enable the $K$ units and $A$ bottom zeros for both signs. Put $Z$ further bottom zeros and $H$ further independent bottom directions in the same system. These last $Z+H$ columns are off for the positive tests and on for the negative tests. They are separate from all $2n$ variable positions and the mark. Indeed $`K+n+2w+H\le M+2g`$, $`m-K=n+3g-w\le P+3g`$, and $F=M-n-Z-H$. The preceding estimates hold. The forced units remove the random top, so the new answer equals the old one for both settings of the extra padding.

On the smaller promise the nullity ranges from $w$ to $7w$, rank from $n-7w$ to $n-1$. The new weights range from $M$ through at most $`M+w-1+Z+H\le M+g-1`$. Nullities range from $g$ through at most $`g+6w+Z\le7g`$. From **every** positive in the first setting to **every** negative in the second, the nullity increases by at least $i$, rank by at least $j$, marked rank by at least $j+1$. The two smaller masks need have no inclusion relation.

Choose (3) simultaneously. For each side wire, including the extra padding inputs and the free thresholds, its maximum over these positives is at most its minimum over these negatives. Freeze the wire to any constant in between (one-sided requirements suffice for empty families). On each positive this can only increase the output and on each negative can only decrease it, leaving the correct answer on both. The remaining circuit uses just the smaller raw mask. In particular **no test needs to know the sign to wire the padding**. The two settings occur only in the proof. This conclusion also applies when all the promised answers are separately wired from one DAG, provided the combiner is correct using only their contracts. Any additional internal wires used by the receiver must be charged or separately justified.

The same proof permits arbitrary extra queries with their own increasing coordinate and increasing answer whenever the minimum coordinate on the negative family minus its maximum on the positive family is at least the query width. For example one can increase $i,j$ in (4) to $p+2b,q+2b$. Then all intervals of widths $p,q$ on globally increasing coordinates differing from $d,r$ respectively by at most $b$ on both groups are covered, with their increasing thresholds. This includes arbitrary right sides and all prefixes appending at most $b$ rows to the original matrix for ordinary nullity, or adjoining at most $b$ columns for rank. For complementary nullity use its **negative** as increasing coordinate, allowing a fixed additive offset. A row or column changes rank by at most one, so this variant can protect an additional growing perturbation budget. It does not cover unrestricted new coordinates, or a proof that relies on correlated off-strip behavior.

## Verification boundary

[Strips.lean](Strips.lean) checks the two-width arithmetic, the interval gap, the padding rectangle and the final monotone substitution. With Lean 4.19, trust zero and warnings as errors, the printed axioms are `propext` and `Quot.sound`, with `Classical.choice` also in `crossing`, `padded` and `freeze`. The linear algebra, probabilistic construction and circuit interpretation above are hand proofs. [strips.py](strips.py) checks the two-row four-column toy with all 240 augmented full-rank matrices at a fixed nonzero mark, 19,440 comparable cases and 11,662 ordered positive-negative pairs. Of these, 1,500 raise nullity and corank at equal weight, and 708 tie both at equal weight. It also checks 40,018 width budgets and 15,776 padding corners. The small matrices test the algebra only. The support conditions use the separate large-order proof.
