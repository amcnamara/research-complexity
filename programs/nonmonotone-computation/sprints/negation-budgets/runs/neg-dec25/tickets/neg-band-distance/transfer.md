# Paying for only one direction of guard replacement

## Model and claim

On $n$ independent Boolean inputs use a nonuniform single-output DAG with free wires, inputs and constants, binary AND and OR, and a single NOT. Count every gate, including the NOT and its positive input circuit, in size $s$. Depth, fan-out and use of the complemented signal are unrestricted. Assume the output $F$ is increasing on the **entire cube**. Freeze the NOT output simultaneously at every use to zero and then to one, obtaining positive $`A\le B`$. With guard $G$ entering the NOT,

```math
F=A\lor(B\land\neg G).
```

Call $`G=1`$ high and $`G=0`$ low. For any increasing $H$ on the same bits let $`u(H),z(H)`$ count minimal ones and maximal zeros. Set

```math
\begin{aligned}
p&=\mathrm{height}\{G=0,H=1\},&
q&=\mathrm{height}\{G=1,H=0\},&
t&=\max(p,q),\\[0pt]
S_j(n)&=\sum_{i=0}^{\min(j,n)}\binom n i,&
P(G)&=\min_H (1+\min(u(H),z(H)))S_t(n).
\end{aligned} \qquad (1)
```

Height counts words on a strict inclusion chain, zero for the empty family. Write $`S_{-1}=0`$. Mixed directions of disagreement cannot occur on the same chain. The minimum is over truth functions. There is no hidden size promise on $H$.

**Full-cube bound.** Write $M(F)$ for the minimum size of any positive binary DAG for $F$, with arbitrary redesign. Then

```math
M(F)\le 3sP(G). \qquad (2)
```

In particular a polynomial total source and polynomial $P$ suffice for polynomial elimination. For $`s\le n^a`$ and $`P\le C n^b`$ the bound is $`3C n^{a+b}`$. The statement is deterministic and exact. The same construction on each draw of a circuit distribution preserves its pointwise guarantee if every drawn output is increasing on the whole cube and both caps hold on every draw. Pointwise correctness for a common increasing target alone does not supply that hypothesis.

## The direct composition

The [height transfer](https://github.com/amcnamara/research-complexity/blob/58cd61a82e92c7b8fd6cdb6340984c971c6802fe/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-guard/height.md) makes ordered positive branches $`L\le U`$ with $`F=L\lor(U\land\neg H)`$. On the full cube its two internal weight cutoffs are constants. Let $a,b,g$ denote the separate gate counts for $A,B,G$, each at most $`s-1`$. Choose a representation of $H$ by the smaller boundary, with $`m=\min(u(H),z(H))`$ entries. If built, it costs at most $`m\max(n-1,0)+\max(m-1,0)`$ binary gates by listing terms or clauses. For $`n=0`$ everything is constant. In fact the final construction need never build this representation.

For the minimal-one list $`\mathcal U`$ of $H$, or its maximal-zero list $`\mathcal Z`$, the [two mask identities](https://github.com/amcnamara/research-complexity/blob/b324db8a895f2e73ae287de5ba46b7959a931809/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/masks.md#two-exact-ways-to-combine-restrictions) give

```math
F(x)=U(x)\land\bigwedge_{v\in\mathcal U} L(x\cup v)
    =L(x)\lor\bigvee_{w\in\mathcal Z} U(x\cap w). \qquad (3)
```

For the first expression one needs **one** deletion computation to depth $q$ at the root and one insertion computation to depth $p$ at each mask. For the second exchange the directions. To see the charge, the upper branch is $`B\land(A\lor D_q)`$, with $`D_0=B`$ and one dual guard and one AND per nonterminal deletion state. The lower branch is $`A\lor(B\land E_p)`$ with $`E_0=A`$ and the dual update using OR and insertions. With $`S_j=S_j(n)`$, upper and lower copies cost at most

```math
C_U=b S_q+(g+1)S_{q-1}+a+2,\qquad
C_L=a S_p+(g+1)S_{p-1}+b+2.
```

The root branch evaluation is shared with the root state. Each state is indexed by the subset of coordinates already set to constants. At repeated positions the inputs to the dual guard are constants as in the height proof. The charge is $`C_U+u(H)(C_L+1)`$ or $`C_L+z(H)(C_U+1)`$. The $H$ circuit disappears. This already yields a polynomial, by composing prior results. The next argument removes all dual-guard work on the masked copies and sharpens the charge.

## High words that must be covered

Identify a word with the set of positions that are one. For $`0\le q\le n+1`$ define

```math
T_q(G)=\{y:\exists w\subseteq y,\ G(w)=1,\ |y\setminus w|\ge q\}.
```

Say a list $V$ of high masks covers this set if every $`y\in T_q(G)`$ contains some $`v\in V`$. Let $`c_q(G)`$ be the minimum list length. One may shrink each listed mask to any minimal one inside it. For a test in terms of the boundary alone, for each minimal one $w$ check every $`w\cup J`$ with $`|J|=q`$ and $`J\cap w=\varnothing`$. These words generate $`T_q(G)`$ upwards. At $`q=0`$ one recovers $`c_0(G)=u(G)`$.

**From two directions to one.** Given $H$ as in (1), every $`y\in T_q(G)`$ has $`H(y)=1`$. Otherwise a high subset and $q$ successive additions up to $y$ give $`q+1`$ disagreements. Hence the minimal ones of $`G\land H`$ suffice. For each such word $v$ choose a minimal one $w$ of $H$ inside $v$. All sets between $w$ and $v$ except $v$ itself have $`H=1,G=0`$. A saturated chain gives $`|v\setminus w|\le p`$. In particular,

```math
c_q(G)\le u(G\land H)
\le\sum_{w\in\mathcal U} S_p(n-|w|)
\le u(H)S_p(n). \qquad (4)
```

With the list for $H$ and the height bounds supplied, enumerate those extensions and keep the high ones. Extra high masks are harmless. These tests on fixed words can be done while specifying the wiring. No comparison with $H$ is a circuit input.

## One recursion for all masks

For $`|S|\le q`$ let the state $D_S$ use $`w=x\setminus S`$. If $`|S|=q`$ return $B(w)$. Otherwise use the positive dual $`G^*(z)=\neg G(\neg z)`$, obtained by exchanging AND with OR and zero with one. Return

```math
D_S=B(w)\land G^*((r_i)_i),\qquad
r_i=\begin{cases}
1 & i\in S,\\[0pt]
D_{S\cup\{i\}} & i\notin S.
\end{cases} \qquad (5)
```

If all coordinates are used with budget left, use all ones in (5). For any high list covering $`T_q(G)`$, set

```math
F(x)=\big(A(x)\lor D_{\varnothing}\big)
      \land\bigwedge_{v\in V} A(x\cup v). \qquad (6)
```

Every true word passes every mask by total monotonicity. High true words pass $A$. On a low true word the deletion state passes by induction on remaining depth, since $B$ accepts and every absent bit gives a passing reply at the same word or a hardwired one. Thus the vector in (5) dominates the complement of $w$, where the dual accepts.

Every false word fails $A$. If a mask is contained in it, that mask rejects. Otherwise suppose the deletion state passes. At any passing false state $w$ must be high because $B$ passes. If there is budget left, at least one present bit must have a passing child. Indeed, if none did, the vector would be bounded by the complement of $w$, making the dual reject. Such a bit has never been used. Its deletion leaves the target false. Iteration gives a high subset after $q$ actual deletions. This puts the input in $`T_q(G)`$, contradicting the cover. The argument includes $`q=0`$ and $`q=n+1`$.

There are $`S_q`$ states and $`S_{q-1}`$ updates. Every modification of a word is wiring. With $`v=|V|`$, including the final OR and binary conjunctions, the gate charge is at most

```math
b S_q+(g+1)S_{q-1}+(a+1)(v+1)
\le s(S_q+S_{q-1}+v+1)
\le 3s(S_q+v). \qquad (7)
```

For the other boundary dualize the **entire** problem. The ordered branches become $`B^*,A^*`$, the guard becomes $`G^*`$, $H$ becomes $`H^*`$, and $p,q$ swap. The same reasoning followed by dualizing the positive answer keeps all gate counts. In particular $`c_p(G^*)\le z(H)S_q`$. No NOT is used by these exchanges. This proves (2).

## An equivalent polynomial test with an additive charge

Define the following smaller certificate cost, taking the minimum over both orientations.

```math
R(G)=\min_{K\in\{G,G^*\},\ 0\le q\le n+1}
       \big(S_q(n)+c_q(K)\big).
```

Then

```math
M(F)\le 3sR(G),\qquad R(G)\le P(G)\le (R(G)+1)^2/4. \qquad (8)
```

For the middle inequality use (4) or its dual at the smaller boundary. Conversely the disjunction of the $v$ high terms in a minimizing cover lies below $K$. Its only disagreement direction has height at most $q$, since $`q+1`$ successive high words in that region would force a covered endpoint. This gives $`P(G)=P(K)\le (1+v)S_q`$. Apply the arithmetic-geometric mean inequality. This characterization concerns the cost of certificates. There is no assertion that finding a minimizing cover is efficient, or that $P$ lower bounds arbitrary circuit size.

The length in (1) is the actual number of independent bits. If $N-n$ ignored inputs are added, they can contribute to chains. In fact a nonempty directed disagreement of height $t$ between guards ignoring the same extra bits has height $`t+N-n`$ for the lifted witnesses. Project a chain and remove repetitions for the upper bound, then insert the extra bits along a longest chain for equality. One must check a witness at its stated length. A **completed circuit** can always be extended by ignoring the new inputs.

## If only the two branches have a size cap

The distinction matters even at height one. Take $`n=2m`$ bits grouped in pairs. Let $C$ indicate a pair with both bits on, and $W$ indicate that every pair is occupied. For any subset $E$ of the $`2^m`$ orientations that have exactly one bit in each pair, define

```math
A=C,\qquad B=C\lor W,\qquad
G=C\lor\bigvee_{v\in E}[v\subseteq x].
```

Both branches have linear size. The increasing guard agrees with $C$ except on the antichain $E$, so $`P(G)\le(m+1)(n+1)`$. The output is one on collisions, zero on incomplete collision-free words, and the indicator of being outside $E$ on complete orientations. Thus it is increasing. Different $E$ give $`2^{2^m}`$ different total outputs. At most $`2^{O((K+1)\log(n+K+2))}`$ positive functions have size at most $K$, by naming the two input wires and operation of each gate in order and choosing one output. Already $`K=2^{\lfloor m/2\rfloor}`$ misses some of these outputs for large $m$. This counting argument allows arbitrary redesign.

The guard can cost exponentially many gates here. A cap on the two branches alone would make the proposed sufficiency false. Equation (2) counts the whole source. The counterexample has no bearing on its validity with that charge.
