# What the first message must say about a certificate

**Supervisor deductions · [chain](../../../../../OBLIGATIONS.md) · candidates.** The polynomial example needs logarithmically many first bits even if the reader question is fixed. The linear restriction example admits **four bits**. In each case the cost here concerns the separate decoder that has the observer input and reader question. Neither deduction proves that the corresponding chain is expensive. Those lower bounds need separate tests.

## A lower bound for the polynomial example

Use the [polynomial gate](https://github.com/amcnamara/research-complexity/blob/160ab59ba724a501628de5e2acf55b577128b258/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-sublinear/proof.md#task-and-codes) over the prime field $F$ of size $L$, with $h$ columns of length $d$. For any public-coin first message of $a$ bits, with error at most $1/3$ on each fixed legal input and no other channel, I get

```math
2^a\ge \frac49 (L-1)L^{h-2}. \qquad (1)
```

Together with the three evaluations per column this gives $`\Theta(h\log_2 L)`$ for both parameter sequences. In particular [the fixed-column corollary](https://github.com/amcnamara/research-complexity/blob/160ab59ba724a501628de5e2acf55b577128b258/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-sublinear/comparison.md#corollary-with-a-logarithmic-first-message) with $h=1024$ needs $`\Theta(\log_2 w)`$ first bits. Changing the encoder alone cannot make that example work with a constant first length.

**Restriction.** Index vector coordinates from zero. The [matrix condition](https://github.com/amcnamara/research-complexity/blob/160ab59ba724a501628de5e2acf55b577128b258/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-sublinear/simulation.md#a-single-public-matrix-for-all-tests) on the degree-one form $X$ gives $`T e_0\notin F e_0`$. Indeed the orthogonal complement of forms divisible by $X$ in degree $d-1$ is the first coordinate line. Take $`r=e_j`$ with $`j\ne0`$ and $`T_{j0}\ne0`$, and $`v=e_{d-1}`$. Under the reversed product of the task, the form

```math
U=(T^{\mathsf T}r)*v-r*(Tv)
```

has coefficient $`T_{j0}`$ at $`Z^{2d-2}`$, and zero middle coefficient by the scalar product identity. This is the only matrix property needed here.

Fix a permitted selection $S$, a position $`i\in S`$, $`G=\{i\}`$ and the all-ones table. Write $`W_0=\sum_j S_j*G_j`$. Take arbitrary $`x,y\in F^h`$ and $`b\in F`$. The supplier sets its auxiliary column $j$ to $`x_jr`$. The observer sets its column to $`y_jv`$ and proposes $`W=W_0+bU`$. The middle coefficient is one. The computed certificate is $`W_0+(x\cdot y)U`$. Thus the answer is exactly $`[x\cdot y=b]`$, including on every false proposal. Neither party needs the other's input to make this restriction.

**Cost.** Put $`P=L^h`$. Index columns of a real matrix by $`z=(y,b)`$ and write $`R_x(z)=L[x\cdot y=b]-1`$. These rows have inner products

```math
\sum_z R_x(z)R_{x'}(z)=[x=x']\,P L(L-1).
```

For a fixed $y$ the inner sum over $b$ is $`L^2[(x-x')\cdot y=0]-L`$. A nonzero difference vanishes on exactly $P/L$ directions. This is the same second-moment calculation as [Murphy and Petridis, v3, Lemma 2, pp. 7–8](https://arxiv.org/pdf/1601.03981v3#page=7), here counting all direction vectors, including zero, and all proposed values.

For a fixed seed the encoder $A$ takes values in a set of size $`M=2^a`$. Let $`s(m,z)`$ be the decoder sign, positive one for acceptance and negative one otherwise. Sum $`R_x(z)s(A(x),z)`$ over all $x,z$. Averaged over seeds, each positive entry contributes at least $(L-1)/3$, each negative entry at least $1/3$. There are $`P^2`$ positive entries and $`P^2(L-1)`$ negative ones. Hence some seed has score at least $`2P^2(L-1)/3`$.

Group the rows by message. By orthogonality, the sum of the squared norms of the group sums is $`P^2 L(L-1)`$. The squared norm of the decoder sign table is $MPL$. Cauchy–Schwarz gives

```math
\left(2P^2(L-1)/3\right)^2\le P^2 L(L-1)\, M P L ,
```

which proves (1). [GateCost.lean](GateCost.lean) checks the grouping and inequality from the row inner products and a fixed seed meeting the score bound. The reduction, inner products and averaging are hand arguments.

## Four bits for the linear restriction example

In the [new task](https://github.com/amcnamara/research-complexity/blob/160ab59ba724a501628de5e2acf55b577128b258/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-constant/proof.md#contract-and-task), the supplier has a binary linear map $R$. The observer knows a hyperplane $H$ and a proposed map $W$ on $H$. It must use the specified table answer gated by the known color if $`W=R|_H`$, and zero otherwise. Arbitrary false proposals are legal. Keep all alphabets, including the unrestricted finite public descriptions, unchanged.

Independently twice, draw two uniform ambient vectors $u,v$ and one uniform binary linear functional $`\ell`$ on the output space using public coins. For this pair the supplier sends $`\ell(Ru),\ell(Rv)`$. The observer tests agreement with $`\ell W`$ on every linear combination of $u,v$ that lies in $H$, rejecting on any discrepancy. It can do so by linearity without receiving the directions. Call the pair long if both vectors are in $H$, short otherwise. **If both pairs are short**, keep a passing test with independent probability $53/128$. Otherwise keep every pass. Output the prescribed color times the table bit on a kept pass, zero otherwise.

With probability $1/4$ the pair is long and gives two independent uniform draws from $H$. In each of the other three equally likely membership patterns one obtains a uniform draw in $H$, using the inside vector or the sum of two outside vectors. This counts draws, allowing zero and repetitions. True proposals pass the checks, so the kept probability is

```math
7/16+(9/16)(53/128)=1373/2048\gt2/3.
```

For a false proposal the functional annihilates the image of the nonzero difference with probability at most $1/2$. Otherwise each independent draw in $H$ misses the discrepancy with probability $1/2$. The conditional pass bounds are $5/8$ for a long pair and $3/4$ for a short pair. Independence between pairs gives a kept probability at most

```math
\frac1{16}(5/8)^2+\frac6{16}(5/8)(3/4)
+\frac9{16}(3/4)^2(53/128)
=\frac{10853}{32768}\lt1/3.
```

Thus four transmitted bits suffice on every legal input. This changes only the first code and allows two-sided error. The same exact second bit still works. If the [array transfer](https://github.com/amcnamara/research-complexity/blob/160ab59ba724a501628de5e2acf55b577128b258/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-constant/transfer.md) and its use in the chain lower bound hold, they apply unchanged at first budget four. Minimality of four, independent verification and priority are open.

## Replay

Run `python3 -B programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/gate_cost.py` from the root. The [checks](gate_cost.py) cover 3,528 gate comparisons on the one-position restriction, 781 nonempty cells, 25,302 partitions, and all 112 combinations of binary hyperplane and two-bit difference map in ambient dimension three. They maximize over decoder signs at each partition. The small fields test the identities only.

With Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` in the sibling checkout, both printed declarations use only `propext`, `Classical.choice` and `Quot.sound`.

```sh
f="$PWD/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/GateCost.lean"
cd ../math
export LEAN_PATH=$(printf "%s:" .lake/packages/*/.lake/build/lib/lean)
"$HOME/.elan/bin/lean" -j 2 --trust=0 -DwarningAsError=true "$f"
```
