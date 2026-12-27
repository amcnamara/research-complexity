# Affine colors let the observer recover a short name for the common position

**Supervisor candidate for [chain](../../../../../OBLIGATIONS.md).** Change just the coloring in the [pair construction](https://github.com/amcnamara/research-complexity/blob/9d20bcc38cae2f78083b45fe3da375358b599753/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-short-input/proof.md) to any nonconstant affine bit. Keep every compatible supplier array and every proposed observer map. For the larger chain message I get

```math
\min\max(p,q)=\log_2 N-\log_2\log_2 N+O(1).
\qquad (1)
```

This excludes every affine replacement as a witness of linear chain cost. The large balanced coloring in the [comparison of maxima](https://github.com/amcnamara/research-complexity/blob/f012bddf16a397321e30f68d955eb65bdaf2b0bc/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-short-input/transfer.md) has an additional property. Balance alone would allow all the replacements here. The argument does not decide whether a polynomial-size public description can give the linear obstruction.

## Contract

Use a sufficiently large power of two $N$, $s=N/4096$, $`k=N^2`$, $`F=\mathbb F_2^{10N}`$ and $`J=[N]^2`$. Write $E(A)$ for ordered pairs of distinct elements of $A$. Use binary linear algebra throughout. The supplier knows an $s$-set $S$ and a linear map $R$ from binary arrays indexed by $`[k]\times J`$ to $`F^J`$. For each $`j\in J`$ it satisfies

```math
c(D_j)= [j\in E(S)],\qquad
D_j=(R(e_{v,j})_j)_{v\in[k]},\qquad
c(t)=b_0+\sum_v\lambda_v(t_v),
```

where the $`\lambda_v`$ are fixed linear functionals on $F$, at least one nonzero. This coloring is balanced. The observer has $`u\in[k]`$, $`G\subseteq[N]`$, a table $V$ of $N$ bits and any linear map $W$ on the subspace

```math
H=\left\{z:\sum_{l\notin E(G)}z_{u,l}=0\right\}
```

with the same output space. The reader knows $i$. On precisely the triples with $`i\in S\cap G`$ return $`V_i`$ if $`W=R|_H`$ and $`|S\cap G|=1`$, otherwise zero. This is exactly the pair task since on a true restriction the observer can read all diagonals in $E(G)$ and detect multiple hits. Only the observer sees the supplier's $p$ bits. Only the reader sees the observer's $q$ bits. Charge fixed lengths including control. Public descriptions and local work are free, with no side channel. Public coins follow each fixed legal triple, which must get success at least $2/3$.

## The message

For any integer $`l\ge0`$ and any power of two $`q\ge1`$ with $`2^l q\ge 16N`$, take $p=38+l$.

* Use 24 independent copies of the [one-bit restriction test](https://github.com/amcnamara/research-complexity/blob/9d20bcc38cae2f78083b45fe3da375358b599753/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-short-input/proof.md). For a uniform ambient vector and a uniform binary linear functional on the output, transmit the functional on the true output. Compare with the proposal only if the vector belongs to $H$. Each false restriction is caught with probability at least $1/8$ per copy by the codimension, nonzero difference and random functional. The failure bound $`(7/8)^{24}`$ is below $1/16$. A true restriction always passes.
* Independently draw $`2^{14}`$ public uniform positions with replacement. Send 14 bits naming the first draw $r$ belonging to $S$, using the first draw by default. Failure has probability at most $`e^{-4}\lt 1/16`$.
* For each of $l$ independent coordinates draw public independent fair bits $`a_{ij}`$ for all $`i\ne j`$. Send one bit per coordinate as specified below. The supplier sees neither $G$ nor $u$.

Send the all-zero report on rejection or a detected multiple hit. On a true restriction with a singleton hit and a successful choice of $r$, if $`r\in G`$ then $r$ is the answer position. If $`|G|=1`$ its sole element is the answer position. In either case fill every report cell with the corresponding table bit. It remains to treat $`r\notin G`$ and $`|G|\ge2`$.

## One coordinate by projection

Let $`e_j`$ be the unit vectors on the label set $J$, and let $`e_v(z)`$ place a vector $z$ on that set in slot $v$, with zero elsewhere. Define

```math
z_i=\sum_{j\ne i} a_{ij}(e_{(i,j)}+e_{(i,i)}),\qquad
d(z)=\sum_{j\notin E(G)}z_j,\qquad
t_i=d(z_i)=\sum_{j\ne i}a_{ij}[(i,j)\in E(G)].
```

The repeated pair makes the normal bit exactly the indicator of exposure for each summand. The supplier sends

```math
C=\sum_{i\ne r}\sum_v \lambda_v\big(R(e_v(z_i))_{(r,i)}\big).
```

The observer computes the same sum $C'$ with $W$ and with $`z_i`$ replaced by $`z_i+t_i e_{(r,i)}`$. This is legal for **every** slot. Indeed $`d(e_{(r,i)})=1`$ since $`r\notin G`$. The true restriction gives

```math
C+C'+b_0\sum_{i\ne r}t_i
=\sum_{i\ne r} t_i c(D_{(r,i)})
=\sum_{i\ne r} t_i[i\in S]=t_I,
```

where $I$ is the unique common position. The second equality uses $`r\in S`$. The last uses $`t_i=0`$ outside $G$. The other rows may have arbitrary entries away from the diagonal.

Write $`T_i`$ for the resulting $l$-bit name. For fixed $G$ of size at least two the names of its members are independent and uniform, because each coordinate sums a nonempty set of independent bits from its own ordered row. The observer has $`T_I`$ and knows every $`T_i`$ in $G$. The reader need not know these names.

Independently assign each position $i$ a public uniform cell $`B_i\in[q]`$. For each cell send the table bit of the least member of $G$ in that cell whose name equals $`T_I`$, or zero if absent. The reader returns the bit at $`B_I`$. Each other member collides in both name and cell with probability $`2^{-l}/q`$. Thus collision probability is at most $`N/(2^l q)\le1/16`$ for this fixed target. Including the preceding failures gives error at most $3/16$. All default cases have fixed length. With $`m=\log_2 N`$, choose $`q=2^{\lfloor\log_2 m\rfloor-1}`$ and $`l=m+4-\log_2 q`$. Then $`m/4\le q\le m/2`$, proving the upper bound.

## A common observer view forces the tradeoff

Fix $u$ with $`\lambda_u`$ nonzero and a block $b$ with $`\lambda_u(b)=1`$. Fix $`|G|=N/2`$ and $s-1$ positions outside it. For $`i\in G`$ adjoin $i$ to those positions to get $`S_i`$. Choose one map $`R_0`$ with every diagonal color zero, possible by disjointness of the diagonal blocks. In output row $`j\in E(S_i)`$ add to $`R_0(z)_j`$ the block

```math
b\sum_{l\notin E(G)} z_{u,l}.
```

All these changes vanish on $H$. Each changes its diagonal color to one because $`E(S_i)`$ misses $E(G)$. Thus the very same $`W=R_0|_H`$ is valid for all targets $`i\in G`$, with the required answer $`V_i`$.

At each tape value concatenate the observer responses to all $`2^p`$ possible supplier messages, padding unused ones. This depends on the table but serves every target. A decoder knowing $i$, the tape and the fixed family can compute its supplier message without the table. On a fair independent table, the concatenation must therefore obey

```math
2^p q\ge (1-H_2(1/3))\,N/2.
\qquad (2)
```

Here $`H_2`$ is binary entropy. Given the tape and concatenation the conditional entropy of each target bit is at most the entropy of its prediction error, at most $`H_2(1/3)`$. Sum these upper bounds and use independence before seeing the concatenation. This proves (2) for arbitrary public coins. If both lengths are at most $m$, taking logarithms gives $`p\ge m-\log_2 m-O(1)`$. Larger lengths already suffice for the converse.

## Verification

[The replay](affine_pairs.py) checks 8,192 scalar projections, 4,608 small two-slot identities with every nonconstant affine bit on two binary inputs, 28 collisions in 64 choices of names and cells, and 96 row checks for the common view. These use small blocks and sets to test identities. [Lean](AffinePairs.lean) proves the projection, single linear comparison and cancellation outside the unique hit. Only `propext` appears in the printed assumptions. The encoding, aggregation, probabilities and entropy lower bound are hand arguments. Independent review and priority remain open. This concerns the specified pair task only.

```sh
base=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports
python3 -B "$base/affine_pairs.py"
"$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" --trust=0 -DwarningAsError=true "$base/AffinePairs.lean"
```
