# How many high-width restrictions can an exception remove?

**BARRIER · uniform · candidate.** At locality three the exponential rate is sharp. Use the [exact print, promised denominator and constant](density.md) $`\gamma\gt3/10`$. All fractions below are among **distinct promised prints**, at a fixed $m$ and its full length $`N=\Theta(m\log m)`$. All logarithms without a base are binary. A face frees individual printed bits, each once, with everything else pinned. All assignments must be promised. Width is the least possible maximum real matrix rank over edge cuts of a subcubic tree with the free bits as leaves. A real tree tensor network of bond dimension $D$ has width at most $D$ by fixing the cut index and summing its $D$ separated products.

Let $r$ be a growing multiple of 24. For the first two statements take $r=o(m)$, for example $`r=24\lfloor m/(24\log m)\rfloor`$. For sufficiently large $m$, call an $r$-bit face expensive if its exact answer has width at least $`2^{r/960}-1`$.

* The union of **all** expensive faces has fraction $`2^{-\gamma m+o(m)}`$. The same holds within each colour. A disjoint subfamily already has this rate and one polynomial-size uniform Boolean circuit family gives the answers throughout it.
* The smallest fraction of promised prints one must delete to hit every expensive face also has rate $`2^{-\gamma m+o(m)}`$. Even after a hit, a large expensive subface may remain. Removing a fraction $`2^{-(\gamma+\epsilon)m}`$ for any fixed $`\epsilon\gt0`$ misses almost every face in the packing. Conversely a deletion of fraction $`2^{-\gamma m+o(m)}`$ leaves a single projection correct on all survivors.
* With linearly many free bits the construction gives width $`2^{\Omega(m)}`$ on a disjoint family of fraction $`2^{-\Theta(m)}`$. The union of **all** expensive faces is still exponentially sparse for $`r\le m/32`$. The sharp constant above concerns sublinear dimension. The linear-dimension example gives width $`2^{\Omega(N/\log N)}`$ in print length.

These are distributional and restricted conclusions. The exceptional prints remain part of the full promise. No worst-case lower or upper time bound follows.

## The upper bounds already allow overlap

Let $`B_m=B_m^0+B_m^1`$. Delete all promised prints with a second mutual step. By [equations (3)–(5)](density.md) this takes at most $`2^{-\gamma m+o(m)}B_m`$ prints. Every expensive face contains a deleted point. Each point lies on at most $`{N\choose r}`$ coordinate faces of dimension $r$, since the free positions determine the face through that point. The entire union therefore has size at most

```math
E_m {N\choose r} 2^r.
```

For the example dimension above, $`r\log(eN/r)=o(m)`$, giving the claimed upper exponent. Here $e$ is Euler's number. More generally a face of width $D$ contains at least $D-1$ exceptions, since each changed point adds at most one rank at every cut of the projection. This divides the incidence bound by $D-1$. The factor counting choices of free positions can be too costly for larger $r$.

**Omit row equations instead.** Every print in such a face differs in at most $r$ printed bits from a continuing print. One edit, even to a wire name or arity, touches just one row. The header cannot vary. So there is a set $J$ of $r$ vertex coordinates such that outside $J$ **both** lists agree with a continuing print. Keep its pair $t,v$ as a witness, even if these are no longer the first two proposals after editing. On all coordinates keep the condition $P(0)=0$.

Fix $J$ and one joint type from [equation (2)](density.md#counting-the-first-and-second-steps). For each witness in the type, the probability that a uniformly random syntactic print meets these relaxed conditions is bounded by

```math
2^{-r}4^{-(m-r)} Q_{\bar J}((t\oplus v)_{\bar J}) R_{\bar J}(t_{\bar J}).
```

Indeed outside $J$ we have the same independent row equations as before, each contributing a leading factor at most $1/4$. The two laws are the marginals of the type's product laws. On $J$ only the predecessor at zero is tested. Each pair of projected arguments has at most $`4^r`$ preimages. Summing over witnesses therefore costs at most this factor on the normalized laws. Taking the union bound over types and sets $J$, the size of the entire neighbourhood among source-valid prints is at most

```math
A_m(m+1)^3 4^{-m}{m\choose r}8^r. \qquad (N)
```

This includes all overlapping promised faces with **at most** $r$ free bits and width greater than one, even if all free positions are in names. The last two factors together cost $`2^{o(m)}`$ for any $r=o(m)$. For $`r\le m/32`$ their base-two logarithm is at most $`m(h_2(1/32)+3/32)\lt 3m/10`$, since $`h_2(x)\le x\log(e/x)`$ and $`\log e\lt3/2`$. This gives exponential sparsity also within either colour by [the denominator bound](density.md#preserving-the-exponent-under-the-full-promise).

## A disjoint family

The construction works for any sufficiently large multiple $r$ of 24 with $`r\le m/100`$. Write $`b=20r`$ for the number of checks. Reserve $h$ guard bits as in [the denominator proof](density.md#preserving-the-exponent-under-the-full-promise). Start with

```math
n=m-h-(r+2b+1)
```

base coordinates, so $`n\ge m/2`$ for large $m$. Fix two disjoint supports of size $r$ there. Use their characteristic vectors $t,v$ with the colour position in exactly one, allowing either orientation. Condition on $`S(0)=t,\ S(t)=v,\ P(0)=P(t)=0,\ P(v)=t`$.

**Supply of backgrounds.** Among $`A_n`$ base prints this event has fraction at least

```math
4^{-n}2^{-O(r\log(m/r))}. \qquad (6)
```

The first values at zero cost $`4^{-n}`$. Conditional on them the name lists retain their laws. In each successor row needing no change it suffices to avoid the support of $t$, with probability at least $`1-3r/n`$. In each of the $2r$ changing rows it suffices to address that support and obtain the opposite fair bit, with probability $`\Omega(r/n)`$. In a predecessor row with $`t_i=0`$, avoiding both supports suffices and costs probability at least $`1-6r/n`$. For each of the $r$ remaining rows use arity three, first name in the support of $v$, both others outside both supports. The address on $t$ stays zero and a fresh cell must be one on $v$. This again has probability $`\Omega(r/n)`$. All rows are independent, proving (6).

At least half of these prints admit the $h$ tests of the [two-step guard construction](density.md). Choose one extension per such print. Its only edges are now $`0\to t\to v`$, suppressing zero guard coordinates. Let $u$ denote an entire guarded word below and keep the guarded proposals independent of all further bits.

**Check layouts.** On $r$ data sites make $b$ ordered pairs $`(i_j,k_j)`$ in 20 consecutive blocks of length $r$. Within each block each list is a permutation. Require distinct ends of each pair and, in the underlying simple graph $G$, an edge between every two disjoint sets of $`r/4`$ sites. The maximum degree is at most 40. Repetitions between pairs are allowed.

At least $`c(r!)^{40}`$ lists qualify for an absolute $`c\gt0`$. Indeed the relative permutations are independent and uniform. Each has no fixed point with probability at least $1/3$ by the alternating inclusion-exclusion series. For disjoint sets of size $r/4$, a permutation misses from one to the other with probability at most $`(3/4)^{r/4}\le\exp(-r/16)`$ by sampling without replacement. Subtract $`3^r\exp(-20r/16)=o(1)`$ from $`3^{-20}`$. This counts the ordered input lists, without requiring distinct simple graphs.

**New rows.** Add data $y$ of length $r$, flags $c$ and copies $z$ each of length $b$, and one bit $f$. Use permutations $`\sigma,\pi`$ of the checks with $`\sigma\circ\pi`$ a single cycle. For free bits $x$ the new rules are

```math
\begin{aligned}
S^y_i&=x_i u_{a_i}(\neg u_{d_i})(\neg u_{l_i}), & P^y_i&=0,\\[0pt]
S^c_j&=0, & P^c_j&=z_{\pi(j)}\lor(y_{i_j}\land y_{k_j}),\\[0pt]
S^z_j&=c_{\sigma(j)}, & P^z_j&=0,\\[0pt]
S^f&=c_1\land\neg f, & P^f&=f .
\end{aligned}
```

Here $`a_i`$ names a set position of $t$, and $`d_i,l_i`$ name distinct base positions outside its support. The $x_i$ are **printed constants**, each exactly entry $100$ of one successor table. Thus the free positions are individual raw bits with no repeated encoding. The largest arity is three.

**All edges.** The source still has the required predecessor and a mutual step to the blank extension of $t$. A possible tail projects to zero or $t$ and has $`y=z=0`$. The returned flag equation is

```math
c_j=c_{\sigma(\pi(j))}\lor (S^y_{i_j}\land S^y_{k_j}),\qquad f=c_1\land\neg f .
```

The last equation forces $`c_1=f=0`$. Following the cycle forces all flags and violations zero. Conversely these zero choices work exactly when there are no violations. At zero the successor data are zero. At $t$ they are $x$. Thus the second step exists exactly if the ones of $x$ form an independent set of $G$. In that case it leads to $v$ with data $x$ and blank remaining appended fields. In the other case $t$ is a sink. Every print has just one other endpoint. No off-promise answer or choice between endpoints is used.

**One shared rule.** On this entire union the answer is the colour of the first successor unless the second proposal is mutual, in which case it is the colour of the second successor. The rule is the same for every layout and reads the printed wiring. Four evaluations or fewer of the two maps and word equality suffice. A binary multiplexer per printed name and a constant-size truth-table lookup per output cost $`O(m^2)`$ gates per evaluation with fixed arity bound. Include padding handling, header and equality at polynomial cost. A polynomial-time generator given the length finds the dimension by the length formula, writes the same connections with fan-out, and uses a default at other lengths. This total family need only be correct on the indicated union. It receives no graph, good-layout certificate or advice.

## Counting the printed family

Take arity three for constant rows, with **all** ordered triples allowed. For a copy row keep the distinguished input first, with every ordered choice of two other names. Fix one printing of the two stop-bit rules. Per guarded background the following is a lower bound on the number of distinct faces.

```math
c(r!)^{40}\ b!(b-1)!\ \big((m)_3\big)^{r+2b}
\big(r(n-r)_2\big)^r\ \big((m-1)_2\big)^b . \qquad (7)
```

The leading terms count the check lists and the two permutations. Choose the first permutation freely and the composite cycle freely. The composite determines the second given the first. Next come the $`r+2b`$ constant rows, the $r$ data triples and the $b$ copy rows. Even symmetric AND inputs are ordered names. All choices can be recovered by reading the fixed positions of the print, including the base names after undoing padding. Distinct choices give **disjoint** faces with the same free positions. No factor for a graph automorphism or a second guard list has been used.

For clarity, $`(m)_3`$ is within a constant factor of $W_m$. Each data row retains a fraction $`\Omega(r/m)`$ of row choices in its names. From $`s!\ge(s/e)^s`$, the two permutation factors supply $`2b`$ name slots and the 40 factorials supply another $`2b`$ at cost $`2^{O(r\log(m/r))}`$ relative to unrestricted slots, absorbing the one missing factor $b$. The copy rows have $`2b`$ further freely varying names. Thus (7) is at least $`W_m^{2(r+2b+1)}2^{-O(r\log(m/r)+\log m)}`$. The stop rows cost only $`O(\log m)`$ bits. Reprinting base rows costs a further factor $`(W_n/W_m)^{2n}=2^{-O(h+r)}`$ since $`n\ge m/2`$. The guards cost $`O(h\log m)`$ bits.

Together with (6), the number $M$ of disjoint faces satisfies

```math
A_m 4^{-m}2^{-O(r\log(m/r)+h\log m)}
\ \le\ M\ \le\ E_m . \qquad (8)
```

Each face contains a second step at $x=0$, proving the upper bound. Every face contains both colours. One may also take equal numbers from the two orientations with identical check layouts to balance the union exactly, by retaining the smaller background count on each side. Both orientations satisfy the same lower estimate.

For $r=o(m)$, the loss in (8) is $o(m)$ since $`x\log(1/x)\to0`$ as $`x\to0`$. There are $`2^r M`$ prints in the union and at least $M$ in each colour. Dividing by [the promised counts](density.md#preserving-the-exponent-under-the-full-promise) gives the asserted rate. In particular the second-step deletion itself has this rate even if one counts only promised prints where the first bit of $S(0)$ is wrong. The all-zero assignment in each face has this property.

For $`r=24\lfloor m/2400\rfloor`$ the loss is $O(m)$. The lower fraction follows. For this disjoint union the upper fraction is at most $`2^{r-\gamma m+o(m)}`$ since $`M\le E_m`$ and $`r\le m/100`$. This gives the claimed two-sided exponential order. The count explicitly prices redundant names in both numerator and denominator. It says nothing about a law uniform on distinct semantic graphs.

## Every tree and every deletion pattern

A subcubic tree on $r$ input leaves has an edge with both sides of size at least $r/3$. Move toward any side with more than half until none remains, then choose the heaviest side there. For such a split, a maximal crossing matching in $G$ has at least $r/12$ edges. Otherwise the unmatched sets on each side contain $r/4$ sites with no joining edge. Select an induced matching greedily. Each choice eliminates at most 80 matching edges including itself, by the degree bound. Pin all nonselected inputs to zero. On the $s$ selected edges the cut matrix of the independent-set indicator is

```math
\begin{pmatrix}1&1\\[0pt]1&0\end{pmatrix}^{\otimes s},\qquad s\ge r/960.
```

Its rank is $`2^s`$. Complementing the indicator loses at most one rank. This proves the width bound on either orientation and on every Boolean completion. It holds over any field. This is exact rank. For example, independence has probability at most $`(3/4)^{r/12}`$ under uniform data, by just one crossing matching. Constant error under that law can be achieved by the majority colour.

If $D$ promised prints are deleted, at least $`\max(0,M-D)`$ of the original disjoint faces remain complete. Exactly $M$ deletions suffice to hit that packing, a $`2^{-r}`$ fraction of its prints. We make no claim that these particular hits suffice for all overlapping faces. The universal deletion above does suffice. The lower bound $M$ and the universal upper bound give the same exponent relative to $B_m$ in the sublinear regime.

**Even a broken face can contain a complete hard one.** Put $`k=\lfloor r/384\rfloor`$. If fewer than $`2^k`$ points of a face were deleted, choose $k$ independent sites greedily, possible since each choice removes at most 41 sites. Some assignment to these $k$ positions occurs in no deleted word. Fix that assignment and set all their neighbours to zero. This leaves at least $`r-41k\ge7r/8`$ free sites and a complete restriction. The answer there still tests independence on the remaining induced graph, up to complement. A balanced split now has at least $`7r/24`$ sites per side, hence a crossing matching of size at least $`r/24`$ by the same quarter-set condition. Every tree still needs rank at least $`2^{r/1920}-1`$. At most $`\lfloor D/2^k\rfloor`$ packed faces can lose this guarantee. Thus one deletion per face and destruction of every large complete restriction are genuinely different costs.

[counts.py](counts.py) checks the omitted-row inequality on 5,884 combinations of an omitted set and a joint type through $m=6$. [Cycle.lean](Cycle.lean) verifies the flags and the classification of all mutual tails given the covering orbit. [cycles.py](cycles.py) tests small layouts and broken guards.
