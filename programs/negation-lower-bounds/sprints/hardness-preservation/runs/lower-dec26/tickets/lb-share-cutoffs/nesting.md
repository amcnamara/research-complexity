# A nested cutoff must jump on linearly many tree coordinates

Let $`\tau(X)\in\{0,\ldots,Q+1\}`$ be the least accepted edge count when the tree ones are $X$. The control accepts exactly when $`|Z|\ge\tau(X)`$. The two endpoint cutoffs are allowed. The nested sets $`\{X:\tau(X)\le s\}`$ must all be up-sets, equivalently $`\tau`$ is nonincreasing under inclusion. Require the full [pin equations (2)](integers.md#the-exact-equations) with the K3 right sides at every weight. No factorization or bound on the number of cutoffs is used.

**Candidate necessary conditions at every sufficiently large length.** Put $`k=\lceil w/2\rceil`$, $`e=\binom k2`$ and $`d=\lceil 10w/\ln w\rceil`$.

1. There is a tree set $X$ of size $`e+o(w)`$ with $`1\le\tau(X)=o(w)`$. For **every** $`R\subseteq X`$ of size $d$ we have $`\tau(X\setminus R)\gt w`$. In particular, for all but fewer than $d$ positions $`i\in X`$, some $`Y\subseteq X`$ containing $i$ has
```math
\tau(Y\setminus\{i\})-\tau(Y)\gt\lfloor(\ln w)/20\rfloor . \qquad (5)
```
The word $Y$ witnessing the jump may depend on $i$.
2. Even a selector that can jump arbitrarily must change the tree-only endpoint counts. On the empty graph it agrees with the AND of the two branch votes in tree counts and all tree incidences up to a specified weight. At the very next weight it must **lose** many words in total and in the separate counts of a linear number of tree coordinates. A dual loss of rejections occurs on the full graph.

In particular a common bound $`o(\log w)`$ on individual cutoff changes fails even if an arbitrary exceptional set of $`o(Q)`$ tree coordinates may make unlimited changes. If the table of threshold tests is provided by monotone tree predicates $`H_s(X)=[\tau(X)\le s]`$, at least $`\Omega(Q\log w)`$ distinct pairs of a tree coordinate and a predicate have an essential dependence. A whole shared circuit may supply many of these dependencies simultaneously.

## A range of forbidden thresholds

Let $`N=\binom wk`$. Write $t$ for the minimum number of tree ones producing disagreement between the target branches, and $B$ for the number of such words at that weight. We have $`t\le jm`$ and $`\ln B=o(w)`$. The first total weight of a **winning** graph crossing is $`L=e+t`$. At this weight there are $`eNB`$ graph crossing incidences by [the extremal count (6)](https://github.com/amcnamara/research-complexity/blob/1ecfc70aa47636039f0c2403cbb6a1db28584135/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-symmetry/ends.md#two-counts-forced-by-the-global-pins). Thus at least one $X$ selected in claim 1 exists. Indeed a cutoff $s$ at a first crossing contributes $`s\binom Qs`$ incidences at that word, giving $`s\le(\ln 2+o(1))w/\ln w`$ by [the binomial bound (7)](https://github.com/amcnamara/research-complexity/blob/1ecfc70aa47636039f0c2403cbb6a1db28584135/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-symmetry/ends.md#a-test-of-arbitrary-mixtures-of-edge-count-thresholds). Then $`|X|=L-s`$.

For an **arbitrary** tree word of weight $h$ with nonconstant cutoff $a$, put $`b=h+a-e`$. At total weight $`h+a`$ each K3 crossing winner must contain some clique edge set. Choose it and all other one positions and then mark a graph edge. Hence
```math
\binom Qa\le a\binom Qa\le QN\binom{r+Q-e}{b}. \qquad (6)
```
If $`h\le e-D`$ for a positive integer $D$, then $`0\le b\le a-D`$. Bounding the two binomials by products, for $`a\le Q/2`$ one obtains
```math
QN\ge\frac{\binom Qa}{\binom{r+Q-e}{b}}
\ge\frac{(Q/2)^a b!}{a!(3Q)^b}
\ge 6^{-a}(3Q/a)^D. \qquad (7)
```
Here $`r\le2Q`$ and $`a!/b!\le a^{a-b}`$. Take $`D=d-t`$. For $`a\le w`$ the log of the last term is at least $`(10-\ln 6-o(1))w`$, exceeding $`\ln(QN)\le(\ln 2+o(1))w`$. Such a cutoff is impossible at **any** $`h\le L-d`$.

Every tree subset of $X$ has positive cutoff by nesting. Every $d$-deletion lies in the forbidden range, proving the jump to more than $w$. If $d$ of the positions failed (5), delete them one at a time. The cutoff could rise by at most $`d\lfloor(\ln w)/20\rfloor\le(1/2+o(1))w`$ from $`o(w)`$. This proves (5).

There is also a constant-fraction version. Fix sufficiently small $`\delta\gt0`$, put $`D=\lceil\delta Q\rceil`$, and let $`a\le D\ln(1/\delta)/4`$. For small enough $`\delta`$, the log of the last term in (7) is at least $`D\ln(1/\delta)/4`$, again impossible. Thus deleting $`D+t`$ elements from $X$ costs at least $`D\ln(1/\delta)/4-o(w)`$ additional graph edges or leaves a constant rejection. The estimate concerns all subsets of that size, independently of what happens on the remainder of the tree cube.

## What the tree pins force at the endpoint

The following argument only requires monotonicity on graph inputs. Set $`U(X)`$ equal to the AND of the target branches, $`V(X)=[\tau(X)=0]`$ for the control, and $`A_j(H)`$ equal to the number of positive tree words of weight $j$ in $H$. Use a subscript $`j,i`$ to impose that coordinate $i$ is one.

For every total weight below $L$, neither function can vary on the way from the empty graph to the given graph. Any change would give an earlier crossing. Thus the full counts there are the convolution of the tree-only counts with the binomial row on $Q$ edges. The same holds for each tree incidence. The constant coefficient of this row is one. Successive subtraction gives
```math
A_j(V)=A_j(U),\qquad A_{j,i}(V)=A_{j,i}(U)\quad(j\lt L). \qquad (8)
```

At weight $L$, sum over all tree words $X$ having a first crossing, each with $`s_X=\tau(X)`$ and multiplicity $`W_X=\binom Q{s_X}`$. Put $`W=\sum_X W_X`$ and $`M=NB`$. All nonconstant contributions to the difference from the empty-graph answer must be crossings at their first possible weight. Cancelling the earlier tree counts,
```math
\sum_X s_X W_X=eM,\qquad
A_L(U)-A_L(V)=W-M,\qquad
W\ge\Omega(w\ln w)M. \qquad (9)
```
The last inequality uses the upper bound on $`s_X`$ above. For each $i$ the analogous deficit is
```math
A_{L,i}(U)-A_{L,i}(V)=\sum_{X\ni i} W_X-NB_i,
```
where $`B_i`$ counts the minimum disagreement words containing $i$. These deficits average $`L(W-M)/r`$ by counting incidences on the tree layer $L$. Since $`L/r`$ is bounded below and each deficit is at most $W$, at least $`\Omega(r)`$ of them are $`\Omega(W)`$. In particular the necessary deformation cannot be confined to a few named positions.

For the dual, count tree zeros and missing edges and interchange the colors. Use $`t_-,B_-,u,R`$ as in [the extremal count](https://github.com/amcnamara/research-complexity/blob/1ecfc70aa47636039f0c2403cbb6a1db28584135/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-symmetry/ends.md#two-counts-forced-by-the-global-pins). At tree zero count $`t_-+u`$ the first dual crossings each use at most $`u-(1-o(1))w/\ln w`$ missing edges by the bound following (7) there. Apply (9) with $e$ replaced by $u$ and $M$ by $`RB_-`$. The control has at least $`\Omega(RB_-/\ln w)`$ **fewer rejections** on the full graph at this tree layer, after exact count agreement at smaller numbers of zeros.

These identities exclude preserving either tree endpoint profile even if the cutoff is an arbitrary nested function of all tree bits. They also exclude keeping all original minimal tree winners of $U$ as winners on the empty graph, since this would give pointwise domination. The dual gives the corresponding restriction on full-graph rejections.

[Jumps.lean](Jumps.lean) proves the telescoping implication, the bound on the number of coordinates without a large jump, and the finite weighted deficit inequality used in (9). The binomial estimates, pin-to-count identities and asymptotics are hand deductions. An unrestricted positive circuit can implement a jump of any size by changing a single tree predicate, so (5) alone gives no superpolynomial size bound.
