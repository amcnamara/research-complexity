# Splitting a common list before taking the additive quotient

**TENSOR · conditional lower bound and counterexample to its missing step.** If a constant fraction of the additive dimension survives splitting into pieces of one reading each, the list costs $`\Omega(u^2/\log u)`$. Pieces of $`O(\sqrt u/\log u)`$ readings still give $`\Omega(u^{3/2})`$. Even **every** choice of pointwise shortest exact lists in a single legal dictionary can fail this test. The lower bounds remain open in the unrestricted model.

## The test

Use $`u,K,\mathcal A,L,B_a,V,H,d`$ from [the additive quotient](amplification.md), with $s$ the common support bound. Each $`B_a`$ has $L$ rows and $u$ columns. The linear dictionary map $D$ takes a label axis to its stored matrix. Exactness means $`D B_a z=az^\top`$ for every test vector $z$. Then $`D(V)=\mathbb R^{u\times u}`$ and $`H=V\cap\ker D`$ by the dimension identity. For $`a\ne0`$ put $`E_a=\{az^\top:z\in\mathbb R^u\}`$.

Write $`B_a=\sum_{t=1}^m B_a^t`$ with at most $p$ nonzero rows per piece. A split **on the list** uses only its labels, but allows overlaps, changing the groups with $a$, and cancellations between pieces. The list may be larger than the support. A legal addition is *carry-free* if the binary expansions of the two addends have disjoint ones in every coordinate. Define

```math
 H_* = H+\sum_{t,\,a+b\ \mathrm{carry\text{-}free}}\space
 \mathrm{im}\,(B_a^t+B_b^t-B_{a+b}^t),\qquad
 \pi:\mathbb R^L\longrightarrow\mathbb R^L/H_*,\qquad d_*=\dim\pi V .
```

Only legal sums enter here. Importantly $H$ uses **all** sums, including carries. The extra images can leave $V$, so the dimension lost is $`\dim(V\cap H_*)-\dim H`$. The following bound works for any linear $`\pi`$ killing those defects, even if the extra defects use only disjoint Boolean additions on $`\{0,1\}^u`$.

```math
                  d_* \le m p^2(1+\log_2(L+1)). \qquad (4)
```

**Proof.** For one piece put $`F_i=\pi B_{e_i}^t`$. The projected piece on a Boolean input $x$ equals $`\sum_i x_i F_i`$ by disjoint addition, including the zero relation. Let $r$ be the maximum over $z$ of the dimension spanned by the vectors $`F_i z`$. At a maximizing $z$ take $r$ independent such vectors, indexed by $J$. Their $`2^r`$ Boolean sums are distinct and covered by at most $`(L+1)^p`$ spans of at most $p$ projected label axes each. Indeed one can pad an ordered list with a blank. Each span contains at most $`2^p`$ sums. Intersect with the $r$-space, use its chosen basis and project injectively onto at most $p$ pivot coordinates. Hence

```math
                 r\le p(1+\log_2(L+1)).
```

The sum of all images of the $`F_i`$ already lies in $`S=\sum_{j\in J}\mathrm{im}\,F_j`$. For any $y$ and small enough nonzero real $`\epsilon`$, the $r$ selected vectors at $`z+\epsilon y`$ stay independent by a nonzero minor. All $`F_i(z+\epsilon y)`$ therefore lie in $S$, as do the $`F_i z`$. Subtract and divide by $`\epsilon`$. This argument includes $r=0$. Each selected map has rank at most $p$ by the support bound at $`e_j`$, so $`\dim S\le pr`$. Sum over pieces. The full additions imply that the coordinate images of the **total** decoder generate $`\pi V`$, proving (4).

This last rank step also follows from [Briët, Christandl, Leigh, Shpilka and Zuiddam, *Discreteness of asymptotic tensor ranks*, Lemma 2.4, pp. 17–18](https://arxiv.org/pdf/2306.01718#page=17). Their common right matrix generates the full column span using the first $`s_i`$ columns for map $i$, where $`s_i`$ is its incremental rank. Here $`s_i\le p`$ and each column position contributes dimension at most $r$. Applying just their Theorem 2.1 with a factor $p$ would require controlling the rank of arbitrary linear combinations in that direction. We have the bound at the individual coordinates and a covering argument on Boolean inputs.

For $`1\le p\le s`$ and $`m=O(s/p)`$, (4) gives $`d_*=O(sp\log u)`$. Thus a redesign at comparable list cost, even with $`L=u^{O(1)}`$, retaining $`d_*=\Omega(u^2)`$ would give the two exponents stated above. Merely partitioning the list into $`\lceil s/p\rceil`$ groups does not control $`d-d_*`$.

## Carry test at the credited rate

Use [CONSTRUCT, equation (6) and the pruned tables](https://github.com/amcnamara/research-complexity/blob/3c37c6027079c26f98b873eb820c34210e9ec46d/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-construct/rectangular.md), including the supervisor's fixed-count step and [Keewoo Lee, Lemmas 5.1–5.2 and §5.3](https://arxiv.org/pdf/2612.07975v2#page=7) as detailed in [the comparison](https://github.com/amcnamara/research-complexity/blob/3c37c6027079c26f98b873eb820c34210e9ec46d/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-construct/evidence.md). The original radix and Strassen observation was published by CONSTRUCT and independently found by TENSOR. We use CONSTRUCT's stronger all-size hand bound. Its `FixedCounts.lean` verifies the restricted coefficient identity, pruning and coefficient mass. The all-size conversion and count are additional hand arguments. The separate `Tables.lean` handles the simpler square construction on an unbounded family.

Here are the properties we need. Use one slot for each tile and retained path $`\lambda`$. For the binary digit matrices $`X_r`$ of the query slices the address is $`y_r=H_\lambda(C(X_r))`$, linear over the reals in the bits. The reading is $`\sum_r y_r F_\lambda(A(U_r))`$ on data slices $`U_r`$ and its coefficient $`G_\lambda(B(z))`$ is fixed as a linear function of $z$. Thus each **evaluated** slot $`D B_a^t`$ is linear in the digits even though selecting a label need not be linear. One slot uses at most one reading. The dictionary kills every carry-free slot defect and the total kills all carry defects. Consequently $`d_*=u^2`$ for this split.

Reserve space for later tests by changing the grouping in that proof to

```math
 g=\left\lfloor \frac{\log u}{8\log(2H_{\rm tab}+1)}\right\rfloor,\qquad
 H_{\rm tab}=t_{\rm bits}R2^M,\qquad t_{\rm bits}=\lceil4\log_2 u\rceil .
```

Here $`R,J,M`$ are the row, column and tensor parameters there, on the pruned branch. Since $`\log(2H_{\rm tab}+1)=\Theta(\log\log u)`$ and $`gR,J`$ are polylogarithmic, the same tile count gives at most $`s_0=O(u^2\log\log u/\log u)`$ slots, $`L_0\le s_0 u^{1/8}`$ labels and only polylogarithmically many matrix entries per label for all large $u$. Zero readings may be omitted. The number of possible evaluated maps per slot is at most $`u^{1/8}`$ counting the zero address. If a nonzero slot obeyed **every** addition, some coordinate value would be nonzero and its $K$ multiples starting at zero would be distinct. This is impossible. Some ordinary binary carry therefore forces cancellation across slots for each nonzero slot. Requiring full addition separately changes the test.

## Any shortest lists can lose almost everything

For every sufficiently large $u$ there is a legal dictionary with worst cost at most $`s_0+1`$ such that **every** pointwise-minimum exact decoder, with **every** split on its lists into pieces of at most $p$ rows, satisfies

```math
               d_*\le u+(u-1)(p+u/b),\qquad b=\lfloor u/2\rfloor . \qquad (5)
```

The number of pieces may be arbitrarily large. For $`p=o(u)`$ this gives $`d_*=o(u^2)`$. The example forces a failure of a universal statement about the optimal lists of a given dictionary. It permits reselecting slightly longer lists on exceptional queries.

**Construction.** Add a common offset $`\alpha I`$ to each of the $`L_0`$ measurements and store the offset separately. Choose nonzero $`\alpha`$ avoiding the finitely many determinant roots. Now all these matrices are invertible and one extra reading recovers the original scheme. Add a separate basis of $`E_a`$ at every direction

```math
              a=e_i\ (1\le i\le u),\qquad
              a=e_i+h e_1\ (2\le i\le u,\ 1\le h\le b).
```

Use $u$ matrices $`a w^\top`$ per direction. For pair directions take the $w$ as columns of $`W_{ih}`$ with entries jointly algebraically independent over the field generated by the fixed data and rationals. Such finite families exist since that field is countable. The added cost in storage is $`u(u+(u-1)b)`$, so the total is below $`u^3`$ eventually. This uses only legal tabulations.

At each displayed query, and also at $`h e_1`$, the minimum is $u$ by dimension. Any list attaining it spans exactly $`E_a`$. Only the dedicated labels lie there, since the other directions have zero intersection and the offset system has rank $u$ per matrix. Hence every shortest decoder must use these labels, and their axes belong to $V$ because its coefficient map there has rank $u$. This holds irrespective of what happens elsewhere in the grid.

**Projecting the pieces.** On $V$ write $`\pi=P D`$ for a linear $P$ on the matrix space, possible by $`H=V\cap\ker D`$. Pass further to the quotient by $`P(E_{e_1})`$, losing at most $u$ dimensions. Call the resulting map on matrices $`P'`$. For each $`i\ge2`$ write $`P_i w=P'(e_i w^\top)`$ and put $`d_i=\dim\mathrm{im}\,P_i`$. The projected piece values at $`e_i`$ span $`\mathrm{im}\,P_i`$ as $`t,z`$ vary. Each belongs to this space by the forced labels, and their sums recover all of it. The carry-free relations with $`h e_1`$ make each value equal to the corresponding value at $`e_i+h e_1`$ in this further quotient. In particular each has a representation by at most $p$ columns of $`P_i W_{ih}`$ for **every** $h$.

Choose $`d_i`$ independent such values as coordinates, and write $`P_i`$ in that basis. For every $h$ there is a coefficient matrix $`C_h`$ with at most $p$ entries per column that can be nonzero and

```math
                      P_i W_{ih} C_h=I_{d_i}.
```

If $`d_i\gt0`$, fix $`d_i`$ independent columns of $`P_i`$ and $`d_i`$ independent rows of each $`C_h`$. In each $`W_{ih}`$ the corresponding square of entries can be solved rationally from all remaining entries and the coefficients of $`P_i,C_h`$, by inverting the two minors. Thus a field containing all these $`W_{ih}`$ entries can be generated over the fixed data using at most

```math
              u d_i+b p d_i+b(u^2-d_i^2)
```

real numbers. Algebraic independence requires at least $`bu^2`$. The argument allows the projections, basis, supports and coefficients to depend on every stored number. The discrete index choices need no field generators. Hence $`d_i\le p+u/b`$ also when $`d_i=0`$. Sum over $i$ and restore the first row to get (5).

**Only Boolean tests.** If the added relations are restricted to the Boolean cube, use $`k=\lceil\log_2(b+1)\rceil`$ center rows. Choose $b$ distinct nonzero Boolean vectors $`v_h`$ supported on the centers and plant bases for these directions, all outside coordinate directions, and $`e_i+v_h`$ for each outside row $i$. The storage count is still $`u^3/2+o(u^3)`$ including the offset scheme. Mod out the images of all center rows. The same proof gives $`d_*\le ku+(u-k)(p+u/b)`$ from purely Boolean relations.

**How the example can be bypassed.** Ignore the dedicated labels and use the base scheme at all queries. Put each selected shifted reading and its offset correction in one piece, with the same offset label shared across pieces. This costs at most $`s_0+1`$ readings with $`p=2`$ and full surviving dimension. Thus even allowing all shortest solutions misses a possible redesign at comparable worst cost. The remaining question for this test is whether one could discard exceptional queries.

## Formal scope

[Local.lean](Local.lean) proves the real contraction bound $`\dim\sum_i\mathrm{im}\,F_i\le rp`$ from an independent family at one $z$, nonextendibility at every test point and the selected ranks. `#print axioms` reports `propext`, `Classical.choice` and `Quot.sound`. Equation (4)'s Boolean counting, the carry test and the counterexamples are hand proofs.

```sh
d=programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-additive
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Local.lean")
```
