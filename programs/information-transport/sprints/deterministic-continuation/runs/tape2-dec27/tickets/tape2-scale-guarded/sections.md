# The remaining question involves just two sets of terminal answers

Use the [same guarded core](spares.md#experiment-and-notation) $G$, of minimum cost $c$. Let $`\mathcal W_j(G)`$ have the meaning in [the grouping theorem](groups.md#counting-tables-by-a-fixed-number-of-selected-bits). The terminal slice $T$ fixes final $Z$ and $y=1$. A **section** fixes all selected bits and records one table on $`r_1,r_2,p`$ at $z=1$ on $T$. Thus its length is $`4\cdot2^a`$. Different circuits giving the same table count only once.

Define two sets, independent of the growing number $t$ of selected inputs.

* $`\mathcal R_1`$ is the set of sections at $x=1$ from $`\mathcal W_1(G)`$, with budget $`c+4`$.
* $`\mathcal R_0`$ is the set of sections at $`x_1=x_2=0`$ from $`\mathcal W_2(G)`$, with budget $`c+5`$.

**Section theorem.** For every $`t\ge2`$, the set of sections at all selected bits high is exactly $`\mathcal R_1`$. The set of sections obtained with **at least one** selected bit missing is exactly $`\mathcal R_0`$, even if one requires all selected bits low when collecting that set. For the guarded experiment with $`t=2k\ge8`$, write $Y$ for all legal first endings. Then

```math
 \max\{2^t,|\mathcal R_1|,|\mathcal R_0|\}
 \le |Y|\le 8^t |\mathcal R_1|\,|\mathcal R_0|^{255}.
 \qquad (4)
```

In particular more than every fixed power requires large variation over the **core** coordinates. It cannot come merely from assigning different labels to the selected inputs.

## The cost of one section

Given a core-coordinate table $V$ on $T$, write $`H_{i,V}(z,w)`$ for $G$ at $z=0$, for $`i\land G`$ off $T$ at $z=1$, and for $V$ on $T$ at $z=1$. Here $i=1$ for all selected high and $i=0$ otherwise. There are no selected or spare coordinates in this function.

In a minimum trimmed circuit for a completed word in $`\mathcal W_t(G)`$, specialize just the $t$ selected bits to the desired assignment. Propagate constants, keeping $z$ **free**. Every selected bit had a path to the output by the marker. All specializations are nonconstant because $z=0$ gives $G$. Write $h$ for the number of gates getting a constant input and $j$ for the number getting two. Count the $`h+j`$ incoming constant pins. Each selected bit supplies at least one pin, and each gate with two constant inputs supplies a further pin since its output is constant. So $`h\ge t`$. Every such gate disappears. In particular

```math
 C(H_{i,V})\le c+3. \qquad (5)
```

The high section is in $`\mathcal R_1`$ simply by setting all but one selected input high and saving one gate per restriction at the marker. Conversely, plug the conjunction of any $t$ selected bits into the single input, paying $`t-1`$ gates. This proves the high-section equality.

For a missing section with $`C(H_{0,V})\le c+2`$, replace the $z$ input of that circuit by $`z\land\neg x`$ at cost two. The resulting one-selector circuit gives $G$ at $z=0$ and at $z=x=1$. At $z=1,x=0$ it has precisely the required missing section and vanishes off $T$. Plugging $`x_1\land x_2`$ in place of $x$ puts $V$ in $`\mathcal R_0`$ at price at most $`c+5`$.

## Tight specialization

Suppose now $`C(H_{0,V})=c+3`$. Then $h=t$ for the indicated assignment. Equality in the pin count has three consequences.

1. Each selected bit has exactly one use and every gate receiving two constants has exactly one use.
2. No gate with only one constant input gives a constant output under propagation, since it would supply another incoming pin. This excludes an encountered NOT and every absorption at a mixed gate.
3. Thus gates using only selected bits are binary trees with distinct leaves, each feeding a single mixed gate by a neutral input. Every selected bit belongs to one of these trees, which may also consist of a bare input. The tree functions are conjunctions. Indeed, fix all other selected bits high and use the marker with $z=1$. The answer must equal the conjunction of this tree's inputs and they have no other outlet. A monotone tree determining this nonconstant conjunction must equal it. Equivalently, an OR along any leaf path would hide that leaf at the all-high assignment.

The word depends on the selected inputs through these tree values. The assignment giving $V$ has value high in every tree feeding an AND and low in every tree feeding an OR. Let $l$ be the number of the latter trees. At least one is required for a missing section. It remains to bound $l$.

### Propagate only ones

In the same circuit set **all** selected bits high. Use a partial propagation. Pass a one through an AND with two known ones, or through an OR with any known one. Never mark a zero. Count gates with one or more incoming marked pins as $d$ and those with two as $b$. Each of the $l$ mixed ORs gets exactly one marked pin. A second marked pin would give one at the critical assignment and would still give one if a leaf of that OR's tree flipped. The tree reaches the circuit only through this OR, so the other operand is independent of it. This would contradict the marker.

Each of the $b$ gates and the $l$ ORs sends a marked value onward, since the output remains nonconstant. Counting incoming marked pins gives

```math
 d+b\ \ge\ t+b+l,\qquad d\ge t+l.
```

Each counted gate can be removed, including a NOT of a known one. The important extra unit is

```math
 \text{original size}\ \ge\ c+t+l+1. \qquad (6)
```

If $`d\ge t+l+1`$, simply specialize $z=0$ after removing those gates. Otherwise equality holds and **every** one-marked-pin OR is one of the $l$ mixed ORs, as any other such OR would send an additional marked pin. Follow a path from $z$ toward the output. While passing through counted gates it carries precisely $z$. In fact the other operand at a counted gate on this path is a marked one, and the path itself is unmarked. A counted OR here would be one of the $l$ ORs with other operand $z$, equal to one at the critical assignment, again hiding its tree. A counted NOT cannot have an unmarked operand. So only ANDs passing $z$ are possible until an uncounted gate is reached. The path cannot go all the way to the output with value $z$ since $z=0$ gives nonconstant $G$. At the first uncounted gate the additional restriction $z=0$ now saves a further gate. This proves (6), even if the all-high word happens to be semantically independent of $z$.

Consequently $`l\le2`$. In all trees entering an AND set all leaves high. In each of the $l$ other trees keep one representative and set the others high. Alternatively remove the tree gates directly, bypass the mixed ANDs and retain the $l$ mixed ORs. This saves $`t-l`$ gates. The reduced circuit costs at most $`c+l+3`$ and the all-low representative vector produces $V$. For $l=1$ use one more gate for a two-bit conjunction. Thus $`V\in\mathcal R_0`$. Conversely any two-selector witness lifts to any $`t\ge2`$ by two nonempty conjunctions and the all-low section survives. This proves the missing-section equality.

## Counting different answers

For $`t\ge8`$ each table on eight selected bits is determined by one high section and its 255 other sections. By the section theorem this gives at most $`|\mathcal R_1|\,|\mathcal R_0|^{255}`$ possibilities. The [exact partition union](groups.md#counting-tables-by-a-fixed-number-of-selected-bits) contributes at most $`8^t`$ choices to restore all selected labels. We do not assert that sections can be chosen independently. The two lower bounds by section counts follow by projecting actual tables. For the third, the [parent's upper construction](https://github.com/amcnamara/research-complexity/blob/5c7b66a1619ec5eb7a5687129f8af64e00191fdf/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-prefix-guards/guards.md#the-unchanged-columns) works for any subset of the $t$ individual selected bits, even one splitting a bundle. At $y=1$ and a nonfinal $p$ the subset conjunctions distinguish all $`2^t`$ answers. Together with the fixed payload and absence of spares this proves (4).

## A useful stricter test for the high section

If $`C(H_{1,V})=c+3`$, the same tight specialization proof applied to the all-high assignment shows that **all** tree values enter through neutral ANDs. For one representative, the single extra input can therefore only force a group of pins on one existing source to zero. For a tight low section, one or two ORs suffice to force groups of pins high. The next question concerns the values of the resulting ordinary circuits on $T$. Counting their syntactic presentations could badly overestimate (4).
