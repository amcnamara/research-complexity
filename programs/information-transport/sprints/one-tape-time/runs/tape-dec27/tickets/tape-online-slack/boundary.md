# How much can a larger accepting set hide at one cut?

ONLINE · [Proof obligation](../../../../../../OBLIGATIONS.md) · Candidate bounds

For each length $n$, let $`H=\{W(x):x\in\mathbb F_2^n\}`$, where $`W(x)`$ interleaves each data bit with its claim $`(Ax)_i=\bigoplus_{j\ge0:\,2^j\le i}x_{i-2^j}`$. Fix **one** accepting set $`H\subseteq E`$ of size at most $`2^{n+\Delta}`$. Put $`B=|E\setminus H|\le 2^n(2^\Delta-1)`$. The law is uniform on the honest words $H$. Soundness requires all pasted accepting computations to end on words of $E$. They may have wrong labels.

We use the [pair model and visit records](../tape-online-claims/movement.md) and [cross ranks](../tape-online-claims/cuts.md) at [the assigned revision](https://github.com/amcnamara/research-complexity/tree/68205afc64fa6a75b56c0a4ce0c1a516bd089234/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-online-claims). The number of states after draining any early verdict is $q$. Each input symbol is a pair. The input can pause. One initially blank two-way work tape has a fixed alphabet. Count unit head moves through the single verdict, including preparation and work after the end marker. There is no clock, reset, advance length field or absolute coordinate test. A serial binary encoding uses the convention of the parent. Only well-formed inputs of the indicated length are counted.

## One fixed partition

Let $D$ select the indices in $S$ by a diagonal mask, and put

```math
B_S=DA+AD,\qquad
b(S)=\mathrm{rank}\,A[S,\bar S],\qquad
r(S)=\mathrm{rank}\,B_S=b(S)+b(\bar S).
```

Write $`P_S`$ for projection onto **both bits** at indices in $S$. Its restriction to honest words has rank $`|S|+b(S)`$, by keeping the data in $S$ first. Mix the pairs on $S$ from $`W(x)`$ and the rest from $`W(y)`$. If the mixed data and claims are $`u,v`$, respectively, then

```math
u=y+D(x+y),\qquad v+Au=B_S(x+y).
\qquad (1)
```

The map from $`(x,y)`$ to $`(u,x+y)`$ is invertible. Every attainable mixed word has **exactly** $`f_S=2^{n-r(S)}`$ ordered preimages. In particular the full product $`P_S H\times P_{\bar S}H`$ contains $H$ and has size $`2^{n+r(S)}`$. This uses the same dimension difference as the connectivity function for linear codes in [Kashyap, §II](https://arxiv.org/pdf/0705.1384#page=4), here with columns grouped in pairs.

Suppose a class of $s$ honest words permits every ordered mixture on this cut. Of the $`s^2`$ donor pairs at most $`f_S s`$ give honest words, since for fixed $x$ this requires $`B_Sy=B_Sx`$. The remaining pairs have at most $B$ images with multiplicity at most $`f_S`$. Thus

```math
s^2\le f_S(s+B),\qquad
s\le \min\!\left(2^n,\frac{f_S+\sqrt{f_S^2+4f_SB}}{2}\right).
\qquad (2)
```

This retains the exact no-slack bound. For sharp examples choose $t$ of the $`2^{r(S)}`$ signatures $`B_Sx`$ and use every word of these signatures as the class. Each side's projection determines the signature of its donor since equality on that side implies an honest mixture. Thus every ordered pair of signatures uses a disjoint set of mixed words, of size $`f_S`$ by (1). Taking $H$ and just the required mixtures gives $`s=tf_S`$ and $`B=t(t-1)f_S`$, equality in (2). In particular $`\Delta=r(S)`$ pays for unrestricted mixing.

## Many records, possibly different partitions

Choose one witness per honest word in the event of interest. Group them into $U$ nonempty disjoint classes of sizes $`s_a`$. Each class allows all its own mixtures on its recorded cut $`S_a`$. Suppose $`r(S_a)\ge r`$ and put $`f=2^{n-r}`$. For a nonhonest accepted word $z$, count the **different cuts** that actually produce $z$ in these within-class mixtures. Let $`\beta`$ bound this number. We can always use $`\beta=U`$, or one for a common cut.

For each fixed cut the counted ordered donor pairs from different classes are disjoint, so (1) still caps their combined multiplicity at $f$. Cauchy–Schwarz now gives, for $`s=\sum_a s_a`$ and $`\theta=s/2^n`$,

```math
s^2\le U\sum_a s_a^2\le Uf(s+\beta B),\qquad
\theta\le U2^{-r}+\sqrt{U\beta(2^\Delta-1)2^{-r}} .
\qquad (3)
```

For a common cut, split all signatures into groups of the same size $`t\mid 2^r`$ at rank $r$. Use the union of their within-group products. Then $`U=2^r/t`$ and $`|E|=t2^n`$. The first two inequalities in (3) are equalities. This is a sharp counting example. No realization of those groups by fast tape paths is assumed.

**Deterministic refinement.** For the full-boundary records below, if all donors use at most $M$ moves, a mixed execution uses at most $`2M`$ because it uses disjoint subsets of steps from two donors. On a deterministic machine it is the only run on that word. Every producing cut is the partition of advances at a boundary on that same run. Even including unvisited boundaries there are at most $`2M+2`$ such partitions. Thus $`\beta\le\min(U,2M+2)`$. A different accepting guess on the same mixed input need not keep this bound. Record selection after seeing the run does not itself make the mixture sets disjoint.

## Price the two cases separately

Let $`p=\lfloor\log_2 n\rfloor`$, $`m=2^p`$ and $`k=m/2`$ for $`n\ge2`$. At a crossing save the oriented edge, post-step state, number of pairs consumed and **new held symbol**, including the end marker. Assign an advance to the old work cell. Entries with equal input counts cover visits during a stall. In the [parent's splicing rule](../tape-online-claims/movement.md#what-a-crossing-record-preserves) the tape is translated to align the boundary or strip before pasting, then translated back to the actual starting head. Only blank initial contents are used. The count for at most $c$ crossings is bounded by

```math
L(c)=3(c+1)(20q)^c\binom{n+c}{c}.
```

For each $`U,r,\beta`$ write $`F(U,r,\beta)`$ for the last upper bound in (3).

* **Balanced boundary through halt.** A boundary with at least $`n/64`$ of the first $k$ advances on each side has $`r(S)\ge r_*:=n/(256\sqrt p)`$ by [the dyadic rank bound](../tape-online-claims/cuts.md#rank-at-every-dyadic-scale) on the first $m$ positions. The probability of an accepting path with such a boundary crossed at most $c$ times is at most $`F(L(c),r_*,L(c))`$.
* **Concentrated strip at the prefix stop.** Write $`g=\max(1,\lceil\log_2|\Gamma|\rceil)`$ for the work-cell cost and $`w=\lfloor n/(256g)\rfloor`$. Take a strip of at most $`2w`$ cells with fewer than $`n/32`$ exterior advances among the first $k$ and at most $`2c`$ boundary crossings up to the advance past pair $`k-1`$. Before the next inspection save the strip contents, the head offset and state if inside, and the exterior pairs already advanced over. With width and both boundary logs combined the count is at most

```math
J=(2w)(1+2wq)L(2c)\,2^{\,n/16+2wg}.
```

Use the first donor's interior and the second donor's exteriors up to this stop. The exterior input pairs agree, and the saved snapshot and final head information give exactly the second configuration. Attach the second continuation. This always mixes on the **same temporal cut** $`[0,k)`$ even for different spatial strips. Its rank is $k$ by causality and the invertible block from the first $k$ data to the next $k$ labels. Thus the probability is at most $`F(J,k,1)`$. The old argument fixing the prefix by honesty is unavailable under enlargement.

As in [the median argument](../tape-online-claims/movement.md#charge-distinct-boundaries-on-the-same-path), if fewer than $w$ boundaries are crossed more than $c$ times, some cheap boundary on each side of the median of the first $k$ advances gives one of these two events. Sum their probabilities. In particular take $`c=\lfloor 2^{-12}n/(\sqrt p\log_2(p+2))\rfloor`$. Then $`\log_2 L(c)\le(2^{-13}+o(1))n/\sqrt p`$ and $`\log_2 J\le 9n/128+o(n)`$. For $`\Delta\le n/(512\sqrt p)`$ the exceptional fraction is $`2^{-\Omega(n/\sqrt p)}`$. Every other honest word costs $`\Omega(n^2/(\sqrt p\log_2(p+2)))`$ moves on **every** accepting path. This counts recurrent visits on one run, including any late verification. It does not need common guesses across different words.

## A ceiling for separate tests, even with one shared enlargement

For any family of cuts $`\mathcal F`$, (1) gives the exact size of the union of all their full products,

```math
|E_{\mathcal F}|=2^n\left|\bigcup_{S\in\mathcal F}\mathrm{im}\,B_S\right|
\le 2^{n+\max_{S\in\mathcal F} r(S)+\log_2|\mathcal F|}.
\qquad (4)
```

For $`n=2^p`$, order the indices by the number of changes in their binary digits with an initial zero prepended. Include every prefix cut, and repeat with a reversed ordering within each tie. Thus there are nested cuts within one ordering and incomparable ones across the two. A lag edge changes the count by at most two since a carry flips a contiguous interval of digits. At a prefix ending in layer $t$, only rows with change counts between $`t-2`$ and $`t+2`$ can cross. The change indicators form a bijective encoding, so any layer has size $`O(n/\sqrt p)`$ by the central binomial bound. Thus **one enlargement with** $`\Delta=O(n/\sqrt p)`$ permits all these separate mixtures, even though their common refinement consists of singletons. Middle cuts are balanced also on the first half up to $`O(n/\sqrt p)`$ discrepancy, since fixing the leading zero leaves the remaining change indicators uniform.

There is a sharp distinction in the closure hypothesis. If a set containing $H$ is closed under mixing **its own members** at every cut in a family, its least possible enlargement is the product of the honest projections onto the atoms of the common refinement. To isolate an intersection, first paste the first side, then keep the second side of the resulting mixture and revert everything else to the base word. Complementation uses a swap of donors. Repetition gives every atom, then every independent choice on the atoms. The product itself has the required closure. For the prefix family above it has size $`2^{2n-1}`$, since only the first claim is fixed on individual symbols. The much smaller union (4) needs only one round on honest donors. Neither construction asserts a particular tape placement. A simultaneous argument must earn its joint choices by actual matching records.

## Finite check

[Enumeration](mixtures.py) through six pairs tested all donor pairs for each cut, 1,634 sharp class examples and 5,460 ordered pairs of cuts for (4). At length sixteen the two orders above gave a union factor of 3,798 versus 32,768 for the singleton product. Run `python3 -B mixtures.py` here. The asymptotic arguments have no independent review.
