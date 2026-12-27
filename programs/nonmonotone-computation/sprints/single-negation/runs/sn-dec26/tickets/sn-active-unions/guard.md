# Blocking the guard with small sets of gates

**Positive criterion.** On the two full layers, take any accepted exact pair $z$. Look at all its extensions on which the positive cofactor $A$ still vanishes. Suppose they can be covered from above by at most $t$ words on which the positive guard $G$ vanishes. The list may change with $z$, and no circuit computing these lists is required. For constant $t$ the total increasing answer has polynomial positive size. There is no bound on the number, size or shape of the surviving **rejected** words. A more general criterion uses the size of minimal obstructions among simultaneous gate requirements.

## The active comparison

Write a word $x$ as a set on the disjoint union of the two raw $m$-element groups, or as $X,Y$ on the separate groups. Let

```math
 D=[|X|\ge k]\land[|Y|\ge k],\qquad
 f=A\lor(D\land\neg G),\qquad A\le D,\quad 2\le k\le m . \qquad (1)
```

Assume $f$ increasing on the whole cube and both $A,G$ positive, with $A$ zero on exact pairs of $k$-sets. A word with $D=1,A=0$ is active. On the exact pairs let $`K=1-G`$, with the two OR section conditions of the question. Count physical binary AND and OR gates and the source NOT once, with unrestricted sharing, constants and wires free, arbitrary depth and nonuniformity.

Let $U$ ask whether some enabled exact pair is accepted, and $V$ whether some enabled exact pair is rejected. These are semantic queries, with **no cost assumption** on positive evaluation. Then

```math
 f=A\lor U,\qquad U\land V\le A . \qquad (2)
```

Indeed, an accepted pair forces all its supersets into $f$. A rejected pair forces $G$ on all supersets. At an active word all its exact subpairs are active and must have the same answer, since the guard and the output are both increasing and are opposite there. This proves (2), also when $D=0$. In particular an unmasked lower bound for $U$ alone need not apply to $f$. The only negative inputs a separator must respect have $D=1,A=0,G=1$. It suffices for a positive separator to accept the accepted exact pairs, because every active positive contains such a pair.

For any accepted exact pair $z$, require words $`b_1,\ldots,b_t`$ such that

```math
 G(b_i)=0,\qquad y\supseteq z,\ A(y)=0
 \ \Longrightarrow\ \exists i,\ y\subseteq b_i . \qquad (3)
```

Use $`t\ge1`$ and repeat words as needed. All such $y$ already have $G(y)=0$ by monotonicity of $f$. The words $`b_i`$ can themselves have $A=1$. One can always take all maximal eligible extensions. The hypothesis concerns compression *locally above each positive pair*. It imposes no global list of tests.

## A positive circuit without access to the lists

Let $s$ be the entire source size, $a$ the cost of $A$, and $N$ the number of physical vertices of the guard, including its raw leaves and constants. Reuse a single leaf per label and per constant, so $`N\le s+2m+2`$. Order the vertices with children before parents and leaves first. A state is a set $S$ of at most $t$ vertices. Its positive bit $`F_S(x)`$ tries to certify that the requirements in $S$ cannot all hold on one extension of $x$ still avoiding $A$. The circuit uses

```math
 L_t=\sum_{j=0}^{\min(t,N)}\binom Nj,\qquad
 S_0(f)\le s+2+(a+2t+3)L_t . \qquad (4)
```

For each state compute also $`C_S=\bigvee_{R\subseteq S}F_R`$. For a set $B$ of size $`t+1`$ use $`C_B=\bigvee_{v\in B} C_{B\setminus\{v\}}`$ when required. Thus $`C_B`$ always asks for some successful subset of size at most $t$.

* If only leaves remain, use one if constant zero is required. Otherwise use $`A(x\cup J)`$ where $J$ consists of all required raw labels. A required one is free. This includes the empty state.
* Otherwise remove the highest vertex $v$, leaving $R$. For $`v=u\lor w`$ set $`F_S=F_{R\cup\{u\}}\land F_{R\cup\{w\}}`$. Either alternative could satisfy the requirement, so both must be blocked.
* For $`v=u\land w`$ set $`F_S=C_{R\cup\{u,w\}}`$. Both children are required. A blocked subset suffices to block the larger request.

Use sets even when both wires come from one vertex. These are truth requirements on physical gates, with no constraint that a proof use the same branch on two reads. Rank a state by summing $`2^i`$ over its vertex indices $i$. Replacing the highest vertex by lower ones strictly lowers this rank, even when followed by taking subsets. After $`F_S`$ compute $`C_S`$ as its OR with all the one-deletion values of $C$. All dependencies are to earlier states. The rank is just an ordering of the wiring, never an input or a paid counter.

**Soundness.** For any $x$ and any $`y\supseteq x`$ with $`A(y)=0`$, a successful $`F_S(x)`$ implies that some vertex in $S$ is false at $y$. At leaves this follows because $`x\cup J\subseteq y`$ if all the required labels hold. For OR a true gate would supply one successful child choice and for AND it would satisfy every subset of the expanded requirements, in either case contradicting the corresponding earlier certificate. In particular at a negative active input take $y=x$. No assumption like (3) is used in this direction.

**Completeness at $z$.** If no word of its list makes all of $S$ true, then $`F_S(z)=1`$. For leaves with no zero, $`A(z\cup J)=0`$ would produce a covering list member containing $J$ by (3). For OR both expanded requests still fail on every list member. For AND the expanded requirements fail together on every list member. **Choose one failed requirement per member**, at most $t$ different vertices altogether. This subset is itself jointly impossible on the list. Its earlier state therefore succeeds. This induction uses only the existence of a list for the particular $z$ under test.

Let $r$ be the guard output. By (3) this proves $`F_{\{r\}}(z)=1`$. Thus use

```math
 A\lor (D\land F_{\{r\}}). \qquad (5)
```

Each state needs at most one pinned copy of $A$, at most $t$ binary ORs to form its accumulated answer and at most $t+1$ gates for the transition including any overflow. Charge the original positive computations of $A,D$ at most $s$ and two more gates for (5). This proves (4) including all shared uses. It adds no raw inputs or negations. The proof did not require the section conditions. They are relevant when seeking sharper tests of (3).

## A broader condition and a local obstruction

For each $z$, take the family of all $`A=0`$ extensions above it. On this family each guard vertex defines the subset where it is true. It suffices that whenever at most $`t+1`$ of these subsets have empty intersection, some at most $t$ already have empty intersection. Indeed the only place that needs pruning is an AND overflow from $t$ to $`t+1`$. Use the same proof of completeness on this whole family. This is a local Helly condition on **gate truth sets**. It can hold without a small list of maximal extensions. One can instead test any larger family of guard-zero words covering the actual extensions, as in (3).

There is a matching way to **disprove success of these states** at a given $z$. Exhibit a word $W$ with $`G(W)=1`$ but

```math
 J\subseteq W,\quad |J|\le t\quad\Longrightarrow\quad A(z\cup J)=0. \qquad (6)
```

Then no state whose requirements are true at $W$ can succeed at $z$, by the same soundness induction with (6) at the leaves. This need not be a real rejecting extension of $z$. In particular (6) gives no general lower bound for a redesigned circuit that may use the raw inputs.

[Guard.lean](Guard.lean) checks the finite pruning lemma and the two inductions together for abstract gate valuations and a decreasing rank, assuming the terminal implications. It uses the mathematical definition of $C$ as an OR over subsets of size at most $t$. The wiring that shares these ORs, its price and the construction of the terminal implications are proved above.

For $t=1$ the test is the dual guard applied to the replies $`A(x\cup\{i\})`$, up to the empty-state test. This uses the [insertion replies](https://github.com/amcnamara/research-complexity/blob/49b3e588e7c0e8241f9cc8b35f9ed10fbb80b09e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-all-pairs/transfer.md#from-independent-choices-to-balanced-choices) on all coordinates. Here (3) justifies that simultaneous use at positive minima. [The earlier mask correction](https://github.com/amcnamara/research-complexity/blob/b871492035f821a02862a4017c1edd9c4b1bcbc2/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-guard-prior/cover.md#a-sufficient-condition) inserts a **global** list of guard witnesses. In (3) there need be no such list.
