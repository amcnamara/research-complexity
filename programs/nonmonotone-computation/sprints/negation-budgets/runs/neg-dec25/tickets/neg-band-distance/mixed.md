# What the earlier mixed tests can do

Compare [guard (9)](family.md) with the original, unmodified guard as input to each test. The target is any total increasing bit with the frozen branches described in [the transfer](transfer.md). The earlier height theorem already implies a polynomial simulation **when composed** with the collision mask identity. The question here is what changes compared with applying the earlier tests directly to the given guard.

## Branch sites

Use the [SIGN interface](https://github.com/amcnamara/research-complexity/blob/77c773cf3b3473c8a9b6161e58d933cd1cc54521/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-pairs/calls.md#interface-and-statement). A site asks for $`A(w),B(w)`$ on the same word $w$ computed positively from the raw input and, if adaptive, previous replies. Between sites allow arbitrary positive gates and sharing for free when proving a lower bound. Fix the wiring or distribution for all compatible branches at a given guard, with cap $Q$ on every draw and pointwise error $`\epsilon\lt1/2`$. Write $`\alpha=1-2\epsilon`$. This interface includes every construction in the transfer after counting the branch calls separately. [The price calculation](price.md) also charges gates for the upper bounds.

For any $`X\subseteq Y`$ with $X$ low and $Y$ high, use targets $`h_X(w)=[X\subseteq w]`$ and $`g_Y(w)=[w\not\subseteq Y]`$. For either target $f$ take $`A=G\land f,B=G\lor f`$. The two experiments require one and zero respectively. Both sources have linear size for fixed $e$. For the same seed, with probability at least $`\alpha`$, some branch answer must drop from one to zero. At the first drop, the query words $l,r$ are ordered. By [the ordered comparison](https://github.com/amcnamara/research-complexity/blob/58cd61a82e92c7b8fd6cdb6340984c971c6802fe/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-guard/core.md#why-missing-the-condition-defeats-all-postprocessing),

```math
X\subseteq l\subseteq r\subseteq Y,\qquad
\begin{cases}
G(l)=G(r)=1 & \text{for an }A\text{ drop},\\[0pt]
G(l)=G(r)=0 & \text{for a }B\text{ drop}.
\end{cases} \qquad (13)
```

For instance on a drop of $A$, acceptance implies $`G(l)=1`$ and $`X\subseteq l`$. Then $`G(r)=1`$ forces $`r\subseteq Y`$ by rejection. The other case starts at rejection of $B$. The two positive targets are easy to compute separately. None of the bounds below measures the minimum DAG size after inspecting their descriptions.

### Limited deletions

Take $`X=\{L\}`$ and let $Y$ range over all $`2^{m-1}`$ full orientations containing $L$. Even if each adaptive site can insert arbitrarily many positions, suppose it deletes at most $`e-1`$ relative to its original input. A $B$ drop is impossible. Its upper query would retain $L$ and at least $`m-e+1`$ occupied groups. An $A$ drop requires a high subset of $Y$ containing $L$, hence fixes at least $`m-e`$ of the remaining choices. The query at $X$ for a fixed seed and site is independent of $Y$. Averaging (13) over $Y$ gives

```math
Q\ge \alpha 2^{m-e}. \qquad (14)
```

This includes the [singleton deletions and arbitrary extensive maps](https://github.com/amcnamara/research-complexity/blob/58cd61a82e92c7b8fd6cdb6340984c971c6802fe/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-guard/core.md#an-exact-criterion-on-the-full-cube). The pivot set of every such $Y$ is just $`\{L\}`$. The radius $e$ for deletions in (12) is sufficient even with only pair insertions.

### Limited insertions

The dual of that earlier pivot test allows singleton insertions and arbitrary positive contractive maps of the original input. In fact **any fixed positive query maps** with at most one insertion each, even with simultaneous arbitrary deletions, require exponentially many sites. This particular conclusion uses nonadaptive site inputs.

Let $X$ range over all partial orientations with at most $`m-e-1`$ occupied groups. Take $`Y_X`$ to contain $X$ and both ports in every empty group. Then $X$ is low and $`Y_X`$ high. No one insertion from $X$ within this interval reaches high. For a fixed map $w$ the only possible drop, of $B$, requires

```math
X\subseteq w(X)\subseteq w(Y_X)\subseteq Y_X,\qquad G(w(Y_X))=0. \qquad (15)
```

Say partial orientations are compatible when they make no opposite choices. For words satisfying (15), all those compatible with $X$ are mutually compatible. Indeed any such $Z$ lies inside $`Y_X`$ and satisfies $`Z\subseteq w(Z)\subseteq w(Y_X)`$. The last word is collision-free. Thus compatibility is an equivalence relation on the successful words for this map.

In each class fix a complete orientation extending all its words. Send each member to the complete orientation obtained by reversing exactly the choices unspecified by that member. Within the class one can recover the member by comparison with the fixed orientation. Across classes the images are distinct because each image extends its member and incompatible words have no common extension. Consequently a map can serve at most $`2^m`$ words. Averaging over the inputs and seed gives

```math
Q\ge \alpha\,2^{-m}\sum_{i=0}^{m-e-1}\binom mi2^i
=\alpha\big((3/2)^m-O_e(m^e)\big). \qquad (16)
```

For adaptive deletion-only sites a simpler experiment suffices. Take $Y$ to have both ports in every group and $X$ a partial orientation on the first $`m-e`$ groups with $L$ present. Now $A$ cannot drop. A $B$ drop requires a fixed low upper query containing $X$, which determines every choice on those groups. Hence $`Q\ge\alpha 2^{m-e-1}`$. We make no extrapolation of (16) to adaptive sites allowed to insert one position.

## The repeated-label row construction

[SIGN's mixed circuit](https://github.com/amcnamara/research-complexity/blob/72dbeff567e57ba43efa514aa87ff751c368de2d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-tribes/mixed.md#the-mixed-circuit) for an OR of rows, each an AND of two-port ORs, permits repeated labels in [the cover lemma](https://github.com/amcnamara/research-complexity/blob/72dbeff567e57ba43efa514aa87ff751c368de2d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-tribes/Mixed.lean). This is why the original test without parity needs a control.

**Control.** Take $`G_0=C\lor[w\ge m-e+1]`$. Both boundaries are exponential for fixed $e$, and (14) still applies. But use one row per collision, with two singleton clauses by duplicating labels, and a row of occupancies for every set of $`m-e+1`$ groups. Skip the collision rows, supplying their pair forces. For each $e$-set of groups erase one of its columns in every long row. Every long row has such a column and every group in the set must be used since some row meets the set just there. Thus one erasure mask clears exactly those $e$ groups. Any low word has $e$ holes, so these masks cover. In total the combined test is

```math
A(x)\lor\left(
 \bigwedge_i A(x\cup\mathrm{pair}_i)
 \ \land\space
 \bigvee_{|J|=e} B(x\setminus\mathrm{ports}(J))
\right).
```

It uses $`1+m+\binom m e`$ branch copies and at most that many combining gates. Thus the distance test on $`G_0`$ alone would reproduce prior coverage.

**With parity.** On full orientations with $R$ the guard (9) is even parity on $`m-1`$ independent choices. Any literal row as above restricts to a 2-CNF on these choices, possibly using both signs. Since the rows are disjoined, each must imply that parity. Such a row accepts at most $`2^{(m-1)/2}`$ words, the width-two case of [Paturi, Pudlák and Zane, Lemma 4](https://cseweb.ucsd.edu/~paturi/myPapers/pubs/PaturiPudlakZane_1999_cjtcs.pdf#page=9). Consequently at least $`2^{(m-1)/2-1}`$ rows are needed. Complementing all inputs exchanges the two choices in each group. Restricting the dual guard to the exchanged orientations gives a parity class as well. The same bound holds in the other direction.

Here is a direct proof of the row count. A clause of width at most two is closed under coordinatewise majority of three satisfying assignments, since falsification would require two majorities with nonempty intersection. Intersections preserve this closure. Translate the row's satisfying set by one solution, flipping some variables, and obtain a family of even sets containing the empty set. Majority with the empty set gives the intersection of any two members. Thus their binary incidence vectors are pairwise orthogonal over the two-element field, including to themselves. Their span lies inside its orthogonal complement and has dimension at most half the ambient dimension. An empty row of solutions contributes nothing. This also explains the loss directly.

The representation argument rules out a polynomial explicit row list for the literal test in either orientation. It leaves open ways of sharing or replacing the rows. The [interval criterion](https://github.com/amcnamara/research-complexity/blob/58cd61a82e92c7b8fd6cdb6340984c971c6802fe/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-guard/interval.md) for **arbitrary** fixed maps is consistent with our polynomial lists. That criterion permits unrestricted postprocessing and by itself gives no polynomial gate bound. Here the charged implementation is the substantive part of the comparison.
