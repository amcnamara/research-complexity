# Two changes of sharing that work for arbitrary group size

**Candidate reduction.** In the [three-type experiment](moment.md) designate one nonempty group of receivers $P_1,\ldots,P_r$, called the selected receivers. Allow their masks to have arbitrary independent laws. The other receivers have independent masks of at most two laws, each law common within its group. Everything is independent of the transmitted values. Neither exchangeability of positions nor a restriction on $r$ is required in this note.

For a set of positions $J$ determined by the masks let $S_J$ be the experiment sharing every received occurrence at positions in $J$, giving independent uniform values to every other received occurrence. We also use $S_J$ for its joint success probability. Write $U$ and $I$ for the union and intersection of the masks of the selected receivers. The actual probability $T$ uses all positions, and $R$ uses just the positions received by **everyone**, a subset of $I$. Then

```math
T\ge S_U,\qquad S_I\ge R . \qquad (1)
```

The remaining comparison $S_U\ge S_I$ concerns just the positions heard by **some but not all** of the selected receivers. In particular (1) already proves the assigned inequality when any one of the three reception probabilities occurs only once. The [two-receiver argument](double.md) settles the middle comparison for $r=2$.

## Basic two-group comparison

With some shared rows already fixed and independent private occurrences allowed, let $H(Y)$ and $J(Y)$ be the probabilities that a member of each remaining group spans. Here $Y$ is a block of independent uniform rows, and probabilities average the member's own mask and private values. All the scores use the same $Y$. Then for nonnegative integer multiplicities $s,t$,

```math
\mathbb E[H^sJ^t]\ge(\mathbb E H)^s(\mathbb E J)^t .
```

Indeed the covariance is nonnegative. Expose the rows in turn and consider the conditional expected scores as functions of the current row. Each is a mixture of constants and indicators of avoiding a hyperplane, by fixing all other rows and a mask. Two such indicators have nonnegative covariance, since distinct nonzero binary normals are independent on a uniform row. Thus the expected product of the conditional means is nondecreasing. For $s\ge t\ge1$ and scores normalized to mean one, apply $sxy\le x^s y^t+(s-t)y+t-1$. One group uses Jensen and zero means are trivial. This is the [parent's two-group argument](../sb-erasure-mean/channels.md#joint-success-versus-the-center-experiment) at `baedee31fb2cdcf83f2ee19cdc805eea8895dece`. Independent private completions simply enlarge the mixture.

For $T\ge S_U$ condition on the selected masks and all values in $U$. The selected tests are settled. On success the remaining receivers still have two independent mask laws. Apply the basic comparison with $Y$ the rows outside $U$. Replacing them by independent occurrences gives exactly $S_U$.

## From the intersection to a minimum receiver

Choose the minimum-count receiver by independent uniform tie marks as in [the moment reduction](moment.md#conditional-laws). Denote its mask by $A$. The first step is

```math
S_I\ge S_{I\cap A}. \qquad (2)
```

Fix the selected masks. When the minimum belongs to the selected group, $I\subseteq A$ and there is equality in (2) on this choice. Otherwise condition on its identity, mask and tie mark and on the mark constraints for the selected receivers. The other unselected masks are independent with at most two laws, by the common count cutoff and tie weighting. Reveal the values on $I\cap A$. In both experiments the minimum receiver has only private occurrences elsewhere. Its success can be averaged as an independent factor given those values.

Consider the remaining shared block $Y$ on $I\setminus A$. It is heard by every selected receiver. The selected receivers' fixed rows are exactly those on $I\cap A$. Write $D$ for the common kernel of those rows in $V=\mathbb F_2^K$. Regard $Y:V\to W$ as a uniform linear map with one coordinate in $W$ per row of the block. Every selected score is a nonnegative nondecreasing function of $q=\dim Y(D)$, since its remaining independent private rows must fill dimension $\dim D-q$. For a fixed mask of any unselected receiver, its fixed rows have kernel $D'\supseteq D$. Before private completion its deficiency is

```math
\dim D'-\dim P Y(D'),
```

where $P$ is the coordinate projection for the block positions seen by that receiver. This formula includes masks missing the entire block.

Choose a complement $E$ to $D$ in $V$. Since $D\subseteq D'$, one has $D'=D\oplus(D'\cap E)$. Conditional on $q$, the image $Y(D)$ is a uniform $q$-space independent of the map on $E$. Couple all possible $q$ by taking spans of initial segments of a random ordered basis of $W$ and the same map on $E$. This makes $Y(D')$ increase by inclusion for all the masks at once, so every averaged unselected score increases weakly. In particular the conditional mean of their product is nondecreasing in $q$.

It follows that the expectation of the product of all remaining scores is at least the product of the individual selected means times the expected product of the unselected scores. Apply the scalar covariance inequality repeatedly in $q$, since all these factors are nonnegative and nondecreasing there. Finally apply the two-group comparison over the unconditioned $Y$ to the unselected product. The resulting product of separate means is exactly the conditional success after making the block private, proving (2).

## Partial sharing by the minimum

It remains to compare $S_{I\cap A}$ with $R$. This holds at fixed masks. More generally any shared set contained in a minimum mask and containing the true common set suffices.

Condition on the true common values and project by their span to dimension $d$. Remove those positions. The center, the receiver of minimum count, has $a$ remaining rows, each leaf at least $b\ge a$ with $b$ its own count. In the intermediate experiment each leaf shares with the center some subset of its rows, with all other occurrences private. The shares need not include all of that leaf's overlap with the center. Joint success is trivial to compare when $a\lt d$.

For a leaf sharing $t$ rows of rank $j$ put $f(j)=s(a-t,d-j)$ and $g(j)=s(b-t,d-j)$, where $s(n,h)$ denotes full-rank probability for $n$ fresh rows of length $h$. Then $f$ is the conditional center success and $g$ the leaf's conditional success. Both $g$ and $f/g$ are nondecreasing, using zero for $0/0$. This follows from the column product for $s$ and $b\ge a$. On center success the leaf's normalized score $Z=g/\mathbb E g$ is positive and the conditional mean of $1/Z$ is at most one, by the covariance of $g$ and $f/g$. The [parent calculation](../sb-erasure-mean/center.md#the-center-comparison-for-fixed-masks) only needs the actual shared subsets for this argument. The leaves complete independently given the center. Use

```math
\prod_i Z_i-1\ge\sum_i(1-1/Z_i)
```

under the center-success law and average the common values. This gives the product in the quotient, exactly the conditional redraw. Together with (2) it proves the second inequality in (1).
