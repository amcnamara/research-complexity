# A factor approaching two with small rational mass

**Yes, the first inexpensive integer degree can exceed five thirds of the binary degree.** For each $d=m+2$ with $`m\ge 1`$, there are explicit CNFs of width exactly $d$ with a short binary integer identity and a small rational identity at degree $d$. Every integer identity through degree $2d-3$ costs exponentially many signed copies in the number of stages $t$, and one at degree $2d-2$ costs polynomially many. This holds for fixed $m$ and also for $`m=O(\log t)`$.

Already $d=7$ gives a ratio of $12/7$. Taking $`m=\lceil\log_2 t\rceil`$ makes the ratio tend to two. The [general conversion](ceiling.md) gives an upper bound of $2d-1$ for the entire class with all clauses of width $d$ and both premises at degree $d$. Thus the limiting factor two is sharp for this class. There is a one-degree gap between the general upper bound and these examples. The earlier [three-sign construction](../ge-unary-slack/slack.md) is sharp at $d=3$.

All comparisons are on the **same Boolean variables and clauses**. A column fixes all literals of a violation and any additional literals. Both polarities, all supports and all signed coefficients are admitted. Degree counts all fixed bits after simplification. An identity equals one on every assignment. Mass counts the sum of absolute coefficients. Formal twin costs are given below.

## Construction

Use the [incidence pattern](../ge-unary/degree.md) at `687def1de032af7963a4922f810d037e20fb9f50`. Write $`S_i`$ for the following three rows at each stage $`0\le k\lt t`$, in order.

```math
\{a_k,c_k\},\qquad \{b_k,c_k\},\qquad \{a_k,b_k,a_{k+1}\}.
```

For each index $j$ put $`I_j=\{i:j\in S_i\}`$. There are $3t$ leaves $`Y_i`$. A binary tree sums all leaves to a root $`R_*`$. For each of the $3t+1$ indices another tree sums its incident leaves to an output $`Z_j`$. Use left-associated sums on the leaves in row order, fresh internal nodes, and the leaf itself for a one-leaf output. This gives $7t-2$ additions and $10t-2$ nodes in total. The trees describe clauses only. We will prove identities on arbitrary assignments, including assignments where the trees compute incorrectly.

Represent a node $P$ by $m$ separate bits $`p_h`$, with $P$ defined as their parity in $`\{0,1\}`$. Call the bits shares and number positions $`h=1,\ldots,m`$. Use two more Boolean variables as common pads. To pad a conjunction list all four possible pad words, whose indicators sum to one. Include the padded violations $`1-R_*`$ and all $`Z_j`$ by listing the appropriate parity words. We call just the latter **exposed**. Each test lists $`E=2^{m+1}`$ raw clauses.

### One addition

For children $P,Q$ and parent $R$, introduce four fresh flag bits $`f_{h,xy}`$ at each position. Here $`x,y\in\{0,1\}`$. Intended values are

```math
r_h=p_h\oplus q_h,\qquad
f_{h,xy}=[(p_h,q_h)=(x,y)].
```

The five checks per position each have four faulty triples on the two inputs and the checked bit. A signed difference between the actual and intended bit is exactly a signed sum of these four triples. For every triple at position $h$ list it with **all** the following guards. At each earlier position choose one positive flag. At each later position prescribe one bit of a single node chosen from $P,Q,R$, using that same node throughout the suffix. All choices of flags and prescribed values are allowed. A guarded triple has width $3+(h-1)+(m-h)=d$.

Finally for each pair of odd-parity words $x,y$ of length $m$, include the product of the positive flags $`f_{h,x_h y_h}`$ over all positions, padded with the two pad bits. Call their sum $F$. These clauses detect the case in which both inputs are one when the flags are correct. This finishes the clause list. Every listed pattern is an ordinary conjunction of literals, and the corresponding clause is its negation.

### Two local identities

For any of the three nodes let $`\phi(x,y)`$ be the appropriate one of $`x,y,x\oplus y`$. Write $`a_h(z)`$ for the indicator that its actual bit at $h$ equals $z$. Define

```math
b_h(z)=\sum_{\phi(x,y)=z} f_{h,xy}.
```

The difference $`a_h(z)-b_h(z)`$ is the sum of the **intended minus actual** errors for the two flags in the sum. For the output node add $2z-1$ times the **actual minus intended** error for $`r_h`$. This identity uses only the partition of the four possible input pairs and holds for all flag assignments.

For each odd word $z$ replace its actual indicators by the flag sums, in increasing order, using

```math
\prod_h a_h-\prod_h b_h
=\sum_h \left(\prod_{\ell\lt h} b_\ell\right)
(a_h-b_h)\left(\prod_{\ell\gt h}a_\ell\right).
```

Each term expands into guarded faulty triples already listed. Apply this to $P+Q-R$. The remaining flag products on words $x,y$ have coefficient equal to parity of $x$ plus parity of $y$ minus parity of $`x\oplus y`$ in ordinary integers. Thus the remainder is $2F$. This proves a degree-$`d`$ signed identity for the addition error $P+Q-R$. Denote this list by $A(P,Q,R)$.

A second expansion represents $PQ$. Start from the two odd words together, and replace each local pair indicator $`[(p_h,q_h)=(x_h,y_h)]`$ by its single flag. The same telescoping uses earlier positive flags, an erroneous flag triple at the current position, and both input bits at every later position. Each term extends a listed guard, using $P$ for its suffix and adding the $Q$ bits. Its width is at most $2m+1$. The remainder is $F$. Write $B(P,Q,R)$ for this list. Both expansions are exact even on faulty inputs.

For each fixed earlier flag sequence and later node word the current bit of an odd word is determined. There are $`4^{h-1}2^{m-h}`$ such choices per node. The two input differences each use eight triples and the output uses twelve. Adding the padded carry terms gives the unmerged mass of $A$. In $B$ there are $`4^{m-1}`$ word pairs, each with $m$ corrections of four triples, plus the same padded carry with coefficient one. Therefore the respective masses are

```math
A_m=16\cdot4^m-14\cdot2^m,\qquad B_m=(m+1)4^m.
```

There are $(38t-10)m+2$ variables. Per addition, the faulty triples use $20$ choices times three suffix nodes times $`\sum_h4^{h-1}2^{m-h}`$, except that the last suffix is empty so its three copies coincide. Add $`4^m`$ padded carry clauses. This gives $`21\cdot4^m-30\cdot2^m`$ distinct clauses per addition. The full list has $`(7t-2)(21\cdot4^m-30\cdot2^m)+(3t+2)E`$ clauses. Different additions use distinct flag variables, and a triple without flags contains the two children and parent of its own addition. The exposed nodes are distinct, including the singleton output.

## Two small witnesses at the minimum degree

Sum the lists $A$ for each tree. Internal terms cancel, so the global tree gives $`\sum_i Y_i-R_*`$ and the tree for $j$ gives $`T_j=\sum_{i\in I_j}Y_i-Z_j`$. Subtract the global list from the padded root test to obtain $`K=1-\sum_iY_i`$. For any row weights satisfying $`\sum_{j\in S_i}w_j=1`$ the following is an identity on bare violations.

```math
K+\sum_j w_j(Z_j+T_j)=1.
```

Set $`w_{b_k}=w_{a_k}`$, $`w_{c_k}=1-w_{a_k}`$ and $`w_{a_{k+1}}=1-2w_{a_k}`$. The integer seed $`w_{a_0}=2`$ gives magnitude $`O(2^t)`$ and $O(t)$ bits per weight. The rational seed $`w_{a_0}=1/3`$ gives all weights at most $2/3$ with denominator three. Put $`C=(3t-1)A_m+E`$. The mass before merging is

```math
C+\sum_j |w_j| \left(E+(|I_j|-1)A_m\right).
```

The binary witness uses $`O(t4^m)`$ terms and $`O(t^2 4^m)`$ coefficient bits. Its mass is $`O(2^t4^m)`$ by the geometric sum of the absolute weights. The rational witness uses $`O(t4^m)`$ coefficient bits and mass at most $`C+\frac23((3t+1)E+(4t-1)A_m)`$. All clauses have width $d$, so no nonzero violation column exists below $d$.

## The lower bound against every refinement

Fix one raw pad word $u$ of two bits. On row $i$, take the leaf words independently uniformly subject to $`Y_i=1`$ and all other leaf parities zero. Compute every addition by positionwise XOR and set its flags correctly. Disjoint child leaf sets imply no carry can occur. The global root is one. Exactly the indices in $`S_i`$ have odd output, and **all nonexposed clauses vanish**, including every refinement of one.

For $`j\in S_i`$ its output is the XOR of the words in $`I_j`$. This is uniform over odd words by conditioning on all but one incident leaf. Thus a particular exposed source for $j$ matching $u$ has probability $`2^{-(m-1)}`$. Other pad choices give zero.

Take a consistent refinement with at most $`s\lt m`$ extra literals. After the pad bits and source are fixed, every extra literal reads a node share or one flag at a single position. It therefore misses some position $h$ in the sense that **none** of these extra literals read that position. Two facts about the conditional law suffice.

1. **Same contributions on all active rows.** For active rows $i,i'$ of $j$, add the difference of their unit vectors modulo two to the leaf column at $h$. This bijects their row assignments, preserves the whole output word of $j$ since both leaves belong to $`I_j`$, and preserves all queried extra bits. Indeed every other position is computed from its own leaf column. The argument includes negative flag literals and queries in unrelated trees.
2. **Dyadic denominators.** Conditional on the chosen output word, eliminate any one leaf in $`I_j`$ by XOR with the other incident leaves. Its required parity is automatic. The other leaves are still independent and uniform in their prescribed parity classes, since every choice has exactly one completion. Omitting position $h$ leaves independent fair bits on all these free leaves at the other positions. Each extra node bit is an affine form over the two-element field in those bits. Each flag depends on just two such forms. Hence the joint observation is a function of at most $2s$ affine forms. Their joint values are uniform on an affine image of dimension at most $2s$, since nonempty fibers are translates of the same kernel. Every event has probability an integer multiple of $`2^{-2s}`$.

Set $`D=2^{m-1+2s}`$. In any integer identity of degree at most $d+s$, choose one eligible source per reduced term. For each index $j$ let $`N_j`$ be $D$ times the expected signed contribution of its exposed terms on any active row. By the two facts this is a well-defined integer. If $`L_u`$ is total absolute mass charged to exposed sources with pad $u$, then $`|N_j|\le 2^{2s}L_u`$ by the bare source probability bound. Averaging the identity gives

```math
\sum_{j\in S_i}N_j=D,\qquad
N_{a_{k+1}}=D-2N_{a_k},\qquad
3N_{a_t}-D=(-2)^t(3N_{a_0}-D).
```

The last initial factor is a nonzero integer since three does not divide $D$. Thus $`2^t\le D+3\cdot2^{2s}L_u`$. Summing over the four pad words counts each exposed term once. For the mass $L$ of **any** integer replacement we conclude

```math
3\cdot 2^{2s}L\ \ge\ 4\left(2^t-2^{m-1+2s}\right).
```

The estimate may be vacuous at small parameters. With $s=m-1$ and $`m=O(\log t)`$ it gives $`\Omega(2^t/4^m)`$ through degree $2m+1=2d-3$. In particular there is no restriction to a chosen proof support, to the binary coefficients, or to positive refinements.

## First polynomial integer degree

In each row $i$ choose an incident index with exactly two occurrences. Use $`c_k`$ in the first two rows of a stage and $`b_k`$ in the third. Its output $`Z_j`$ is the parent of $`Y_i`$ and the other leaf $`Y_\ell`$. For this addition abbreviate its lists by $A,B$, retaining the actual child order. Then

```math
Y_i=Y_i Z_j+Y_i A-B.
```

Indeed $`A=Y_i+Y_\ell-Z_j`$, $`B=Y_iY_\ell`$ and $`Y_i^2=Y_i`$. The first two terms multiply exposed or addition clauses by the $`2^{m-1}`$ raw odd words of $`Y_i`$. This costs at most $m$ extra literals per term, with no new variables. The list $B$ already uses degree at most $2m+1$. Sum over all rows and add $K$. We obtain degree $2m+2=2d-2$ and mass at most

```math
C+3t\left(2^{m-1}(E+A_m)+B_m\right)=O(t8^m).
```

Here the projection can first fail. Fix the output word of this two-child addition to an odd word, and specify a full odd word for the first child. The resulting exposed refinement has positive probability when that child is the selected row and zero for the other active row. Every literal of the refinement counts toward the degree.

Coefficients before merging in the escape are bounded by two and can be split into signed units. To write an indexed term use $`O(d\log(2+tm)+\log(2+t4^m))`$ bits for its literals and source, plus the stated coefficient lengths. Enumeration of guards and words, the recurrence, multiplication by the leaf lists, and sorting use deterministic time polynomial in the respective printed bounds. Computing the binary proof does not use time proportional to its mass. If formal Boolean side terms are charged, use [the complement expansion](ceiling.md) at degree $`D'`$ with a factor at most $`2^{D'}`$ on each upper bound for mass or unmerged coefficient bits. This remains polynomial overhead here. Such side terms vanish on every row assignment, so they cannot defeat the lower bound.

## Verification and limits

At $t=64,m=5$ the formula has 12,112 variables and 9,175,040 clauses. At degree seven the rational mass is at most $17{,}283{,}584/3$. Through degree eleven every integer proof costs at least 96,076,792,050,570,560. At degree twelve the construction costs at most 53,375,488. These numbers use the bounds before merging and charge violation terms only.

[shares.py](shares.py) checks both gate identities by full multilinear expansion through $m=5$, including every term's source and width. It checks the combined identities for $(t,m)$ equal to $(1,1),(2,2),(1,3),(3,3)$. In the first three cases it computes the complete sparse histograms of active exposed refinements with fewer than $m$ extra bits at a fixed pad, including 294,808 nonzero counts at $(1,3)$, and verifies that all hidden sources vanish. It checks the two-child marginal comparison with all but one position observed through $m=7$. Larger reported budgets are calculated from the formulas, without generating those full CNFs.

[Shares.lean](Shares.lean) proves `UnaryShares.equalRows` for the full finite row sums given locality outside one position and dependence on an incident output. Its proof uses `propext`, `Classical.choice` and `Quot.sound`. The telescoping identity uses `propext` and `Quot.sound`, the parity carry uses no axioms, and the escape uses `propext`. The [earlier recurrence lemma](../ge-unary-slack/Slack.lean) `UnarySlack.perPad` at `7ecc2adcd8ff03f46f084bff0221a49a722d7da4` applies with exponents $m-1+2s$ and $2s$ given the row equations and cap. The clause assembly, locality application, denominator argument and costs remain hand proofs. Run in this directory with the checkout's sibling Mathlib environment.

```sh
python3 -B shares.py
file="$PWD/Shares.lean"
old="$PWD/../ge-unary-slack/Slack.lean"
cd "$(git rev-parse --show-toplevel)/lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
~/.elan/bin/lean --trust=0 -DwarningAsError=true "$old"
```

[The comparison and literature record](ceiling.md) identifies the external benchmark, the limits of independent block substitution and the coverage of the search. In particular [Braulov, Filmus and Smal, v1, Definition 2.4 and Lemma 2.5](https://arxiv.org/pdf/2612.37676v1#page=7) give a forward XOR expansion. Here the joint flags are additional variables of the original family, fixed for all comparisons. They permit the Boolean carry test to read two shares at a position at the cost of one literal, while the guard proof still has to pay for the faulty triple. This is the source of the improved ratio. Priority is unresolved. The explicit integer escape rules out using this family to show failure of unrestricted polynomial simulation.
