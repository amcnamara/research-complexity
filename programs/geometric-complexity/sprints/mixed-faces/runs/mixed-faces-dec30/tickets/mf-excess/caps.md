# Making signed rows payable from a list of bit mismatches

**PAYMENT · [Slack](../../../../../../OBLIGATIONS.md) · Author upper bound.** Use [the finite replacement test](exchange.md) at `e2c927a31959d4b717d06ee3bd118a69e2f1e19b`. This gives a sufficient condition for a subcubic addition starting from **any** ordinary minimum. It allows signed formulas checked only on the atoms, with an explicit charge for the errors at other vertices. The bound also repairs [the center counterexample](centers.md) after redesign.

## 1. Inputs and conclusion

Use either the full guarded $`K=K_k`$ or the active $`K=M_k`$. Let $S$ be its facet slack matrix. Choose any ordinary factorization $`S=DU`$ with $b$ nonnegative rows in $U$, allowing additional nonnegative rows with coefficients zero in $D$. Every ordinary minimum and vertex section supplies such a factorization at $`b=\mathrm{xc}(K)`$. Columns are all vertices $V$, with one-selector atoms $`V_0\subseteq V`$. Use $`d=m^2`$.

A literal $\ell$ specifies a label, a bank, a bit and a prescribed value. Its mismatch $`M_\ell`$ is the corresponding selector-bit mass for prescription zero and its complement within the selector mass for prescription one. A test $T$ chooses a bank at each label and then one prescription per bit of that bank, hence contains $pm$ literals. On the full body $`L^T=H+\sum_{\ell\in T}M_\ell`$. Take $`H=0`$ on the active face.

Assume for each test a common signed formula $`\sum_i v_i^T U_i`$ for the $d$ readings $`A^T`$ on $`V_0`$, with the actual joint norm $`\sum_i\|v_i^T\|_2r_{ij}\le\gamma d`$ for each label, in the notation of [Exchange, Section 1](exchange.md#1-an-exact-subtraction-at-the-ordinary-minimum). No positive center is assumed. Before testing, list a family $\mathcal G$ of nonempty sets of literals. Whenever $`v_i^T\ne0`$ and $`U_i`$ is nonzero on some atom, require some $`G\in\mathcal G`$ with

```math
  G\subseteq T,\qquad
  \mathrm{supp}(U_i|_{V_0})\subseteq
  \bigcup_{\ell\in G}\mathrm{supp}(M_\ell|_{V_0}).                      \qquad (1)
```

Thus at every atom where this row is positive there is a mismatch in that set. The same $G$ can serve arbitrarily many rows. All possible tests as sets would give a finite but expensive list if each used row vanishes at the selected winners.

Write $`U_0`$ for the sublist of rows zero on the atoms. Define $z$ as the dimension of the span of all rows of all error matrices

```math
 A^T-\sum_i v_i^T U_i
```

on $V$, modulo the span of $`U_0`$. Then

```math
 \begin{aligned}
 c_\gamma(K) &\le b+4pm+2p+|\mathcal G|+z+1,\\[0pt]
 z &\le\mathrm{rank}(U)-\mathrm{rank}(U|_{V_0})-\mathrm{rank}(U_0).
 \end{aligned}                                                          \qquad (2)
```

The ranks on the second line are ordinary real ranks. Indeed the facet slacks span all affine readings on the vertices. A nonnegative affine reading minus its attained minimum is a nonnegative combination of facets by LP duality. The constant belongs to their span by considering a nonconstant affine reading and its negative and summing their slacks from their minima. Thus the error space lies in the kernel of restriction on the row space of $U$, and all of $`U_0`$ lie in that kernel.

In particular at balance, on just one minimum with $`z=o(pd)`$, signed recovery satisfying (1) with $`o(pd)`$ sets would give $`o(pd)`$ excess. For $`k=m`$ on the active face all vertices are atoms since there is just one table per label. Here $`z=0`$ automatically. Any result on the active face passes to the guard with $`O((p+m)^2)`$ overhead by [the standard scaled construction](../mf-payment/cells.md#3-a-simultaneous-stable-replacement) at `daeb33e9c9659cc222ef1cebf4632d3bac7391f1`.

## 2. Proof by extension of vertex slacks

All new rows below are numerical functions on the finite set $V$. Their values define coordinates in the affine-hull construction of [Exchange](exchange.md). Pointwise minima below are taken **only** to choose the vertex columns. Everything imposed in the lift is affine equations or nonnegativity of the listed rows.

For a literal let $`a_\ell`$ be the smaller of the two mismatch values for its bit, independent of its prescription. Put

```math
 \alpha_{jB}=\sum_{a=1}^m a_{(j,B,a,0)},\qquad
 \eta_j=\min(\alpha_{jX},\alpha_{jY}),\qquad
 \lambda=H+\sum_j\eta_j .
```

All are nonnegative. The last row is zero on atoms and **strictly positive on every other vertex**. Indeed zero requires $`H=0`$ and a bank of zero total ambiguity at each label. Choosing its deterministic bits gives a prescribed test of loss zero. Every vertex of that winning face is a winning atom by face equality.

Introduce the $`4pm+2p`$ rows

```math
 R_\ell=M_\ell-a_\ell+\lambda/(2pm),\qquad
 E_{jB}=\alpha_{jB}-\eta_j .
```

These are nonnegative and for every test

```math
 L^T=\sum_{\ell\in T}R_\ell+\sum_j E_{j,B_j}+\lambda/2.                  \qquad (3)
```

In particular $`R_\ell`$ agrees with the mismatch on atoms and is positive at every other vertex.

For each $G$ collect all nonzero-on-atoms rows satisfying the support inclusion in (1) for it, into a set $`I_G`$. Introduce one nonnegative row

```math
 Q_G=\sum_{\ell\in G} R_\ell-\epsilon_G\sum_{i\in I_G} U_i .
```

A strictly positive $`\epsilon_G`$ exists by finiteness and support containment on **every** vertex. In (3) allocate a fraction $`1/(1+|\mathcal G|)`$ of each incident $`R_\ell`$ to every $`G\subseteq T`$ on the list, replacing these sums by $`Q_G+\epsilon_G\sum_{i\in I_G}U_i`$. No coefficient goes negative. Every required old row with nonempty atom support now has positive center coefficient.

Finally choose $z$ basis representatives $`e_1,\ldots,e_z`$ of the errors modulo the span of $`U_0`$, all zero on the atoms. Let $`J_0`$ index $`U_0`$. Take a small $`\delta\gt0`$ and use $`z+1`$ new rows

```math
 P=\lambda-\delta\sum_{i\in J_0}U_i,\qquad
 B_l=P+\delta e_l\quad(1\le l\le z),\qquad
 B_0=P-\delta\sum_{l=1}^z e_l .
```

Here $P$ is shorthand only. Once again all the $B$ rows can be made nonnegative by finiteness and positivity of $\lambda$ off the atoms, even when the $e_l$ have both signs. Their mean is $P$. Pay $`\lambda/2`$ in (3) by half that mean plus $`(\delta/2)\sum_{i\in J_0}U_i`$. Every correction direction is a linear combination of the paid rows, since $`\delta e_l=B_l-P`$. All these rows vanish on atoms, so the corrected slopes cost no additional norm. This includes $`z=0`$ or the case with no non-atom vertices.

We now have the exact signed identity on the complete vertex set with positive intercept on every responsive row. The finite common-box and affine continuation argument gives actual multipliers on every feasible point of the replacement, proving (2). This construction need only preserve the displayed body. It may discard old preimages.

## 3. Consequences and limitations

* If each used row is supported on atoms with one particular mismatched literal of the test, list the $`4pm`$ singleton sets. If the starting identity already holds on all vertices, the entire repair costs at most $`8pm+2p+1`$ more inequalities. In particular the label-cap example in [Centers](centers.md) has this property. For the guard part use its separate scaled construction or apply the formula on the full body since every guard row is zero on the atoms. This explains how a bounded lift can lack stable payments on every section and still admit repair for quadratic extra cost by removing preimages.
* More generally suppose each responsive row on the atoms is confined to one label and depends only on one opposing block pair. If it vanishes on all winning atoms, the specified word on the chosen block excludes its entire support. Use as $G$ all $k$ prescriptions there. Listing all possibilities takes $`2pr2^k`$ sets for $`r=m/k`$. This is $`o(pd)`$ if $`2^k=o(mk)`$. In this case signed recovery on atoms with $`z=o(pd)`$ suffices even when no single literal covers a row.
* A mixed moment identity is too weak for this argument. The residual must be zero on every atom, to use the common positive row without paying a norm. And broad support need not imply (1) with a small family. Neither the existence of the required signed formulas on an ordinary minimum nor a small residual rank there is assumed as a conclusion.

## 4. Verification

[Caps.lean](Caps.lean) checks the simultaneous positive scaling lemma on finite columns, the loss arithmetic in (3), payment within a group and the mean of the $`z+1`$ correction rows. At trust zero Lean 4.19 reported `propext`, `Classical.choice` and `Quot.sound`. [caps.py](caps.py) checks 8,960 entries over all tests at $`p=m=2`$, on the 32 atoms, two fractional cycle tables and a guard point. The old cell rows are deliberately corrupted on non-atoms. Two signed directions and a guard-only row correct them. The example tests the allocation on these columns. The theorem, rank calculation and extension to all points are hand arguments.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-excess
python3 -B "$d"/caps.py
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Caps.lean")
node graph/github_math.cjs "$d"/caps.md
```
