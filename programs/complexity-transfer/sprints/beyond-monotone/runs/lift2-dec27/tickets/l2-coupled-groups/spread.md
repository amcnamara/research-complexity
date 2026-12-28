# Keeping the host weight in the same rank

There is also **one network** which simultaneously retains the obstruction on the projections and prevents the large constant face in [the first network](outside.md#a-necessary-continuation-cost). The latter failure is therefore avoidable within this test. We have no small full-host continuation for either choice.

For the parameters of [the selector](selector.md), take $`c=\lceil\log v\rceil`$ here as an integer coefficient, independent of the small constant used in choosing source sizes. Define

```math
 S(Z)=|Z|+c\min(T(Z),W_0),\qquad
 w=\left\lceil\frac{P+cW_0+1}{r}\right\rceil,\qquad
 J'(Z)=\lfloor S(Z)/w\rfloor.                                 \qquad (13)
```

Then $`J'\lt r`$ on the entire cube. Use the same balanced flags with the comparisons $`[S\ge jw]`$. These are positive thresholds. Count the raw ports together with $c$ copies of each of the first $`W_0`$ threshold bits for $T$. Copies are fan-out. There are $`P+cW_0=O_\Delta(v)`$ bits into the prefix counts, hence still $`O_\Delta(v^2)`$ binary gates **including** the reachability tests and exactly $k$ shared NOTs. The network is specified even on the gap.

## Two widths

1. Since $T$ is monotone, any comparable $`X\le Y`$ with the same rank satisfies $`|Y|-|X|\le w-1=O(g^2)`$. A constant-rank subcube has at most that many free bits. In particular fixing all ports on any $o(v)$ vertices leaves no constant-rank face if all other bits are free. The order of the interval bound is optimal among monotone ranks with $r$ values. Some level contains at least $`\lceil(P+1)/r\rceil`$ consecutive points of a maximal chain, and the interval between its extreme such points is constant. This statement concerns axis-aligned intervals. It does not bound complexity on other pairs of sets at one rank.
2. On a cube $`Q_i`$, the same score satisfies $`S=C_i+(c+1)|x|`$ by (1), where $`C_i=|a_i|+c(W-M)`$ is fixed. Thus (7) holds with $L-1$ replaced by $`\lfloor(w-1)/(c+1)\rfloor=O(g)`$. Indeed its two words $`U\setminus D_j`$ and $`A_i`$ belong to the same cube and (3) implies the former's score exceeds the latter's by at most $w-1$. [The arbitrary-column proof](mixed.md) carries over. For an upward image under a top, replacement by its positive image can only **decrease** its score, so (3) is preserved there as well. The list bound for the $2b$ closed tests stays $O(g)$. A prefix of length $d$ replaces $w$ by $`w2^{k-d}`$. The loss of $`\log g-O(1)`$ bits persists.

For disjoint or overlapping layouts, no selection of the order of the physical NOTs is being smuggled into the argument. The flag wiring orders them serially.

## One mixed weight, one continuation for the tests

The increase of the global weight in an upward extension can be priced by another application of (10). Keep exactly the guards and maps from [the joint proof](joint.md). For the bin with lower score $u=jw$, at each active map $i$ try every $`0\le t\le P`$, requiring the positive guard $`[|Z|\ge t]`$. Put $B=W-M$ for that map. Test the group decision of (10) on its extracted slots for the interval

```math
 a=\left\lfloor\frac{u-t}{c}\right\rfloor-B,\qquad
 d=\left\lfloor\frac{u+w-1-t}{c}\right\rfloor-B.               \qquad (14)
```

Use $d$ as upper endpoint and OR the guarded answers over $t$. The length is at most $`2+\lfloor(w-1)/c\rfloor=O(g)`$ even with negative endpoints.

* On a positive under a top, choose the witnessing lower map and $`t=|Z|`$. By (8), $`S=|Z|+c(B+|x_i|)`$, so $`|x_i|\ge a`$ and the local answer accepts. Above all applicable tops in the sense of lying under none, the escape gate in (11) accepts.
* On a negative, for any active $i$ we have $`\pi_i(x_i)\le Z`$, and $`B+|x_i|\le\min(T(Z),W_0)`$. Every live guess satisfies $`t\le|Z|`$, so $`|x_i|\le d`$. All the terms reject. As before one can remove the escape gate for literal positive images against all negatives.

Thus (9) holds with a polynomial factor for the extra $P+1$ guesses, all on one network. [Spread.lean](Spread.lean) checks the interval estimate, a slightly weaker projected bound with denominator $c$ and the floor inequalities in (14).

## Remaining test on a full separator

After fixing the external all-one vertices used for (12), the clipped count in (13) is constant. The score on the live coordinates is now just the ordinary weight plus a fixed offset. On the induced subproblem of (12), the restriction makes each bin a consecutive interval of internal weights of length at most $w$. Fixing the NOTs for one such bin would produce one monotone separator on all promised inputs in that interval. This gives a concrete continuation test at widths of order $`(\log v)^2`$ only for a separator using this rank. Neither hardness nor easiness of these intervals follows from (14), which depends on the source layout. The argument also does not assert that every remaining saturated restriction has been ruled out.
