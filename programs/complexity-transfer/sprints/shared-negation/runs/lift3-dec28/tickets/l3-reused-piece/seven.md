# One strict drop per 63 disabled ports

**PREFIX · circuit · candidate.** On the reviewed seven-rank selector one installed piece on $T$ owners supports $`\Omega(T)`$ consecutive unit drops. Each step removes at least one surviving positive row. All steps use the same circuit, owners, exterior, row law and original negative columns. The residual comparison still needs $`2^{\Omega(T)}`$ monotone gates after the last step. A single fixed pair of opposing label classes can even stay hard below **every** top. It lies below the labels paying for the rapid drops.

Use [the model and law](survival.md) at `76ad33747adeacf1fd7170bf5d693929a1aee94f`, including the three Lift2 premises for the hard starting piece, $`16|U|=\Theta(T)`$, $`a=\lfloor\gamma T/4\rfloor\ge10\ell`$ and $`B=2^{2a}`$. The construction uses the full host closures and permits changing the comparison negative. No independent-copy hypothesis or extra observation is used.

## The physical circuit

Use [WINDOW](../l3-window/proof.md) at `eeb35dde75116c6810c5b5b0054146a5b5e6c319`, [checked](../l3-review-windows/review.md) at `1f42985a23d9f3b842688c7f2759ab1c7040c197`. Use the [64-cycle grouping](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/review.md) on the same ordered host. Each group has at most $`\rho`$ crossing incidences for a fixed integer $`\rho\ge1`$. Their total $J$ satisfies $`J+1\le P/19200`$ eventually, with $`J=\Omega(P)`$ by connectivity and bounded group size. At a word $z$ let $`A_b(z)`$ be the binary affine hull of the list of crossing strings admitting an internal completion through enabled tuples in group $b$. Use empty hull for an empty list, charging zero dimension then. Write

```math
 r(z)=\sum_b\dim A_b(z),\qquad
 \mathcal S(z)=\{w:w|_b\in A_b(z)\text{ for all }b\},
```

with a single bit per crossing edge in $w$. Positives have a point. On a negative, adding the covering equations within a group gives an affine constraint even on its hull. A point common to all groups would cancel the crossing terms against odd total charge. Nonemptiness therefore separates the two closures. For a fixed $w$ its membership test costs $O(P)$ monotone gates, by bounded local enumeration of completions and subsets spanning the prescribed string, then conjunction over groups.

The ordered selector, with unused leaves to the right, has

```math
 p(z)=\lfloor r(z)/7\rfloor,\qquad
 k=\left\lceil\log_2\left\lceil(J+1)/7\right\rceil\right\rceil
 \le\lceil\ell\rceil-17 .
```

One active flag per level selects the midpoint threshold feeding the physical NOT there. Its two signs route the children. These successive inputs are exactly the digits above, including the leading zeros. Use the threshold computation on empty lists too and check nonemptiness separately. The reviewed decision shares the start over its offsets, with surplus parameter six. The total of all physical gates is $`O(P^6)\le P^8`$ eventually, including the producers and selector. Nothing below is wired into the separator.

## Make every changed edge matter to the surviving rows

Start with all local ports enabled. Set the exterior before choosing $R,D$ and the law. Pin between zero and six exterior crossing incidences to zero so $`r(z_0)\bmod7=2`$. Each pin deletes the eight ports with a one on that incidence, so costs exactly one dimension. Take $`c_0`$ small enough that groups touching $U$ account for at most $J/4$ incidences. This leaves more than enough exterior choices. Keep all other exterior ports high. Use the fixed-exterior class argument in [the starting proof](survival.md#fixed-setting). This case requires no small-NOT assumption.

Extend each supported local row by its witnessing internal addresses and zeros elsewhere, and record its crossing assignment. Under $`\mu`$, each assignment has mass at most $`2^{-a}`$. Indeed the membership test above accepts all rows with that assignment, including when installed in the fixed exterior. It rejects all columns and costs less than $B$. The one-sided law applies. Thus at any top of mass at least $`2^{-a/2}`$ there are at least $`2^{a/2}`$ distinct represented assignments. At least $a/2$ crossing edges vary among positive-mass rows there, since $j$ binary coordinates have only $`2^j`$ patterns. Both ends of every varying edge belong to $U$. This argument uses actual coherent rows and a single fixed law.

Use

```math
 m=\left\lfloor a/(112\rho)\right\rfloor.
```

In each round choose seven varying crossing edges one after another. Use different untouched endpoint groups for all these edges, also across rounds. Immediately condition on the retained row choices as described below, before selecting the next edge. Throughout the construction at most $14m$ groups need to be excluded, accounting for at most $`14m\rho\le a/8`$ incidences. There will therefore always be an available varying edge as long as the stated mass bound holds.

## One round at the actual top

Write $z$ for the reached top with $r(z)=7t+2$. On the first chosen edge $uv$ retain a most frequent tuple $q$ at $u$ under the current conditional law. Its edge bit is $b$. At least $1/16$ of the mass remains. Both bit values had positive mass, so some rows are genuinely lost.

1. To form the comparison negative $y$, start from $z$, require $1-b$ at $u$ and $b$ at $v$ on this edge. Keep all other ports as they were. A slope one on this edge alone, with mark at the end requiring one, covers this word after the usual path correction from the fixed charge. It loses two dimensions on fresh groups, giving $p(y)=t$.
2. Add the **one** missing tuple $q$ at $u$. The result contains every row just retained and is positive. The group at $v$ keeps its one pin. At $u$ the crossing strings include the entire half cube with bit $1-b$ and a point with bit $b$. The point extends inside the group because all other vertices there are unrestricted. Its affine hull with the half cube is full, restoring one dimension. The repair alone keeps label $t$.
3. On each of the six further varying edges retain a most frequent bit under the updated conditional law by pinning **one end only**. This loses one dimension on a fresh group and keeps at least half the remaining mass each time. The result $z'$ is a subset of the repaired word and of $z$. It contains all surviving rows. No physical port outside $U$ changes.

The final cost of the round is exactly

```math
 |z\setminus z'|=7+8+6\cdot8=63,\qquad
 r(z')=7(t-1)+2,\qquad M(z')\ge 2^{-10} M(z). \qquad (3)
```

We use the negative and its repair as comparison inputs. The descending trajectory moves directly from $z$ to $z'$. Every selected positive is promised and has $p(z')=t-1$. In the whole cone below $z$ the maximum negative word equals $t$, since $y$ attains it and $p$ is monotone. Thus $z'$ realizes the largest positive strictly below this maximum even allowing **all** promised inputs there. This is the whole-cone convention of (1). The comparison negative can be outside the clipped original class.

After $i$ rounds, $`M(z_i)\ge2^{-10i}\ge2^{-a/2}`$. The same lower bound holds at every intermediate conditioning. This proves inductively that the varying-edge count always applies and that the residual monotone cost still exceeds $B$. There is no averaging across incompatible exteriors.

## The same comparison after further restrictions

For any past round with negative $y$ and repair $q$, at **every** later top $`\widehat z`$ one has $`y\cap\widehat z=\widehat z\setminus\{q\}`$. No later step touches those groups. The intersection is a promised negative and loses exactly one dimension, the previously restored one. Its label is therefore still $`p(\widehat z)`$, above the next saved positive whenever another round remains. In particular a single old conflict, clipped at each step, suffices after its first use. It can be separated from the surviving rows by checking $q$. This explicitly exhibits the difference between an ordering witness and a hard label pair.

In parallel $`R(z_i),D(z_i)`$ remain hard, with surviving row label $g$. At the end choose the hard inverted pair of cost greater than $`2^a`$ guaranteed in [the law proof](survival.md#one-law-for-every-future-top). The physical inputs of this pair are already below every earlier top. Hence the **same** hard pair with the same two labels is available inside all those cones, without any need to splice different trajectories. These negatives can be freshly clipped original columns. They need not witness the maximum negative label.

There are $m+1$ consecutive positive words, $63m$ distinct disabled local ports, and eight distinct edited vertices per round. Even counting all local ports made available, the price is $`\Theta(T)`$ ports on $T$ original owners. The constant number of preliminary exterior pins adds at most 48 deletions. With $`T=\Theta(P)`$ the empty-prefix test gives $`\alpha=W=1`$ and $`K\ge m+1=\Omega(P)`$ on this implementation. With $`T=\Theta(\ell)`$ it gives $`\Omega(\ell)`$ drops on one logarithmic piece. These are tests of reuse on a specific correct circuit. They do not force the same trajectory for arbitrary shared producers.
