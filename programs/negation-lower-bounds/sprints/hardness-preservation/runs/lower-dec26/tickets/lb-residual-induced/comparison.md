# One pair for all increasing answers

Take the [fixed K3 seed](https://github.com/amcnamara/research-complexity/blob/82255e09f501b98cb4c4dfdb3afc3d96d7fcb624/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-weighted/result.md#model) $h$ at ambient length $n$. Fix $`t\ge1`$ and $`\sigma,A\gt0`$. For each $`j\in[t]`$ let $`F_j`$ be an arbitrary increasing Boolean function of at most $`m-\sigma k`$ slots, each a constant or

```math
[e_G(x)\ge b]. \qquad (18)
```

The graph at each slot may be any simple graph on the raw positions. All choices may vary with length. Let $`g\le h`$ on the full cube, computed by a positive binary circuit of size at most $`n^A`$. There is no size charge on the slots or readouts in this comparison.

**Claim.** At every sufficiently large length there is a common pair $`P,N`$ with

```math
h(P)=1,\qquad h(N)=g(P)=g(N)=0,\qquad
F_j(P)\le F_j(N)\quad(1\le j\le t). \qquad (19)
```

We use the [private row experiment](https://github.com/amcnamara/research-complexity/blob/66e5a839b37631e1df797e034d21fffae1f71cb0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-thresholds/colors.md#the-form-used-for-the-seed) and one independent affine map, with different roles for high-degree vertices and terminal edges. The first are handled by [the local tests](peeling.md) and [the protection estimate (7)](density.md#protecting-a-vertex-when-it-is-nearly-necessary). Small terminal graphs use an independent draw of the lists of possible deletions.

## Separating the two uses of the cutoff

Fix product density $u$ small enough for the [private sets over a background](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/controls.md#preserving-long-private-sets-over-a-background) and [the positive transfer application (13)](https://github.com/amcnamara/research-complexity/blob/66e5a839b37631e1df797e034d21fffae1f71cb0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-thresholds/thresholds.md#one-outcome-with-all-the-comparisons). Take the constants [in (1)](density.md). Delete constant slots and use integer thresholds in the nonconstant range. Let $`q_j(T)`$ count positions other than the protected first vertices at cutoff $T$ under (5) for observer $j$. Because a slot can protect just one position,

```math
q_j(T)\ge \sigma k,\qquad
\#\{\text{unprotected slots in observer } j\}\le q_j(T)-\sigma k .
\qquad (20)
```

Suppose (19) fails on an infinite sequence. Fix a sufficiently large constant $`T_0`$ for (7). Pass to subsequences successively for the fixed number of observers, as in [the two cutoffs for weights](https://github.com/amcnamara/research-complexity/blob/82255e09f501b98cb4c4dfdb3afc3d96d7fcb624/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-weighted/comparison.md#which-positions-can-be-deleted).

* If $`q_j(T)/m`$ has positive limsup at some fixed $`T\ge T_0`$, set $`T_j=T`$, keep a subsequence with $`q_j(T_j)\ge\delta_j m`$ for some $`\delta_j\gt0`$, and treat **all** slots of that observer by the local tests.
* Otherwise $`q_j(T)=o(m)`$ for every fixed $`T\ge T_0`$. Set $`T_j=T_0`$ and treat just the unprotected slots at this cutoff by local tests. Reserve the others for (7).

These alternatives persist on further subsequences. In either case put $`q_j=q_j(T_j)`$ and take the $`q_j`$ positions as candidates for deletion. No candidate is the first vertex of a protected slot at $`T_j`$. Some constant $`C_j\ge1`$ bounds the number of locally treated slots by $`C_j q_j`$.

## Finding eligible positions

Use the vertex list [in (10)](peeling.md#the-list-of-vertices) for each locally treated slot. Charge each candidate position $x$ the sum of $`1/r^2`$ over appearances at rank $r$ in these lists for observer $j$. Each list costs at most two in total, so at least $`q_j/2`$ candidates have charge at most $`4C_j`$. Call these eligible.

On an eligible $x$ require the conjunction $`J_x`$ of the local tests of this observer. An occurrence at rank one is unprotected, so the first test applies. By (13)–(15) and the later-position test all events are increasing, exclude $x$ and have negative log probability at most $`B_j/r^2`$ for a fixed $`B_j`$. Indeed the first test has probability at least $`\min(u^{2T_j},u^2/2,u/2)`$, and $`-r^2\ln(1-(1-u)^{r-1})`$ is bounded on the integers $`r\ge2`$. The number of occurrences is $`O_j(D^4)`$ since every list has length $`O(D^2)`$. Each occurrence reads at most $`O_{j,u}(D^{24})`$ background bits. Thus the whole test has polylogarithmic support excluding its own point.

Increasing events of a product background have intersection probability at least the product of their probabilities. For two events this follows by conditioning on the last bit and induction, since both conditional probabilities increase with that bit. Iterate for finitely many events. Consequently each eligible test passes with probability at least $`v=\min_j\exp(-4C_j B_j)\gt0`$ despite arbitrary overlaps.

Draw disjoint lists $`H_j`$ of eligible positions of size $`h_0=\lfloor\sigma k/(4t)\rfloor`$, independently of the background, images, witness choices and affine map. Draw uniformly among remaining eligible positions in observer order. Each draw has at least $`q_j/4`$ choices for its observer, so

```math
\Pr[x\in H_j]\le 4h_0/q_j . \qquad (21)
```

For **any fixed lists** the passing fraction in each has expectation at least $v$, hence reaches at least $`v/2`$ with probability at least $`v/2`$. These events too are increasing. All lists meet that fraction with probability at least $`(v/2)^t`$.

## Embedding and the control

Take $`a=(t-1)2^t+1`$. For a sufficiently large fixed $L$, sample $L$ images $`Y_i`$ of independent uniform polynomials of degree below $c$ and a separate product background $R$. Write $`U=\bigcup_iY_i`$. Apply the [overlap bound](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/overlap.md), [joint minimization](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/rows.md#one-common-minimization) and [background construction](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/controls.md#preserving-long-private-sets-over-a-background). With probability $`1-o(1)`$ this gives $`R\subseteq X\subseteq R\cup U`$, winning witnesses $`W_i\subseteq X`$ of size at most $k$ and private sets $`K_i\subseteq(Y_i\cap W_i)\setminus R`$ of size at least $`k/3`$ disjoint from all the other witnesses. With only the private sets variable in $X$, the target accepts exactly when at least one is full. Make these choices using only $R$ and the original images. Use empty sets on failure for the probability bounds.

Apply one fresh uniform invertible affine map to all these objects, preserving $h$ by postcomposition, and use primes for the images. The [embedding theorem (5)–(7)](https://github.com/amcnamara/research-complexity/blob/bd5d61b1c8e2339ef3d33c1a06221582cefdad72/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-full/embedding.md) applies by the passing fractions, sizes $`h_0=\Theta(k)`$ and polylogarithmic test supports. It works for every sufficiently large subset of a successful image. With probability at least a constant $`\kappa\gt0`$ there are $a$ retained rows with

```math
x_{ij}\in K'_i\cap H_j,\qquad J_{x_{ij}}(R')=1 \quad(j\in[t]). \qquad (22)
```

This probability is uniform over fixed lists, hence holds also in the product experiment. By the [fixed union transfer](https://github.com/amcnamara/research-complexity/blob/bd5d61b1c8e2339ef3d33c1a06221582cefdad72/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-full/transfer.md) conditional on $`R'`$, as in the [control estimate](https://github.com/amcnamara/research-complexity/blob/66e5a839b37631e1df797e034d21fffae1f71cb0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-thresholds/thresholds.md#one-outcome-with-all-the-comparisons), we have

```math
\Pr[g(R'\cup U')=1]\le m^c(2u)^{\lceil k/2\rceil}+O(m^{-2})=o(1).
\qquad (23)
```

Indeed the images and background have their original independent joint law after relabelling. The transfer applies to $`z\mapsto g(R'\cup z)`$ at fixed $`u,L`$ since $`\log n=o(c)`$. With a second independent product mask, use $`g\le h`$ and the union bound over the polynomials. The choice of $u$ is possible since $`c\log m=O(k)`$.

## Small terminal graphs

We bound all exceptions **without conditioning on (22)**. The graph and neighbor estimates (4), (11), (12) hold simultaneously except with probability $`o(1)`$ since there are $`O(mD^2)`$ graphs and a fixed number of rows. For a small terminal graph and a fixed row, the probability that it contains an edge of $`W'_i`$ is at most

```math
L_0\frac{k(k-1)}{m(m-1)}=O(L_0/m) .
```

This uses uniform distinct preimages of a fixed pair given all original sets. Independently the probability that $`H_j`$ meets its active vertices is at most $`8L_0 h_0/q_j`$ by (21). Thus the chance of **both** events anywhere is at most

```math
\sum_j L C_j q_j\cdot O(L_0/m)\cdot 8L_0 h_0/q_j
=O(D^{48}/k)=o(1). \qquad (24)
```

This supplies (16) simultaneously for every allowed hole in the lists. The earlier exposure of the lists in (22) and their independent use in (24) concern the same probability space.

## Reserved slots

For any fixed $`T\ge T_0`$, the reserved slots losing protection at $T$ number at most $`q_j(T)=o(m)`$ per reserving observer. Apply (7) with cutoff $`T_0`$ to these. The cost is $`o(1)`$. For those still protected, apply (7) with cutoff $T$ and at most $m$ slots per observer. The limsup probability of a reserved fall on any original row and nonfirst deletion from its original image and witness is bounded by

```math
O_{u,L,t}\left(T^{-1/2}+\sum_{d\ge\lfloor T/2\rfloor}d e^{-ud/32}\right).
\qquad (25)
```

The reserved slots were fixed at $`T_0`$. All list parameters, $L$ and $`\kappa`$ are independent of this new $T$. Sending it to infinity proves that the event has probability $`o(1)`$. This step avoids comparing a small error bound with an embedding probability that depends on the same cutoff.

## From different deletions to one loser

Fix an outcome in (22) outside all exceptions. Disable the unretained rows by deleting their private sets from $`X'`$. For any assignment $`f:[a]\to[t]`$ delete $`x_{i,f(i)}`$ on each retained row as well. The resulting word $`N_f`$ loses, contains $`R'`$ and retains $`W'_i\setminus\{x_{i,f(i)}\}`$ for every retained $i$. All these words and witnesses have $`g=0`$ by (23). For $`j=f(i)`$, (17) compares every locally treated slot of observer $j$ on $`W'_i`$ and $`N_f`$. For the reserved slots the point belongs to $`Y'_i\cap W'_i`$ and avoids the protected first vertex, so (25) and monotonicity give the same comparison. Therefore

```math
F_{f(i)}(W'_i)\le F_{f(i)}(N_f) . \qquad (26)
```

Color each witness by the entire $t$-bit answer vector. By the choice of $a$, some color occurs at least $t$ times. Assign a different witness of this color to each observer and complete $f$ arbitrarily. Any one of those witnesses and this single $`N_f`$ give (19) by (26), contradicting failure on the chosen subsequence. This is the [witness coloring argument](https://github.com/amcnamara/research-complexity/blob/66e5a839b37631e1df797e034d21fffae1f71cb0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-thresholds/colors.md). The final common comparison concerns the answers. It does not require simultaneous order of all raw slot vectors on that pair.
