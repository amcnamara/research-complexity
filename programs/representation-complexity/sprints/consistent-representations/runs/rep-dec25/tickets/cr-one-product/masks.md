# When the paid guard can be used directly

Use one paid NOT on the positive guard $G$ in a deterministic Boolean DAG with $B$ binary AND/OR gates, free constants, inputs, wires and reuse. The single output $f$ is increasing on the whole cube. Cutting the NOT and feeding **one** value to every former consumer gives $`H(x,z)`$ with $`A=H(x,0)`$ and $`D=H(x,1)`$. In particular

```math
A\le D,\qquad f=A\lor(D\land\neg G).
```

Count the positive minimum $`B_0(f)`$ under unrestricted redesign. All circuits are exact and nonuniform. Ignore unused inputs, so $`n\le B+1`$ by counting edges of the connected ancestor graph. Constants can be folded.

## First control on the previous family

Use [price (14)–(19)](../cr-common-wire/price.md) at `d0df0b59d09178c47b79b656cfde1475f31d56b6`. There $A$ accepts every strict extension of a support of $D$. In particular every input $x$ with $`D=1,A=0`$ is a minimal positive of $D$, even though supports from different branches can have different sizes. On such an input,

```math
D(x\setminus\{i\})=\neg x_i.
```

Let $`G^*(z)=\neg G(\neg z)`$, computed by swapping gates and constants in $G$. Therefore

```math
f(x)=A(x)\lor\left(D(x)\land G^*((D(x\setminus\{i\}))_{i=1}^n)\right). \qquad (1)
```

This costs at most $`(n+3)B+2`$ binary gates, including the copies of $D$, a copy of $A$ and the dual guard. It works for **any** positive guard supplying these answers. It is exactly the first deletion step of [SHARE, restriction (7)](../../../../../../../nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/restriction.md) at `9401024dc145c8eca7328190b2ed31e306896355`. A more economical use of the layers in the cited family computes the complemented inputs on each branch by prefix and suffix threshold tables, as in [price (20)](../cr-common-wire/price.md). The previous large counting bound already pays for a large circuit in $B$.

## The missing column

Use the [default language and table rules](../cr-common-wire/transfer.md) at the same pin. The positive producer is $D$. A proof chooses one tagged OR child and both AND children in the unfolding. Its support is the set of distinct raw input labels it requires. Zero has no proof and one supplies the empty support. A complete proof with support $S$ is accepted precisely if $`G(S)=0`$. Some enabled accepted proof exists exactly when the bit $J$ of that construction is one. Then $`f=A\lor J`$ by monotonicity of the total answer.

Suppose width $w$ suffices except at one physical AND with children $`L,R`$, for one prime parent column. A column is a context with that occurrence left open, all other subproofs fixed. Fix a representative with outside support $T$. The missing bit is exactly

```math
m(x)=[\exists P\in\mathcal L(x),\,Q\in\mathcal R(x):
     G(T\cup P\cup Q)=0], \qquad (2)
```

where the two families comprise the supports of child proofs contained in $x$. The context itself need not be enabled. Even for repeated reads the two choices are independent on this same word. Replacing the one table entry by a free bit gives a positive output $`C(x,z)`$ including $A$. By [the table induction](../cr-common-wire/transfer.md#building-the-tables-once), $`C(x,m(x))=f(x)`$ and the remaining cost is at most $`B+1+B(w^2+w^3)`$. A single bit suffices even if later products use this answer on both sides. It is sufficient to get (2) right wherever $`C(x,0)\ne C(x,1)`$.

## Intersections of hit patterns

Take fixed lists of masks on the raw labels of the two children. A left proof has bit $i$ when its support hits left mask $`M_i`$, and a right proof is encoded similarly with masks $`N_j`$. Write $`u(P),v(Q)`$ for the resulting strings. Suppose a positive circuit $g$ with $b$ binary gates satisfies

```math
g(u(P),v(Q))=G(T\cup P\cup Q)
```

on all proof pairs. Singleton masks always suffice at $`b\le B+n`$, by ORing the two lists and fixing $T$. Put $s$ equal to the total number of masks. If $`L(x)=R(x)=1`$, denote the two coordinatewise intersections over enabled proofs by $`\underline u(x),\underline v(x)`$.

**Test.** Replace $m$ by

```math
L(x)R(x)\land g^*\left(
   (L(x\setminus M_i))_i,(R(x\setminus N_j))_j
 \right). \qquad (3)
```

This costs at most $`(s+2)B+b+2`$ additional binary gates. For a mask to be avoided by an enabled proof is exactly for the corresponding deleted child to be true. Thus (3) is an upper approximation to (2) and is correct in the final output **if and only if**

```math
g(\underline u(x),\underline v(x))=1 \qquad (4)
```

at every false word with $`C(x,1)=1`$ and both children true. Indeed there every enabled pair is high. Failure of (4) changes the output to one. Everywhere else the upper approximation either cannot change the output or is exact. This test allows arbitrary fans, different support sizes and common raw labels. In particular it suffices if the two intersections are each attained by some enabled proof at every such word. Boundedly many alternatives for the masks and the guard description may be tried in parallel and the approximations ANDed. It suffices for one of them to reject at each required false word. All copies are then charged by summing the individual costs and adding the final AND tree.

## One missing query with many ordinary deletion rounds

Fix even $`w=2k\ge4`$ and $`r\ge2`$. Start with [price (17)–(19)](../cr-common-wire/price.md#a-total-family-with-identical-local-matrices) with one main tag $s$ and the identity permutation. Use the cheaper equivalent main term $`s[|X\cap Y|\ge k]`$ in the guard. Its two probe terms are unchanged. Thus $`L=[|X|\ge k]`$, $`R=[|Y|\ge k]`$ and

```math
D_0=LRs,\qquad
D_1=\bigvee_i Lp_i,\qquad
D_2=\bigvee_i Rq_i,\qquad
H(z)=\bigvee_{j=0}^2 D_j(z\lor E_j).
```

The $`E_j`$ test that total **logical** weight exceeds $`2k+1,k+1,k+1`$ respectively. Both threshold producers use the prefix recurrence of that source. In place of each of the $2w$ logical cell inputs use

```math
b_i=\bigvee_{a=1}^{r-1} x_{ia}\ \lor\ (x_{ir}\land c)
```

with private labels $`x_{ia}`$ and one raw bit $c$ shared by **all** cells. Use these wires everywhere in the circuit including $`G,E_j`$. The probes and main tag are raw. This is a total increasing function by positive substitution. The entire source costs $`O(wr+w^2)`$ binary gates. Each cell uses $r$ gates, counting its last AND. All threshold tables cost $`O(w^2)`$ in total, including the omitted-coordinate thresholds by prefix/suffix splits, and each use of the shared signal $`z=\neg G`$ is a wire.

On a proof support the cell hits are precisely the selected cells. Every selected cell needs its own private label. Using $c$ never activates an unselected one. Some supports include $c$, others omit it, and left and right can both require it. At each old gate the matrix is obtained by duplicating rows and columns by these alternatives. Every old proof and exterior choice is still available. This duplicates incidence without changing the prime counts or grid tests. Inside a cell the row choices have identical completed behavior. In particular the two children at its only AND each have a single proof.

At $`L,R`$ the prime columns are the $w$ membership tests supplied by the probes. The main contexts accept all $k$-sets except a specified one, hence are unions of membership tests. At the product $LR$ one must accept unequal $k$-sets. Every product of membership tests contains a diagonal pair, since a $k$-set can contain any two specified coordinates. No prime product is usable. There is just one parent column there. Elsewhere the threshold take-products have a child with one logical choice, the tag products have a literal child, and the upper ORs need no test. Thus the all-column width is $w$ and exactly one query fails. The two children have $`\binom wk`$ prime rows each, greater than $w$.

Use a mask of the $r$ private labels of each cell on its own side. In (2) the context contains only $s$, so $g$ is the threshold on the intersection of the two chosen logical sets, with $`O(w^2)`$ gates. If both children fire but no unequal pair is enabled, both sides have the same single logical choice. Thus (4) holds even for the exact query. No copies of the entire producer are needed for these masks. Reuse prefix and suffix tables for the omitted logical inputs on both sides. Specifically the missing bit is

```math
LR\land\left[
  \sum_{i=1}^{w}
  \big([|X\setminus\{i\}|\ge k]\lor[|Y\setminus\{i\}|\ge k]\big)
  \ge w-k+1\right].
```

The proof bit for the probes is $`L\bigvee_i(p_i X_i)\lor R\bigvee_i(q_i Y_i)`$, since a selected position can be included in a $k$-set of available positions. OR this with $s$ times the missing bit and with $A$. This gives $`B_0(f)=O(wr+w^2)`$ under unrestricted redesign.

**Failure of raw deletion.** Take a word $y$ with $`s=c=1`$, no probe bits, and the same $k$ cell positions on each side, all $r$ alternatives present there and none elsewhere. This is a high false input. The intersection of the enabled raw supports is just $`\{s\}`$. Even at the product, conditioning on either active membership probe leaves every one of the $r$ alternatives for every selected cell. This defeats (1) and raw singleton (3) at $y$.

At $y$ the exact depth of [SHARE's deletion game](../../../../../../../nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/restriction.md#exact-test-for-the-depth) is $`2k(r-1)+1`$. While $D$ survives, every high subset of the current word must touch each selected cell. An adversary can delete a private label of a cell with at least two remaining labels, keeping $c$ and all cells live for $`2k(r-1)`$ deletions. Conversely, always present a minimal proof of $D$ inside the current word. It is high. A surviving deletion must remove one private alternative or remove $c$. In the latter case the chosen proof used $c$, hence at least one available last alternative ceases to work. Thus the sum of the counts of usable alternatives drops by at least one on each surviving move, and it cannot fall below $2k$. One more move suffices. This is a price for that recursion. It does not bound the unrestricted minimum from below.

[Finite checks](groups.py) use the pinned proof-table convention, compute the raw recurrence and compare the positive rewrite on all logical inputs at $`w=4`$ and sampled physical inputs.
