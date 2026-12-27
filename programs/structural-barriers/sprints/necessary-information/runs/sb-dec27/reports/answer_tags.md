# How much legality must the reader recover?

**Supervisor deduction for [chain](../../../../../OBLIGATIONS.md).** In the exact private chain, preserving every forbidden triple can cost arbitrarily more tag bits than preserving the answers. The latter problem has a finite obstruction of size at most one more than the number of second labels. That bound is sharp even at optimal separate lengths. This calculation uses the [reviewed deterministic conversion](https://github.com/amcnamara/research-complexity/blob/31bdf80bfabd4965dd9837f9b832f6b7fc0e394f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check/review.md). Its application here is unreviewed.

## The completion being priced

Use the [startup notation](2026-12-27-113551-startup.md#what-the-reader-must-know-about-legality). On finite sets let $L$ be covered exactly by $r\ge1$ rectangles $`A_\ell\times T_\ell`$ across supplier versus observer and question. Suppose on $L$ we have

```math
 f(x,y,z)=D_1(\alpha(x),y,z)=D_2(\beta(x,y),z).
```

All maps are public, exact and deterministic with free local work, and the separate binary messages have fixed lengths $a\ge0$ and $b\ge1$. Fix $`\alpha,D_1,D_2`$. Allow a different second encoder using the same $`K=2^b`$ labels. Work inside a nonempty fiber $`X_c=\alpha^{-1}(c)`$. For each $z$ put

```math
 S_y(z)=\{x\in X_c:(x,y,z)\in L\},\qquad
 U_C(z)=\bigcup_{v\in C}S_v(z).
```

The observer can use $c$ when tagging $y$. For observers of one tag, forming a class $C$, complete legality to a product at each $z$. The smallest such product pairs every $`x\in U_C(z)`$ with every $`y\in C`$ active there, meaning $`S_y(z)\ne\varnothing`$. Both decoders must still agree everywhere added, with the tag used only to specify the domain. Thus $C$ works exactly when, for every $`x\in X_c,y\in C`$, some label $j$ satisfies

```math
 D_2(j,z)=D_1(c,y,z)\quad
 \text{for all }z\text{ with }S_y(z)\ne\varnothing\text{ and }x\in U_C(z).
```

Necessity follows from the smallest product. For sufficiency choose such a label separately for each pair, using any label for empty demand. Enlargements beyond this product cannot help.

**Witness size.** For a failing pair $x,y$, each label loses on some question. Keep $y$ and for each label one observer contributing $x$ at a losing question. Those at most $K+1$ observers already fail. This uses the same elementary one-witness-per-label count as the fractional-cover investigation. Here the witnesses constrain a coloring across observers. The inclusion-minimal failing sets form a hypergraph on $Y$ for each $c$. Singletons work by the original codes.

Let $`\chi_c`$ be the fewest colors with no monochromatic edge, and $`t=\max_c\lceil\log_2\chi_c\rceil`$. By the test, $t$ is the minimum fixed tag length **for this completion with these maps**. It need not lower-bound arbitrary chains. The support coloring at startup still works upon restricting suppliers, so $`t\le s(L)`$.

If $`\lvert X_c\rvert\le2`$, the bound on edge size improves to $K$. For a failing pair, the constraints already imposed by $y$ on $x$ must rule out at least one label. Otherwise every nontrivial constraint comes from a question active on the sole other supplier at $y$. Its original label satisfies all those constraints, a contradiction. At most $K-1$ further witnesses now suffice.

## Transferring the cost

For fixed $c$, use enriched questions $`(d,z)`$, where $d$ is the color. The supplier condition is membership in the union for color $d$. It is covered by at most $r$ rectangles by restricting $`A_\ell`$ to the fiber and mapping each $`(y,z)\in T_\ell`$ to $`(\mathrm{color}_c(y),z)`$. The observer condition is activity and color match. Apply the reviewed conversion separately in the fiber with first separate length zero and second length $b$. Send $c$ before the first chain payload, then forward it and the color alongside the second payload. Pad to common lengths. The reader can choose the right decoder and the chain is exact on all original triples, with

```math
 p\le a+4\sqrt{rb},\qquad q\le a+b+5\sqrt{rb}+t.
```

The [mask alternative](2026-12-27-113551-startup.md#what-the-reader-must-know-about-legality) remains available. These bounds require no address-order or probabilistic assumption.

## Sharpness and a saving

Take $K$ questions $z_j$ and $K+1$ observers $`y_0,\ldots,y_K`$. Label $i$ returns $[i=j]$ at $z_j$. Use two fibers.

* In fiber zero, suppliers are $`x_1,\ldots,x_K,x_*`$. At $z_i$ the only legal pairs are $`(x_i,y_0)`$ and $`(x_*,y_i)`$, both answering zero.
* In fiber one a single supplier is legal with all $y_i$ for $i\ge1$ at all $z_j$, answering $[i=j]$.

One first bit is necessary at $`(y_i,z_i)`$. All $K$ labels are forced up to permutation by fiber one, and each pair in fiber zero needs at most one zero. These lengths suffice. In the full color class, $`(x_*,y_0)`$ would require the absent all-zero word. Omit any $y_i$ with $i\ge1$ and label $i$ works there. Omit $y_0$ and all remaining demands in fiber zero are single-question. Fiber one always works. So a single obstruction has size $K+1$, pair tests fail, and one tag bit suffices. The startup graph is complete because the extra supplier in fiber one distinguishes each auxiliary from the center and the corresponding private incidence distinguishes any two auxiliaries.

For an unbounded saving even with the **same** domain, take $n\ge1$, $`x,v\in\{0,1\}^n`$, $`y=(u,v)`$, $`z=(u',i)`$ with both indices in $[n]$. Require $`u=u'`$ and $`x_u=v_i`$. There are $2n$ rectangles indexed by row and bit. For fixed $u$ all $2^n$ words form a support clique and colors $v$ suffice. For output $v_1$ use no first bits and a one-bit identity decoder taking $v_1$, giving $t=0$. For output $v_i$ the same separate lengths suffice via $x_u$. Merging two words differing at $i$ forces both answers at one question on a common supplier in the completed domain, so $t=n$.

If one first-message cell contains distinct words, fix a row where both supplier bits occur in that cell. For every table and every $i$, one supplier in the cell makes the query legal. The same report must therefore recover the entire table, forcing $q\ge n$. Otherwise the supplier messages are injective and $p\ge n$. Sending the table attains the bound.

## Checks and prior work

Run `python3 answer_tags.py` here. Across all 16 ordered binary decoder tables on two questions, two suppliers and three observers, the [check](answer_tags.py) enumerates legal single-observer profiles and triples up to permutation with repetition. Direct completion and witness containment agree on 467,768 nonempty groups in 66,824 instances. No triple-only obstruction occurs there. With more suppliers the sharp examples pass at $K=2,4,8$. These are finite checks of the characterization.

[Charpenay et al., v2, Theorem III.4](https://arxiv.org/pdf/2211.03649v2) study graph entropy with encoder side information. [Basu, Seo and Varshney, v2, Definition 3 and Theorem 3](https://arxiv.org/pdf/2204.02586v2) already use compatible hyperedges and a geometric radius condition for source coding under maximal distortion. The question here fixes a finite decoder, requires common labels on a product enlargement and transports an existing rectangle budget. Priority of this particular application remains open.
