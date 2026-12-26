# Both branches matter even with identical Boolean cofactors

Here the **entire** original library is always available. Changing where a guard enters two linear-size positive branches changes the cost of [weighted proofs](votes.md) from three states to exponential. The input bits, fixed balanced guard, frozen functions $A,B$ and target $F$ are identical. This gives a two-parameter test for how much internal information is sufficient and necessary in that proof model.

## Two independent places to inject the same guard

For $`k=2^t\ge4`$ take $`G=C_{t+3}=(L\lor L')\land(P\lor Q)`$ on $`N=64k^2`$ inputs. The four children are $`C_{t+2}`$. In $Q$ use two distinct $`C_{t+1}`$ children for arrays $D,E$. Within each use exactly [the parity layout](parity.md#a-positive-computation-in-two-orders), with two data ports and two mates per cell. Use the same odd target vector $b$ in both arrays.

For an array $Z$ write $R(Z)$ for the AND of the row tests for admitting even parity, and $S(Z)$ for the OR of the column tests for admitting parity different from the target. Use (13) on consecutive halves in each line. On all words

```math
R(Z)\ \Longrightarrow\ S(Z). \qquad (21)
```

Indeed complete the rows evenly and take the columns of that same choice. Their total is even, so some column must miss its target.

Write $`R_1(Z)`$ for the computation with every data port first ORed with $G$, and $`S_1(Z)`$ for the computation with every port first ANDed with $G$. More generally, for powers of two $`1\le w\lt k`$, compute both attainable parities **unmasked** on each consecutive block of $w$ cells of the line. Then OR each block flag with $G$ for $`R_w`$, or AND each with $G$ for $`S_w`$. Finish the same parity trees above the blocks, and aggregate lines as before. At $`w=k`$ leave the entire computation unmasked, including the aggregation, so $`R_k=R`$ and $`S_k=S`$.

Independently choose powers of two $`u,v\in[1,k]`$. Build

```math
B=R_u(D)\lor R_1(E),\qquad
A=S_1(D)\lor(G\land S_v(E)),\qquad
F=A\lor(B\land\neg G). \qquad (22)
```

These are the actual gates. There is one copy of $G$, one NOT and arbitrary sharing. On low words $`(A,B)=(0,R(D)\lor R(E))`$. On high words $`(A,B)=(S(D)\lor S(E),1)`$. The all-present masks on $E$ ensure the latter one even when $`u=k`$. The extra AND on $E$ ensures the low zero even when $`v=k`$. Thus $`A\le B`$ and the two frozen **functions** are identical across the family. Each source has at most $`N-1`$ guard gates, $`24k(k-1)`$ gates for four collections of line sums, $`8k^2`$ masks, $`4(k-1)`$ aggregation gates and six other gates including the NOT.

All inputs are essential. For any data port set $`L=L'=0`$, leave the other array empty and put a single complete row-even orientation in its own array using that port. Deleting the port kills the row. For a different input use a minimal one through that input in the guard, filling selected bottom ORs in the arrays by mates only. Add a single column of wrong parity, one port per cell, in an array avoiding the specified input. This cannot complete a bottom AND in a previously unused cell since the other OR of that cell remains empty. The guard stays pivotal, including when the specified input is a mate. The high word passes a column test, the low word fails both row requirements.

## Exact polynomial regime

Let $`m=\min(u,v)`$, $`a=k/u`$ and $`c=k/v`$. Count states of (1) with the **ordinary conjunctions of individual original taps**, without any extra predicates. A proof with $`s'`$ distinct states must satisfy, for $`m\lt k`$,

```math
s'\ \ge\ \frac{1}{10k}
    \exp\!\left(\frac{\lfloor k/(8192m)\rfloor}{64}\right).
\qquad (23)
```

A proof exists with $`O(k^2+ka2^a+kc2^c)`$ states, references and binary gates, including source retention and assembly. Consequently a polynomial family of these proofs exists exactly when $`k/m=O(\log k)`$. Uniformly in the two parameters there is a linear-size unrestricted positive implementation.

**Both computations exposed.** At $`u=v=k`$ take

```math
J=R(D)\lor S(E). \qquad (24)
```

Both arguments are genuine pre-existing positive gates, one in each branch. A left word in $U$ satisfies $R$ on at least one whole array. Then (21) proves $J$. A right word in $V$ fails both $S$ tests, so (21) excludes $J$. Each argument has left words it handles alone by leaving the other array empty. An OR state and two terminals suffice. Replacing the NOT by that OR in (22) costs no extra gates in total. This proves global monotonicity and gives the uniform linear redesign even when the supplied source has different parameters.

**General upper bound using only actual taps.** Split the left side at the actual gate $`R_1(E)`$. For its zero part $`U_D`$ we must have $R(D)$. For its one part $`U_E`$ we have $R(E)$. Both duties use the whole of $V$ on the right. Combine them by OR. Where $u$ or $v$ equals $k$ use the corresponding terminal of (24) directly.

* For $`U_D`$ use the [block construction for rows](width.md#upper-bound-on-unrestricted-words) with $a$ blocks per row. Both flags of every such block are actual taps of $`R_u(D)`$ **before** the mask. An empty block is named by two zeros. Any specified singleton parity is named by requiring one flag to pass and the other to fail. Every right word fails $R(D)$ by (21), so the AND of the row cases with their flag ORs has the required duty. All terminal outputs already exist.
* For $`U_E`$ use the opposite construction. For every column and every string of $c$ block parities giving the wrong column sum, take the AND of the corresponding flags from $`S_v(E)`$ before the mask. Its left side is $`U_E`$ restricted by those flags being one. Its right side is $V$. At least one required flag is absent on every right word since $S(E)$ fails there. Thus the AND has a proof from terminal taps. OR over these column cases. They cover $`U_E`$ by (21). Nothing requires an offered symbol in a block to be unique.

The cases cost $`O(ka2^a+kc2^c)`$ including all their child references and binary implementation. Add the actual cofactor circuits only once and two gates for assembly. Descriptors can share their common restrictions. The wide proof merges in this construction are just AND and OR.

**Three states are optimal at full exposure.** No tap alone works. On the two slices below, use $`u=v=k`$. Any computation internal to just one array fails as a separator on the slice with that array empty, since its inputs there are fixed or increase with the guard. The guard wires outside the arrays are ordered as well. The only remaining gates combining arrays are $A,B$ and frozen selector gates, all constant on these slices. A proof with two states could only refer to repetitions of one terminal. Point masses in (1) then require that terminal to solve the whole problem.

## Why the smaller of the two widths controls the cost

For (23) we apply only the **slice argument** proving [the lower bound in (19)](width.md#two-restrictions-for-the-lower-bound). That argument used the one-choice row-even and prescribed-column words, so it applies to any proof valid on those two sets, with the same label and terminal conditions. Restricting an existing proof to a slice preserves (1), since we can use distributions supported there. On both slices set $P$ and the mates to one and toggle $L,L'$ uniformly from zero to one. Set unused guard inputs in $Q$ to one.

1. If $`m=u\lt k`$, keep $E$ empty on both sides and use the parity slice on $D$. Then $`R_1(E)`$ is zero on the left and one on the right. Every wire of that computation is ordered and constant on each side. $`S_v(E)`$ is zero throughout. The unmasked gates inside the $u$-cell blocks of $D$ give predicates on at most $u$ cells per gate. From the masks up, the taps of $`R_u(D)`$ are exactly the corresponding values of the port-masked computation on this slice. On the left the masks pass the ordinary flags and on the right they give two ones. The $`S_1(D)`$ computation is already port-masked.
2. If $`m=v\lt k`$, keep $D$ empty and use the slice on $E$. The computation $`R_u(D)`$ is ordered and constant on each side, even for $`u=k`$. The $`S_1(D)`$ gates all vanish. The unmasked gates inside the $v$-cell blocks of $E$ give predicates of at most $v$ cells each. Above them the $`S_v(E)`$ masks reproduce the port-masked computation, using two zeros on the left and the ordinary flags on the right. $`R_1(E)`$ is already port-masked.

In both cases $`A=0,B=1`$ on both sides, and the additional AND in (22) is zero. All remaining selector gates in the two frozen copies are constant on each side and ordered. The guard has the same ordered constant traces on non-data gates because the mates are on. Each terminal not already covered by those ordered taps or the parity source is a positive block computation supported on at most $`m\le k/2`$ cells, as allowed in (19). Thus **every** tap satisfies the required conditions. This proves (23) even if the larger parameter equals $k$.

In particular each branch, separately, can be the limiting one. This conclusion does not rely on forbidding access to any source gate. The obstruction concerns the verification of shared partial answers by (1). An [affine merge](affine.md) for each array from its data ports followed by OR, using $`U_D,U_E`$ as above, gives linear positive size at every pair of parameters.
