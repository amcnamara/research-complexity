# When keeping two gate requirements helps

The [local list condition (3)](https://github.com/amcnamara/research-complexity/blob/b7c28f10c187d9e82f73e5ecdedcf71ea850e3e3/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-active-unions/guard.md#the-active-comparison) also follows as a sufficient condition from an earlier recursion. The stronger condition on intersections of gate truth sets can succeed with **exponential** lists, even on inputs that defeat both directions of that recursion and the [OR section tests](https://github.com/amcnamara/research-complexity/blob/f03233f404cd98ae122ba1fdf91f308cba84db94/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-active-unions/sections.md) together.

## What follows already by iterating insertion

Use the [two updates (10) for disagreement height](https://github.com/amcnamara/research-complexity/blob/d3ff82d7f2e83388c74a4676e41cfb2ddee86cce/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-guard/height.md#two-directed-approximations) on the full cube with cofactors $A,D$. Write $`G^*(b)=1-G(1-b)`$, computed by dualizing the gates. Use $`E_0=A`$, $`P_0=D`$ and

```math
 E_{j+1}(x)=A(x)\lor G^*((E_j(x\cup\{i\}))_i),\qquad
 P_{j+1}(x)=D(x)\land G^*((P_j(x\setminus\{i\}))_i).
 \qquad (17)
```

At an active negative every $`E_j`$ vanishes. Present coordinates give a zero child by induction, so $G$ fires on the zero entries. At an accepted pair $z$ with (3), $`E_t(z)=1`$. Indeed at any $`x\supseteq z`$ covered by at most $j$ of its list members, $`E_j(x)=1`$. If $A(x)=0$, at least one member covers $x$. Pick one. Every label outside it removes this member, so the corresponding child succeeds by induction. The zero entries are contained in that member and cannot trigger $G$. This also works when the implementation replaces replies on previously inserted positions by zero, since they are already inside the chosen member.

Thus (5) with $`E_t`$ in place of the gate test already works, at cost $`O((s+1)\sum_{i=0}^{\min(t,2m)}\binom{2m}{i})`$ by sharing pinned copies. For $`t\gt 2m`$ use one positive term per accepted exact pair and combine with $A$ by (2). All subset products can be built in $`O(2^{2m})`$ gates by adjoining one label at a time. The local cover is a sufficient hypothesis for that older construction. Below is a case where the gate test itself adds force.

## Two simultaneous requirements versus a succession of single insertions

Take $`r\ge1`$, $`k\ge2`$, $`l=\lfloor k/2\rfloor`$ and $`m=3k+r`$. Use disjoint raw copies of the following positions on the two sides.

* A core $C$ of $`k-1`$ labels.
* Tails numbered $`0,1,\ldots,r`$.
* A separate set $L$ of $2k$ labels.

Let $H$ mean a hit in $L$ on either side. Let $M$ be the OR of the $r$ two-leaf products matching a **nonzero** tail on both sides. Let $h$ mean any of the following.

* Tail zero occurs.
* Two distinct tail indices occur, counting both sides together.
* Both an $L$ label and a label outside $L$ occur.

Let $p$ indicate that a side exceeds size $k$ and $e$ that a side contains more than $`k+l`$ labels in $L$. Use

```math
 \begin{aligned}
 G&=([|X\cap L|\ge k]\land[|Y\cap L|\ge k])
       \lor([C\subseteq X]\land[C\subseteq Y]\land M),\\[0pt]
 A&=D\land(e\lor(h\land p\land(H\lor M))),\\[0pt]
 f&=D\land(e\lor h).
 \end{aligned} \qquad (18)
```

Implement the core conjunction separately from $M$ and use a binary OR tree on the tail products. All charged sizes are $O(mk)$ including the source NOT, using prefix thresholds and testing presence per tail index before a threshold of two.

To verify (1), in $D$ with $h=0$ the word is entirely in $L$ or both sides consist of the core and the same single nonzero tail. In either case $G=1$. If $h=1$ and $G=1$ then $H$ or $M$ holds and some side must exceed size $k$, since all exact rejections have $h=0$. Thus $A$ forces precisely the necessary corrections, with $e$ also forcing acceptance. It vanishes on exact pairs. For a fixed exact left set the rejected right sets are all $k$-subsets of $L$, one particular core plus tail set, or the empty family, according as the left set lies in $L$, is core plus a nonzero tail, or is anything else. Testing the complement of the indicated set by an OR, or all labels in the last case, gives the required section. The other direction is identical.

**Gate test.** Above a positive pair with $H$ or $M$, any strict growth makes $A=1$, giving (3) with one member. Above any other positive pair, the $A$-zero extensions are exactly the extensions avoiding $L$ and never taking both copies of a nonzero tail. On this family all $L$ gates are constant, every tail product and their ORs are false, and core requirements simply require positive core labels. Other than constants the gate truth sets thus require core labels or a single raw tail. Joint failure of any collection already occurs on at most two requirements. Indeed take the union of the requested labels with the original pair. The only possible obstruction is a forbidden tail match, witnessed by one or two requirements, or an individually false gate. This gives the [local intersection condition](https://github.com/amcnamara/research-complexity/blob/b7c28f10c187d9e82f73e5ecdedcf71ea850e3e3/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-active-unions/guard.md#a-broader-condition-and-a-local-obstruction) with $t=2$.

**Lists and single insertions.** At $z$ with the core and tail zero on each side, choose exactly one copy of each nonzero index. These $`2^r`$ extensions all avoid $A$, while the union of any two distinct choices triggers $G$. Each needs its own list member. Moreover $`E_j(z)=0`$ through $j=r$. More generally start from $z$ with at most $`r-j`$ distinct nonzero tails added, one copy each. At $j=0$ the claim follows from $A=0$. Otherwise choose a fresh index. Inserting either copy separately gives zero at depth $`j-1`$, as does choosing any core label already present. These zero entries trigger $G$ together. Previously inserted positions may again be marked zero. The width-one gate test also fails by (6).

**Combining the probes.** Every pair $y$ of $`(k+l)`$-subsets of $L$ is a maximal active negative, since a new label forces $e$ or makes $h,p,H$ all true. It has $`P_j(y)=1`$ through $j=l$ since all deletions of at most $l$ labels preserve $D$ and $G$ is false on the empty word. Previously deleted entries may likewise be marked one. For any list of fewer than $`(4/3)^{k-c}`$ section tests (14) with $`d\le c\le k`$, some such $y$ contains no listed shift. This follows from the same sampling estimate as in [the second control for (16)](https://github.com/amcnamara/research-complexity/blob/f03233f404cd98ae122ba1fdf91f308cba84db94/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-active-unions/sections.md#neither-bounded-condition-implies-the-other). All listed tests return one there.

Consequently the answers at $z$ are coordinatewise below those at this $y$ for **all** these root replies $`E_0,\ldots,E_r,P_0,\ldots,P_l`$ and listed section tests together. Every positive combination fails. Even adding the raw guard **output** preserves the comparison. Taking $r=k$ gives linear recursion depths and an exponential list requirement for fixed $c$. The allowed redesign sees all raw bits and can use the gate test or just the displayed formula for $f$. This is a separation of the stated tests only. [matched.py](matched.py) checks a small instance at $k=r=2$ on all 65,536 words. A diagnostic on the raw insertion reply found 3,460 false positives in round one, all outside $D$. The recombination (5) matters.
