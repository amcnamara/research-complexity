# Changing the guard and testing the limits of insertion

Use [the comparison and simultaneous gate test](https://github.com/amcnamara/research-complexity/blob/b7c28f10c187d9e82f73e5ecdedcf71ea850e3e3/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-active-unions/guard.md). Write $U,V$ for the existential queries on accepted and rejected exact pairs respectively. The active answers are identical for all eligible guards matching those answers. The size of a local list in condition (3) can change dramatically.

## How much rejection must be preserved?

A positive circuit $B$ can stand in for the guard if it vanishes on all active positives and accepts all active negatives. In particular it suffices that $`B\le V`$ and it detects **one** rejected pair in every active negative input. There is no need for $B$ to agree with $G$ on larger words with $A=1$.

Select any family of rejected exact pairs meeting this last requirement by containment. For each selected pair choose an enabled proof of $G$. Use the [two separate budgets (7)–(8)](https://github.com/amcnamara/research-complexity/blob/7929cbc31ddb7e2ac62417db665cc3edd0af0a2a/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-active-unions/lift.md#charging-physical-edges) with the exact classifier $G$ for **rejection** and these proofs. At price $`O(mk+(k+1)^4(1+z))`$ for $z$ recorded parent-child pairs of crossing sets, this gives precisely such a $B$, possibly also covering unselected pairs. An active positive contains no rejected pair by (2). Hence $`f=A\lor(D\land\neg B)`$ identically.

In (3) we may now use upper words containing **no rejected exact pair**, even if $G$ is one there. They are zeros of $B$. Thus polynomially many edge records for some selected witnesses and a constant local list of such upper words per positive pair give a polynomial positive circuit. The lists still need no implementation. If the rejected-pair query itself has a cheap positive circuit, use it directly as $B$.

## A strict improvement with large active negatives

Let $`m=3k`$ on each side. In each group take $2k$ bad positions and $k$ good ones. Write $`h_X,h_Y`$ for hitting the corresponding good positions and $`h=h_X\lor h_Y`$. At exact pairs take $K=h$, an OR section in either argument, with a constant one realized by testing the whole other group. The rejected-pair query $V$ just requires $k$ bad positions on **each** side. Use $`l=\lfloor k/2\rfloor`$ and

```math
 \begin{aligned}
 e&=[|Y|\gt k+l],\qquad G=V\lor e,\\[0pt]
 A&=D\land\big((h_X\land[|X|\gt k])\lor(h_Y\land[|Y|\gt k])
                  \lor(h\land e)\big).
 \end{aligned} \qquad (11)
```

All tests are positive. The answer of (1) is $`D\land h`$. For $D=1$ a good hit with $G=1$ forces $A$, since a hit together with $V$ implies surplus on that side. With no hit $V$ is true and $A$ false. In particular the two full bad sets form an active negative with surplus $k$ on each side. All circuits cost $`O(mk)`$ using binary prefix thresholds, updating a requirement $j$ by OR of the previous answer and the new input AND the previous answer at $`j-1`$, with constant boundary values.

Take the positive pair with $X$ all good positions and $Y$ any $k$ bad positions. Adjoin any $l$ of the $k$ remaining bad right positions. Each extension has $A=0$ and the union of two **different** extensions has $G=1$. Thus (3) for the original guard needs at least $`\binom kl`$ words there. Even test (6) obstructs the small-state circuit at widths through $l$. Use $W$ containing just all bad right labels. It triggers $e$, but inserting at most $l$ of them into that positive pair keeps $A=0$.

After changing the guard to $V$, **one word per positive pair suffices**. Choose a side with a good hit. Every $A$-zero extension keeps that entire side fixed, since it already has size $k$. Hold that side and allow every label on the other. The resulting upper word still cannot have $k$ bad labels on the fixed side. This proves a strict difference between the two local conditions for the very same $A,D,f$.

## A sharp hierarchy for tests seeing only the cofactor replies

Take $`l\ge t\ge2`$, $`k=(t-1)l+1`$ and $`m=tl+k`$. On each side partition $tl$ bad labels into $t$ blocks of length $l$ and keep $k$ good labels. Use the same definitions of $h,K,V$ and let $`c_Z`$ test a hit in every bad block on side $Z$. Set

```math
 G=V,\qquad A=D\land
 \bigvee_{Z\in\{X,Y\}} (h_Z\land [|Z|\gt k]\land c_Z) . \qquad (12)
```

Every $k$ bad labels meet all $t$ blocks. Therefore the answer is again $`D\land h`$, with charged binary price $O(mk)$ and the same exact-pair OR sections. The all-bad negative has surplus $`l-1`$ on each side.

At a positive pair fix a side with a good hit. If this side already meets every bad block, it is frozen on every $A$-zero extension, giving one upper word as in (11). Otherwise, every $A$-zero extension misses some bad block there. Indeed the side must grow before meeting all blocks. Omitting the whole missed block and allowing everything else gives a guard-zero word since only $`(t-1)l=k-1`$ bad positions remain. At most $t$ such words suffice. Consequently (4) gives polynomial cost at any fixed $t$ with $l$ arbitrarily large. This test can use far fewer words than the number of maximal active extensions. For example at the pair of all good sets one may fill all bad positions except one omitted block on **each** side. The resulting $`t^2`$ words are distinct maximal active extensions.

For the converse allow an **arbitrary monotone function** of all the observations

```math
 A(x\cup J),\qquad D(x\setminus J),\qquad |J|\le t-1 . \qquad (13)
```

At the positive pair of all good labels every insertion reply is zero since fewer than $t$ new positions cannot meet every bad block on either side. At the negative word of all bad labels every deletion reply is one since $`l\ge t`$. The observations at the positive input are coordinatewise below those at the negative input. No such function works, regardless of how many gates it uses. This even rules out all smaller instances of the state construction for this guard. Directly, (6) holds with $W$ the all-bad word. Thus the minimum width for that construction, and the smallest possible maximum list size in (3), are both exactly $t$.

The allowed circuit model also sees the **raw input bits**. The small formula $`D\land h`$ uses them, so the hierarchy is about a restricted set of observations and cannot prove a general lower bound.

[controls.py](controls.py) checks the guard states as whole truth tables on 16,384 inputs for (12) with $`t=l=2`$ and 4,096 inputs for (11) with $k=2$. It checks success at the stated small width, failure at the lower width or on the old guard, several larger probe examples, and the shortcut (7) on all 512 layer relations at $m=3,k=2$.
