# Exact endpoint for binary linear maps

**Confirmed.** Let $`m,N\ge1`$ and $`A\in\mathbb F_2^{m\times N}`$. On the entire square of $N$-bit words put $`D(x,y)=H(x,y)-H(Ax,Ay)/m`$, with ordinary Hamming distances. The following choices suffice for the constants in the question.

```math
\mathrm{rank}_+(D)\le4200(N+m)\log_2(2m),\qquad \text{bits per numerator or positive denominator}\le12\log_2(2m).
```

This is an existence statement for exact nonnegative outer products. No evaluation cost is charged. I checked equation (1) and its precision assertion in [endpoint.md](https://github.com/amcnamara/research-complexity/blob/5166a188f680c2e9bab9a9251c8bf4b05a683532/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-linear/endpoint.md) at `5166a188f680c2e9bab9a9251c8bf4b05a683532`, including [the pinned Lean checks](https://github.com/amcnamara/research-complexity/blob/5166a188f680c2e9bab9a9251c8bf4b05a683532/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-linear/Endpoint.lean) and [Python replay](https://github.com/amcnamara/research-complexity/blob/5166a188f680c2e9bab9a9251c8bf4b05a683532/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-linear/endpoint.py). The [review record](../../results/bt-review-nine.json) stores the prior exposure, adverse test and directory pin. The three orbits files were tracked by hash only. No other multiplier, application or priority claim is assessed.

## The frozen collision test

I knew earlier parity and label constructions and a threshold margin argument. Charging each parity independently could cost order $`mN`$. A full column is especially restrictive, since changing just that coordinate makes $D$ zero and every single nonnegative product must vanish there. For two changed columns the output distance is the distance between the columns, so near complements and near copies test different ends of the same identity.

For any bit maps whose two disagreements are $u,v$, the disagreement after XOR is $`u\oplus v`$. The excess $`u+v-(u\oplus v)=2uv`$ uses four products, one for each ordered two-bit state on the row paired with the opposite state on the column. Summing along a prefix cancels all intermediate disagreements, even when the compared words coincide.

Let $c$ be parity on the inputs with column weight strictly above $`m/2`$. Flip precisely those columns to get $B$, and write $`d_c=[c(x)\ne c(y)]`$ and $`H_B=H(Bx,By)`$. The same bit $`c(x)`$ is added to every output of $Bx$ to recover $Ax$. Thus

```math
mD=(1-d_c)(mH-H_B)+d_c\big(m(H-d_c)+H_B\big).
```

Each mask is the sum of the two oriented products of bit indicators for the allowed pairs of control values. Applying it doubles the list at most. The prefix argument and two orientations for every unused coordinate give at most $`4N`$ terms for $`H-d_c`$, including empty support. There are at most $`2m`$ for $`H_B`$. A full column becomes zero in $B$, and the prefix leaves no cost on the corresponding edge. The two masks are fixed factor functions on separate words.

## A simultaneous signing of each block

Take any block $P$ of $`1\le n\le m`$ columns of $B$. The goal on this block is $`mH_n-H_P`$. For $`t=1024`$ signings $`S_h`$, choose each sign of each nonzero entry independently and uniformly from $`\{-1,1\}`$. Set $`G=t^{-1}\sum_h S_h^\top S_h`$. For a fixed unit vector $v$, the squared coefficient sum in row $i$ is $`u_i=\sum_j P_{ij}v_j^2\le1`$. Each column has at most $`m/2`$ ones, giving $`\sum_i u_i\le m/2`$.

**Independent check by even moments.** In the power series of the moment generating function of the signed row sum $Z$, each factor $`\cosh(as)`$ is bounded coefficient by coefficient by $`\exp(a^2s^2/2)`$ since $`(2r)!\ge2^r r!`$. Products preserve this comparison. Therefore

```math
\mathbb E Z^{2r}\le \frac{(2r)!}{2^r r!}u_i^r,\qquad \mathbb E e^{\lambda Z^2}\le\sum_{r\ge0}\binom{2r}{r}(\lambda u_i/2)^r=(1-2\lambda u_i)^{-1/2}
```

for $`0\lt\lambda\lt1/2`$. This recovers the pinned square moment without a Gaussian integral. By the chord bound for $`-\ln(1-2\lambda u)`$ on the unit interval and independence over rows and copies, the moment bound for $`t v^\top Gv`$ is $`(1-2\lambda)^{-tm/4}`$. At $`\lambda=1/10`$ the probability of $`v^\top Gv\ge5m/8`$ is at most

```math
\exp\!\left(-\frac{tm}{4}(1/4-\ln(5/4))\right)\le e^{-4m}.
```

Indeed $`1/4-\ln(5/4)=\int_0^{1/4}s/(1+s)\,ds\ge1/64`$. A maximal $`1/16`$-separated set covers the sphere within $`1/16`$ and has size at most $`33^n`$ by packing disjoint balls of radius $`1/32`$ in a ball of radius $`33/32`$. Since $`33^n e^{-4m}\lt1`$, one signing list works throughout the net. Approximating a maximizing unit vector for the stacked operator with rows scaled by $`1/\sqrt t`$ loses a factor at most $`16/15`$ in norm. Hence $`G\preceq(5/8)(16/15)^2mI\preceq(3m/4)I`$. The list is fixed once per block, independently of every input pair.

## Exact integer factors

Put $`Q=32m`$ and take $`C^\top C=(7m/8)I-G`$ by the real spectral theorem. Let $U$ be the nearest integers to $QC$ entrywise. Use the **scaled** residual

```math
R=Q^2(mI-G)-U^\top U=128m^3 I-\big(U^\top U-Q^2 C^\top C\big).
```

It is integral because $`Q^2/t=m^2`$. To check dominance independently, write $`a,b`$ for two entries of the same row of $C$. The perturbation in their scaled product is at most $`16m(|a|+|b|)+1/4\le8m(a^2+b^2+2)+1/4`$. Every column of $C$ has squared norm at most $m$. Summing gives at most $`33m^2`$ error per entry and $`33m^3`$ in absolute row sum. Thus the diagonal covers every off-diagonal absolute sum and $`R_{ii}\le161m^3`$.

For $`F_i(x)=(Rx)_i`$ and $`a_i=\sum_{j\ne i}\max(R_{ij},0)`$, the centered value lies in $`[-R_{ii},0]`$ at bit zero and $`[0,R_{ii}]`$ at bit one. With $`\Delta`$ denoting first word minus second, this gives

```math
(\Delta x)^\top R(\Delta x)=\sum_i[x_i\ne y_i]\big(|F_i(x)-a_i|+|F_i(y)-a_i|\big).
```

Each disagreement is a sum of two oriented indicators. Distributing the margins gives four products per bit, and both margins are bounded by $`161m^3`$. [Completion.lean](Completion.lean) proves the perturbation, dominance and factor bounds from column norms and rounding tolerances.

For signed scores $`L_{hi}=(S_h x)_i`$ and rounded scores $`V_j=(Ux)_j`$ in ordinary integer arithmetic, sign changes preserve parity. Writing $`d_i`$ for the disagreement at output $i$ of $P$, the exact decomposition is

```math
Q^2(mH_n-H_P)=(\Delta x)^\top R(\Delta x)+m^2\sum_{h,i}\big((\Delta L_{hi})^2-d_i\big)+\sum_j(\Delta V_j)^2 .
```

The residual is included in full. No approximation error remains.

**Repeated folds.** Translate an integer score to $`[0,k]`$, then reflect about $`b=\lfloor k/2\rfloor`$ by $`s\mapsto |s-b|`$. Its two-word squared distance drops by

```math
4(u-b)_+(b-v)_+ + 4(b-u)_+(v-b)_+ .
```

Here $u$ and $v$ are the translated scores. The new width is at most $`\lceil k/2\rceil`$ and parity disagreement is unchanged. After $`\ell(k)=\lceil\log_2\max(1,k)\rceil`$ steps only that disagreement remains. [FoldList.lean](FoldList.lean) constructs the list on natural scores and proves the exact sum, length and bounds $`4k,k`$ on its two sides whenever $`k\le2^r`$ for $r$ steps. For the entire square add two oriented bit products. This includes zero width.

## Width and precision on the full square

Let $`L=\log_2(2m)`$. Signed scores have width at most $n$, so $`\ell(n)\le L`$. Rounded entries satisfy $`|U_{ij}|\le32m\sqrt m+1/2`$. A convenient integer bound on the rounded score width is $`k_*=34m^3`$. Hence $`\ell(k_*)+1\le8L`$. One block uses at most

```math
4n+2tm\ell(n)+2n(\ell(k_*)+1)\le2068mL
```

products. For $`p=\lceil N/m\rceil`$ blocks, the output bits are XORs across the blocks. The sum of the block deficits subtracts all block output distances. Add their excess over the final output distance by $`m(p-1)`$ merges at four products each. Since $`pm\le N+m`$, the light part costs at most $`2072(N+m)L`$. The two masks give total width at most $`2\cdot2072(N+m)L+8N+4m\le4200(N+m)L`$.

Before final division the list represents $`mQ^2D`$. Its largest individual factor entries are bounded as follows.

| Source | Bound on either integer factor |
|---|---|
| Collected margins | $`161m^3`$ |
| Signed score folds with weight $`m^2`$ | $`4m^3`$ |
| Rounded squares including the last bit | $`136m^3`$ |
| Block merges and output disagreements | $`2Q^2`$ |
| Control parity merges and unused input bits | $`2mQ^2`$ |

Leave repeated products as separate copies. A mask multiplies by zero or one. Divide one side of each product by $`mQ^2=1024m^3`$. Both numerators and positive denominators are at most $`2048m^3`$, even without fraction reduction. Their binary lengths are at most $`12+3\log_2 m\le12L`$. The bound includes $`m=1`$ independently of $N$. Each term vanishes on the diagonal by the orientations, disjoint score halves or the complementary bit mask.

## Checks and limitations

* [checks.py](checks.py) tests 51,204 ordered pairs on nine maps. Cases include a single full column, odd row counts, columns exactly at half weight, complementary and nearly complementary changes, repeated and zero rows, and uneven interleaved blocks. It checks sums after clearing the common denominator, with integer tests on width, nonnegativity and precision.
* For these small blocks the test uses orthogonal binary sign patterns and a rational orthogonal reflection of the diagonal square root. Rounding by integer comparisons produces nonzero off-diagonal residuals. This checks different completions from the pinned replay. The finite sign patterns used in the test are limited to blocks of at most 1,024 columns. The general signing existence argument above is independent of that test.
* The pinned replay passed the three-by-three control split on every map and the eight factor examples. The pinned Lean file checks single folds, margin and orientation identities, collection, merging and complementation. The two new Lean files check the iterations and error bounds specified above. All printed dependencies are among `propext`, `Classical.choice` and `Quot.sound`. Signing existence, assembly of the lists and overall resource counts remain hand proofs.

Replay with Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` in the sibling checkout.

```sh
base=programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets
rev=5166a188f680c2e9bab9a9251c8bf4b05a683532
export LEAN_PATH="$(find "$PWD/../math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
git show "$rev:$base/bt-linear/endpoint.py" | python3 -B -
git show "$rev:$base/bt-linear/Endpoint.lean" | (cd lean && ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true --stdin)
python3 -B "$base/bt-review-nine/checks.py"
for file in FoldList.lean Completion.lean; do
  (cd lean && ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true --stdin) < "$base/bt-review-nine/$file"
done
```
