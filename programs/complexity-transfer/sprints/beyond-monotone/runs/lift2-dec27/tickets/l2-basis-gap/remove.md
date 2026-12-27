# Removing simultaneous rank tests while retaining raw wires

**SUPPORT · circuit · candidate hand reduction.** The [exchange count](exchanges.md) permits a score on the raw bits. What if the readout has arbitrary direct access to every bit through an unrestricted monotone circuit? Here is a stronger obstruction with that access. Under the stated cost bound, set **all** the designated rank-test wires to one. A smaller instance of the original scalar promise still has to be computed by the remaining circuit, at the **same gap**. There is a version with one common wire substitution and no increase at all in the remaining number of gates.

## Claim and accounting

Use the fixed matrix $`A_*`$, target $`\tau_*`$, order $`2M`$, gap $`1\le g\lt n`$ and cost model of [the exchange test](exchanges.md#exact-model). Let a binary monotone circuit of size $s$ solve that promise. Designate any $k$ physical wires which, on all words, each compute a threshold at $M$ on the rank of the columns enabled in a binary matrix with one arbitrary column per input. Require each such wire to accept every basis of $`A_*`$. The label matrices can be unrelated. Keep the original circuit's unrestricted access to the raw bits. There need be no layering, disjointness, independence or syntactic separation of the selected wires.

Let $C^+$ be the circuit with those wires all fixed high at all uses. Delete unreachable gates and simplify constants, and let $c$ be its binary gate count. Shared internal wires still used elsewhere remain charged. The relevant observation is pointwise. On a basis the output of $C^+$ is one. On a negative word where every designated wire was already one, the output of $C^+$ is zero. This remains true for nested designated wires by topological induction.

Let $A$ now be **any** binary matrix on $q$ bits with full rank $h$, and target a named basis column. Demand acceptance of all bases, and rejection at size $`h+g`$ of all sets of rank $`h-1`$ missing that target. Call its minimum binary monotone cost $b_A$. Let $H$ be any binary full row rank matrix of width $p$ with unrestricted full row rank cost $`D_H\gt s`$. Put $`N=Lp`$, with $L$ a positive integer. The following finite statements require no other hardness premise.

| Conditions | Conclusion |
|---|---|
| $`q+2N\le 2n`$ and $`2^L\ge 4\max(1,k)`$ | $`b_A\le (q+1)(c+1)-1`$ |
| $`q+2qN\le 2n`$ and $`2^L\gt 2^q k`$ | $`b_A\le c`$ |

The first row uses $`q+1`$ copies of $C^+$ and a binary AND. The second uses **one** copy. Neither uses a NOT, a test-computation oracle or a decoder that knows the input. More generally the conclusions hold at any smaller gap $`g'\le g`$ if one replaces $q$ in the conditions and costs by $`q+g-g'`$. Indeed add $`g-g'`$ zero columns. Set their bits low in the circuit. A negative word at the smaller gap can be extended to the larger one by setting them high, still missing the target. Monotonicity gives rejection on the actual word.

## One group of private columns

Take $L$ copies of the ambient space and columns of $H$ in direct sum. Let their columns be $`a_j`$ for $`1\le j\le N`$, let their full rank be $R$ and let $K$ be the space of their linear relations. In the new coordinates take the $R$ standard columns $`e_l`$, the $N$ additional private coordinates $`u_j`$, and the pairs

```math
P_j=u_j,\qquad Q_j=u_j+a_j,\qquad
z=\sum_j u_j+\sum_l e_l .
```

The vector $z$ is a fixed label used below. No separate input for it is necessary. For $`w\in K`$, enable all $`e_l`$ and exactly one of each pair according to $`w_j`$, taking $`Q_j`$ when it is one. Denote the resulting set of $`N+R`$ columns by $`D_w`$. It is a basis of this group and **its entire sum equals** $z$.

Fix a tag $`\sigma\in\mathbb F_2^q`$. In disjoint coordinates embed $A$ by replacing its column $`A_i`$ with $`(A_i,\sigma_i z)`$. Together with the private group this gives a fixed auxiliary matrix of rank $`h+N+R`$ with $`q-h+N`$ additional columns. To keep the named target literally a basis column, use the tagged version of that column as the auxiliary target. Its last coordinates are immaterial whenever the whole group is spanned. Use the [fixed transfer including its constants](exchanges.md#transferring-an-auxiliary-matrix-to-the-actual-inputs). Once $`\sigma`$ is chosen this programming, and the quotient of each designated test by the constant high columns of the programming, are independent of $w$.

On a source word $X$ enable $`D_w`$ as constants and copy the original bits once each. Both weight and rank of the auxiliary word increase by $`N+R`$, and target membership is unchanged. The programming changes both again by the same amount. In particular every permitted source endpoint lands on the corresponding endpoint of the fixed matrix.

## Why alternative exchanges cannot hide the tag

Fix a negative source word $Y$. Its relation space on those columns has dimension $`g+1`$. Suppose $`\sigma`$ is nonzero as a linear functional on this space. Choose any independent $`S\subseteq Y`$ spanning the columns of $Y$, of size $`h-1`$. For some $`i\in Y\setminus S`$ the unique relation on $`S\cup\{i\}`$ has tag one. Indeed these fundamental relations for the different choices of $i$ form a basis, by their identity matrix on $`Y\setminus S`$. No fixed exchange works for every choice of $S$ or tag. The argument only needs one of the alternatives after $S$ and the tag are fixed.

Consider a designated test rejecting the image of $Y$. Use its representation after quotienting the constant columns of the programming. In this representation **every independent set in the actual auxiliary matrix remains independent**, because it can be extended to a basis and the threshold is its full size. The $`h-1+N+R`$ columns on $`S,D_w`$ are therefore independent in the test. The additional column $i$ must be dependent on these columns since the whole word was rejected. In the actual representation the unique relation on $`S,i,D_w`$ uses $i$ and **every** column of $`D_w`$. This follows by projection to the source, the odd tag and the unique representation of $z$ in $`D_w`$. Omitting any one of those private columns would leave an independent set, also independent in the test. Hence in the test too the dependence uses $i$ and every selected private column. Which columns of $S$ it uses is allowed to change adversarially.

Let the test columns in this quotient be denoted by $`b(\cdot)`$. Each rejected choice $w$ therefore satisfies

```math
b(i)+\sum_{d\in D_w} b(d)\ \in\ \langle b(S)\rangle . \qquad (1)
```

For the same $Y,S,i$ and two rejected choices $`w,w'`$, addition cancels the common column and the anchors. With $`J\subseteq K`$ the linear span of all such differences, one gets

```math
\sum_j v_j \bigl(b(P_j)+b(Q_j)\bigr)\ \in\ \langle b(S)\rangle
\qquad (v\in J). \qquad (2)
```

Crucially, the right side is a **fixed** subspace even when the representing coefficients are different.

Suppose $`\mathrm{codim}_K J\lt L`$. Extend $S$ to a source basis and enable that basis in the tagged columns. Also enable all $`P_j`$, no anchors, and the $`Q_j`$ according to a common input of $H$ repeated over its $L$ copies. These are fixed wire substitutions. The source basis projects independently to the source coordinates, so the tags add no extra private directions to the actual span. On a full row rank input of $H$ the word spans the auxiliary matrix, forcing the designated test to accept by monotonicity. Otherwise the actual rank is deficient by at least $L$. The actual relations correspond exactly to the vectors of $K$ supported on the enabled $Q$ positions, using matching coefficients on $P$ and $Q$. By (2), every such relation in $J$ gives a test relation by adding coefficients on $S$, now enabled. Independent vectors still give independent relations by their $Q$ coefficients. Fewer than $L$ dimensions of relations can be lost. The test must therefore reject. This would compute unrestricted full row rank for $H$ by a single cone of cost at most $s$, impossible.

The rejected choices consequently occupy at most a $`2^{-L}`$ fraction of $K$, since they are in a coset of $J$. Empty sets of rejected choices satisfy the same estimate. This argument tolerates arbitrary changes of the rejecting test from word to word.

## Recovering the smaller scalar problem

Take uniform $`\sigma`$ and uniform independent $`w\in K`$. The tag vanishes throughout the relation space of a fixed $Y$ with probability $`2^{-g-1}`$. For the other tags, a union bound over the $k$ wires shows that on this negative input the chance of failing to certify rejection by $C^+$ is at most

```math
2^{-g-1}+k\,2^{-L}\le 1/2 .
```

All bases are accepted for every choice. With $`q+1`$ independent choices the probability that any of the at most $`2^q`$ negative inputs gets no certified rejection is less than one. Fix the choices and take the AND. This proves the first row, including every extra gate.

For the second row use $q$ disjoint groups, each with its own uniform $w$. Give source column $i$ the tag $z$ of group $i$ only. This is the simultaneous use of the coordinate functionals as tags. Its rank and number of nonbasis columns are $`h+q(N+R)`$ and $`q-h+qN`$, both within the transfer limits. On a fixed $Y$ choose any fundamental relation and take its nonbasis position $i$. Hold the choices in all groups other than $i$ fixed. Their enabled columns are independent and extend to a full basis, so they may be contracted in the test. In the actual representation they eliminate all tags other than the one at $i$. The preceding proof applies conditionally to group $i$, giving failure probability at most $`2^{-L}`$ per designated wire. The union bound $`2^q k\,2^{-L}\lt1`$ yields a single tuple of choices working on all negative inputs. The entire remaining circuit has only been restricted.

## Quantitative meaning

Under the [unrestricted external rank bound](exchanges.md#completing-the-scalar-count), if $`s\le n^a`$ for any fixed $a$, take a supplied length $`p=(\log_2 n)^{4+o(1)}`$ so that $`D_H\gt s`$ for all sufficiently large $n$. There are at most $s$ distinct designated gate outputs. For $`q=n`$, $`L=\lceil\log_2(4\max(1,k))\rceil`$ meets the first size condition eventually. Thus the residual circuit alone solves every such problem on up to $n$ positions with a linear factor for copies. Alternatively take $`q=\lfloor n^{2/5}\rfloor`$ and $`L=q+\lceil\log_2(2\max(1,k))\rceil`$. The second condition holds eventually. For example, writing $`B(n,g)`$ for the original minimum, the smaller fixed matrix of index $`t=\lfloor n^{1/6}\rfloor`$ fits using $`2M(t)\le32t^2`$ positions. For $`1\le g\lt t`$,

```math
B(t,g)\le c .
```

This includes $`g=\lceil\log_2\log_2 n\rceil`$ for all sufficiently large orders. For other gaps one can keep the same gap when it fits, or use zero-column padding within the size condition. In particular the first row has room for padding when the original gap is at most half the index and the smaller word has at most half the index in length. The gain is a reduction to the actual scalar task with raw wires, after removing the selected tests. If the raw remainder already solves that smaller task cheaply there is no contradiction. Arbitrary internal gates are not claimed to be rank tests, and no lower bound against all monotone circuits follows.
