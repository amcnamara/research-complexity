# Approximating a random walk between input events

The [divider scan](choice.md) rules out replacing a stochastic walk by a bounded list of **all** its possible stopping positions. This note gives a smaller substitute. It preserves expectations for a finite family of continuation values, and it only has to work for a given number of further events from given starting sites. The allowed number of ordinary steps between events is unlimited.

## Statement

Let $I_0$ be a finite interval of integer positions. For every start $x$ and label $q$ from a set of size $W$ let $`\mu_{xq}`$ be a subprobability measure on pairs of a position and an outcome. The outcome set is finite. Write $`\mu_{xq}(I)`$ for its mass at positions in $I$, including all outcomes. Omitted mass contributes zero to all expectations.

Use the following crossing property. For a cut between $b$ and $`b+1`$ and a start $`x\le b`$, there are nonnegative coefficients $`p_j`$ summing to at most one such that

```math
\mu_{xq}\ \ge\ \sum_j p_j\mu_{b+1,j}
\quad\text{as measures, with equality on positions above } b .
\qquad (1)
```

For starts on the right require the reverse version with entry site $b$. This holds for the position just before a first event of a time-homogeneous local random walk. Take the probabilities of first crossing in each arriving label before the event. From there the future uses independent fresh choices. Walks stopping on the near side without crossing may add mass, and walks returning across the cut **after** that first crossing are included in the sum. The domination on the whole line will matter. The property allows killing and nontermination. In particular for $x$ outside an interval $J$, the restriction to $J$ is a submixture of the restrictions of the kernels from the nearer endpoint of $J$.

Fix a nonempty finite family $`\mathcal F`$ of functions from position and outcome to $`[0,1]`$. Choose $`0\lt\eta\lt 1/4`$, a horizon $t$ in events, and a finite seed set $P$ of starting positions. The following is a **common support** for all start labels, tests and subsequent steps. Its size depends on the logarithm of the number of tests.

For an interval $I$, at each cut internal to $I$ count both directions and all labels. Count a label at its entry site $z$ if $`\mu_{zq}(I)\gt\eta`$. Say the cap is $r$ if the count at every such cut is at most $r$. Always $`r=2W`$ suffices. Put

```math
b_0= 2+\lceil 2/\eta^2\rceil,\qquad
m=\left\lceil\frac{\ln(4|\mathcal F|)}{2\eta^2}\right\rceil,\qquad
A=1+(2t+1)b_0\,2Wm .
```

**Claim.** Take $`P\subseteq I`$ and cap $r$. There is $`P\subseteq S\subseteq I`$ with $`|S|\le |P| A^r`$, and each $`x\in S`$ has a rank $`0\le h_x\le t`$, with $`h_x=t`$ on $P$. For each $`h_x\gt 0`$ and each $q$ there is a subprobability $`\nu_{xq}`$ supported on outcomes at positions $`y\in S`$ with $`h_y\ge h_x-1`$ such that

```math
\begin{aligned}
\|\nu_{xq}\| &\le \mu_{xq}(I),\\[0pt]
\left|\int f\,d\nu_{xq}-\int_{I} f\,d\mu_{xq}\right|
&\le (2+5r)\eta \qquad(f\in\mathcal F).
\end{aligned}
\qquad (2)
```

Here the norm denotes total mass. All retained atoms can be chosen in the original support. The estimates use expectations of the specified tests. A total variation approximation by few points is impossible for a diffuse uniform distribution.

## Proof by induction on the count at cuts

The empty seed set needs no sites. If $`t=0`$, keep the seeds at rank zero. At cap zero, keep just the seeds and the mass at the starting position itself for each seed. Each of the two adjacent cuts within $I$ admits at most $`\eta`$ mass beyond it in $I$, by (1) and the cap. This proves the base case.

Let $`r\ge1`$. Mark the following spans contained in $I$.

* Mark $`[x,y]`$, $`x\lt y`$, if some label at $x$ places mass greater than $`2\eta`$ at positions at least $y$ **in** $I$.
* Also mark $`[x,y]`$ for $`x\lt y`$ if some label at $y$ places mass greater than $`2\eta`$ at positions at most $x$ in $I$.

Partition $I$ from left to right. At the first unused position $a$ take the furthest right endpoint of any marked span containing $a$, or $a$ itself if none. Use the block from $a$ to this endpoint and continue. A marked span cannot pass over an intervening whole block into the next block. Otherwise at the start of the intervening block that span would have furnished a further endpoint. Consequently from any position in a block, a kernel loses at most $`4\eta`$ mass in $I$ by omitting all but that block and its two neighbors. This is a bound for each entire tail, independent of the number of omitted blocks.

**Losing a label.** Each nonsingleton block lies in one witnessing span. Fix its source and label, and write $`\mu`$ for their measure. Split the block further, from the left, into maximal consecutive pieces of $`\mu`$-mass at most $`\eta^2`$, using a singleton whenever the first remaining atom alone exceeds the limit. The mass at a position sums over all outcomes. There are at most $`b_0`$ pieces, since any consecutive pair has combined mass greater than $`\eta^2`$. Treat a singleton block as one piece.

Each piece $J$ has cap at most $`r-1`$. This is vacuous for a singleton. At any internal cut of a longer piece the witness crosses in one of the two directions. In (1) for the witness, let $z$ be the entry site. Equality on the far side gives

```math
\sum_j p_j\mu_{zj}(I) \gt 2\eta .
```

The labels counted for $I$ in that direction therefore have combined coefficient greater than $`\eta`$, since the others contribute at most $`\eta`$ and each measure has mass at most one. If all those counted labels were still counted for $J$, domination on the **whole** line would imply $`\mu(J)\gt\eta^2`$. At least one disappears. No new label of either direction is counted on restricting $I$ to $J$. This proves the drop even though the label lost can vary with the cut.

## Approximating arrivals and maintaining the horizon

Keep the blocks within $t$ block steps of a block containing a seed. For such a block $B$ let $`t_B`$ be $t$ minus its distance to the nearest seed block. Keep all its pieces. In each piece $J$ use the following seeds.

1. Keep all original seeds in $J$.
2. For each endpoint and each label, restrict its original measure to $J$. If it has positive mass, normalize it, choose $m$ sample atoms and keep their positions. Choose them to approximate every test expectation of this conditional law within $`\eta`$. Such samples exist by the [finite sampling bound](sites.md#mixing-arbitrary-initial-tapes-including-erroneous-ones) with $`|\mathcal F|`$ tests in place of the input count. Each conditional law can have its own list. No union bound over different endpoints is needed.

The total number of these seeds is at most $`|P|A`$. Recurse in each piece with its new seeds, horizon $`t_B`$ and cap $`r-1`$, keeping the same kernels and tests. In particular the kernels remain those of the original walk, including silent excursions outside the piece. Only the **event destination** is restricted. The recursive supports are disjoint, their sizes sum to at most $`|P|A^r`$, and their ranks serve unchanged. Original seeds have rank $t$.

For any selected source $x$ of positive rank in piece $J$ of block $B$, assemble its measure as follows.

* Within $J$ use the recursive answer.
* For each different piece in the same or an adjacent block, (1) expresses its incoming measure exactly as a submixture from its boundary. Replace each conditional distribution by the chosen empirical distribution **times the original restricted mass**. This preserves the mass and costs at most $`\eta`$ times the mass in that piece per test. The total error of this kind is at most $`\eta`$. Every used sample position is a seed of the destination piece and has rank at least $`t_B-1\ge h_x-1`$. Indeed positive rank implies $`t_B\ge1`$, so every adjacent block that exists was retained.
* Omit the remaining tail mass, at cost at most $`4\eta`$.

This gives (2), including its mass and support requirements. Taking $`I=I_0`$ yields a polynomial bound in $`t,1/\eta,\log(2|\mathcal F|)`$ for fixed label count and a single seed. The rank ensures a recursive simulation may spend one unit per event, even after moving to the edge of a retained neighborhood.
