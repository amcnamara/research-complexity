# Two composition rules for a shared negated guard

## What is preserved

Use $n$ independent bits, constants and wires free, binary AND and OR, one unary NOT, arbitrary depth and fan-out. Count every gate once in the source size $s$, including the positive guard $G$ entering the NOT. The single output $F$ must be increasing on the whole cube. By [freezing the same wire at every use](https://github.com/amcnamara/research-complexity/blob/afe0a2195debf4deb4561b6d858189b0908a9134/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign/proof.md), obtain two positive branches $`A\le B`$ of size at most $`s-1`$ each, such that

```math
F=A\lor(B\land\neg G).
```

So $`A\le F\le B`$. Call an input high when $`G=1`$ and low otherwise. For the conclusions below the output is exact and the resulting positive DAG can be used with unrestricted sharing. There is no assumption that selecting the same branches by a proper subformula of $G$ would be increasing.

For example take $`G=u\land v`$, $`A=u\land v`$, $`B=1`$. It gives constant one, yet using $u$ alone drops along $`00\subset 10`$. Dually the OR guard with $`A=0,B=u\lor v`$ gives constant zero but using $u$ alone drops along $`01\subset11`$.

## Closure for unrestricted redesign

Suppose each guard $K$ has an elimination theorem with bound $`E_K(n,r)`$ for every increasing output at total size at most $r$. The theorem may inspect and redesign the entire source. Here is a way to compose two such theorems even with overlapping subguards $H,J$. Write $`[K;L,U]=L\lor(U\land\neg K)`$ for ordered branches. The equalities are

| Original guard | First eliminate $H$ to give $Z$ | Then eliminate $J$ |
|---|---|---|
| $`H\lor J`$ | $`[H;A\lor J,B\lor J]=F\lor J`$ | $`[J;A,Z]=F`$ |
| $`H\land J`$ | $`[H;A\land J,B\land J]=F\land J`$ | $`[J;Z,B]=F`$ |

For OR check first on $`J=0`$, where $`G=H`$. On $`J=1`$ the first output is one and the second selects $A$. For AND check first on $`J=1`$. On $`J=0`$ the first output is zero and the second selects $B$. Both first outputs are increasing, and $`A\le F\lor J`$, $`F\land J\le B`$ give the two required orders. These are genuine single-NOT instances at both steps.

For gate counts let $r$ pay once for separate copies of $`A,B,H,J`$ together. The first call has size at most $`r+5`$ including two branch updates, one NOT and the binary selection gates. The second has size at most $`r+3+E_H(n,r+5)`$. Thus an upper bound is

```math
E_J\big(n,r+3+E_H(n,r+5)\big). \qquad (1)
```

The order of the children can be exchanged. If the guard presentation is separate from the source, include its cost in $r$. A fixed number of binary compositions of polynomial classes stays polynomial. Iterating (1) over a growing tree can multiply size exponents. It gives no uniform polynomial for such trees.

## A stronger interface that composes through a growing tree

Write words as sets. Use insertion masks $`U_i`$, deletion masks $`D_j`$ and a positive circuit $`T(x,a,b)`$ with raw input $x$ and two vectors of formal reply bits. At an internal node the replies need not be the evaluations of any branches. For a subguard $K$ impose just two implications for **every** $x$ and every choice of replies.

```math
\begin{aligned}
K(x\cup U_i)=1 &\Rightarrow a_i=1,\qquad
D_j\cap x=\varnothing \Rightarrow b_j=1
&&\Longrightarrow T(x,a,b)=1,\\[0pt]
U_i\subseteq x &\Rightarrow a_i=0,\qquad
K(x\setminus D_j)=0 \Rightarrow b_j=0
&&\Longrightarrow T(x,a,b)=0.
\end{aligned} \qquad (2)
```

In each row the two requirements left of the long arrow are conjoined and universally quantified over their indices. At the root use $`a_i=A(x\cup U_i)`$ and $`b_j=B(x\setminus D_j)`$. On a true input every high extension is true for $A$ and the unchanged word passes $B$. On a false input every low restriction is false for $B$ and the unchanged word fails $A$. This proves exactness using **only global monotonicity**. Equivalently (2) asks for a separator of two families of vectors, including many artificial replies. This strengthening is intentional.

Count $p$ insertion slots, $q$ deletion slots and $h$ positive combining gates. Use at least one slot of each type, possibly unused. The all-ones mask on a term means setting just its positions to one. The empty mask leaves the input unchanged. For a DNF use an insertion per term and the single empty deletion. Take the AND of all these replies. For a CNF use the empty insertion and one deletion per clause, taking OR instead. These satisfy (2) by the [boundary identities](https://github.com/amcnamara/research-complexity/blob/b324db8a895f2e73ae287de5ba46b7959a931809/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/masks.md). Constants use just the appropriate empty-mask reply. A leaf may use $`a_{\{i\}}\land b_\varnothing`$. Other constructions meeting (2) can be substituted at any node.

### OR

Use the $J$ circuit as the outer circuit. Keep both families of insertion slots. For every deletion $D$ of $J$ send that slot the result of a copy of the $H$ circuit. Keep its insertion replies shared. Feed its deletion slot $E$ from the single slot indexed by $`D\cup E`$ of the parent. **Keep the raw word $x$ unchanged in every copy.**

For the first implication, a high extension for either child is high for the OR. When $D$ misses $x$, every $E$ missing $x$ has its union missing $x$, so this copy returns one. This supplies the first implication to $J$. For the second, the insertion conditions carry over unchanged. When $`J(x\setminus D)=0`$, any $E$ making $`H(x\setminus E)=0`$ makes the OR low upon deleting the union, by positivity. Thus that copy returns zero. The outer circuit now returns zero.

### AND

Keep both deletion families. For each insertion $U$ of the outer $J$ circuit use a copy of the $H$ circuit with the same raw word and deletion replies, changing insertion $V$ to the parent slot $`U\cup V`$. When $`J(x\cup U)=1`$, every $V$ making $H$ high makes the AND high at the union. Any deletion making either child low makes the AND low. When $`U\subseteq x`$, every $`V\subseteq x`$ leaves the word unchanged after union with $U$. These implications give both rows of (2).

### Charge

This gives the following recursion. Coincident masks may be merged. For a simple upper bound count them with multiplicity.

| Gate | $p$ | $q$ | $h$ |
|---|---|---|---|
| OR | $`p_H+p_J`$ | $`q_H q_J`$ | $`q_J h_H+h_J`$ |
| AND | $`p_H p_J`$ | $`q_H+q_J`$ | $`p_J h_H+h_J`$ |

If a tree is built from pieces indexed by $v$, each already satisfying (2), the final charge obeys

```math
h\le pq\sum_v\frac{h_v}{p_vq_v},\qquad
M(F)\le (p+q)(s-1)+h. \qquad (3)
```

Divide each row by the new $pq$. The coefficient of each child ratio is at most one. Only the root slots require copies of $A,B$. The formulas for the combining circuit reuse wires, including all the unchanged raw bits. This proves a polynomial size bound whenever a polynomial number of polynomial pieces admits a derivation with polynomial root slot counts. One may choose any presentation, reassociate, change which child is outer, or replace a whole subformula by a different valid piece. No gate is charged merely for indexing a list. The list and wiring are nonuniform.

The recursion alone on single-literal leaves would risk paying boundary products. The useful question is which **other** pieces satisfy (2) at low cost. [Weighted rows](rows.md) supply such pieces. The recursion remains valid with arbitrary branch dependence on every input.
