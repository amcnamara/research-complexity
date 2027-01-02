# A common neighborhood of legal signed encodings

MARGINAL · [cover](../../../../../../OBLIGATIONS.md) · supporting geometry for a private block that reads a few arbitrary affine functions of the raw bits. This modifies the interior reserves of [the selected-law examples](dense.md) at `fec7df92d5764dc49907dd67aecb0dd42e5d1e41`. All assertions about convex hulls of encodings here are used to average actual required binary inputs.

## A box from the carries

For a positive odd integer $`n\lt2^d`$, allow fields $`P,N`$ of $d+1$ bits, with negative top bit zero and $`P-N=n`$. Let $`c_i`$ be the carry into position $i$ when adding $n$ to $N$, starting at $`c_0=0`$. Write $`r_i=(n\bmod 2^i)/2^i`$. For uniform $N$ in $`[0,2^d)`$, the mean bit vector $`\mu(n)`$ has the two lower bits at each position both of mean $1/2$ and top bits of means $`n/2^d,0`$. The expected carries are $`r_i`$. Suppose

```math
             4a\le r_i\le1-4a\quad (1\le i\le d)
```

for a fixed $`0\lt a\le1/8`$. Consider expected bit vectors centered at $`\mu(n)`$, with coordinates

```math
 \begin{aligned}
 \mathbb E(P_i-N_i)&=t_i-2t_{i+1} &&(0\le i\lt d),\\[0pt]
 \mathbb E(P_i+N_i)&=1+v_i &&(0\le i\lt d),\\[0pt]
 \mathbb E P_d&=n/2^d+t_d,\qquad \mathbb E N_d=0 .
 \end{aligned}                                                     \qquad (1)
```

Here $`t_0=v_0=0`$. The linear map from $(t,v)$ to deviations is independent of $n$. Every actual encoding has deviation coordinates of absolute value at most one, using $`t_i=c_i-r_i`$ and $`v_i=P_i+N_i-1`$. At the bottom, oddness forces opposite bits. Conversely the whole box of radius $a$ in the remaining coordinates is attainable in the convex hull.

To see this, assign carry probabilities $`p_i=r_i+t_i`$. For $`n_i=0`$ the carries can only drop, so we need $`p_{i+1}\le p_i`$. For $`n_i=1`$ they can only rise. Both follow from $`r_{i+1}=(n_i+r_i)/2`$ and the displayed margin, handling the first bit separately. Couple consecutive Bernoulli variables monotonically, and take the chain with those transitions. The difference $`P_i-N_i=n_i+c_i-2c_{i+1}`$ now lies in $`\{-1,0,1\}`$. It has the required mean. When nonzero it forces opposite bits. Otherwise either equal pair is possible and has the prescribed carry. The probability $f$ of this freedom is $`p_i`$ for a one digit and $`1-p_i`$ otherwise. At $`i\ge1`$ it is at least $a$. Choose both ones with conditional probability $`(f+v_i)/(2f)`$, otherwise both zeros. Set the top positive bit to $`c_d`$. This proves (1) on legal encodings. The top is an ordinary bit within the original field.

## Which edges have to move

Use the old size $l$, $`B=2^{l^4}`$, disjoint five-label groups, two-sided state extension $E$ and notation in [the dense-row result](dense.md#test-points-locations-and-scale). Call the old labels within the five-label groups active. Retain $`m=l/4+O(1)`$ groups, with the exact congruence chosen below. Choose the trade $`\Delta`$ on two group markers and two group fillers. In each old comparison take all other trades on the free groups alone as before. Each product uses the positive literal and one designated filler of each group. Then at each old edge the individual coefficients of each trade sum in [the column and repair formulas](../cc-marginal-coupling/coupling.md#common-columns-for-one-private-lift) are bounded by an absolute constant. Indeed the orientation trades of distinct indices have disjoint supports, and the cross products for different pairs of indices use distinct edges. The two constant trades may overlap these.

In the reference extension take $G$ to be the physical edges with a nonzero old pair coefficient on two distinct active labels. These are the only edges whose reference values can change among the old comparisons. All other edges have fixed readings, including the [possible correlation changes](states.md#extension-and-locations-of-changes) on rigidifying. Those latter changes are dealt with separately. Our aim is to arrange a common band as in (1) for each edge of $G$ throughout the comparisons.

## A positive background on the old tight masks

Form a measure $Z$ on masks tight for all old orientations. List once each pattern selecting active labels from at most four groups and hitting each orientation once or twice. Pad each with a fixed prefix of the unused old fillers to size $l$, possible for $`l\ge20`$ and $`m\le l/4`$. For $`e\in G`$ put $`z_e=4Y_e(E(Z))/L^2`$. This is a positive integer. Every pair of distinct active labels can occur in each of the four prescribed membership patterns. For two required literals of different variables add an opposite to one of them. Two opposite literals already suffice. One required literal without a marker can use a fresh marker, as can a pattern requiring only fillers or absence. A required marker and literal, or two markers, already work. Fresh markers can avoid both specified labels. Thus even a complemented physical product has a positive event for some such mask, as the two old indicators may be independently prescribed. The parity averages have denominators dividing four.

Up to relabeling, the $`z_e`$ are a finite list of polynomials in $m$ of degree at most four with denominators dividing $24$. Indeed hold fixed the one or two specified groups, choose the other used groups by binomial coefficients and count finitely many local patterns. The only parity cases are constant, one bit, two equal bits or two distinct nonzero parities. At $m=4$ these counts are positive and bounded by $`4\cdot2^{20}`$. Take $`g=23`$, $`R=2^g-1`$ and choose $m$ largest at most $l/4$ congruent to $4$ modulo $24R$. Then no $`z_e`$ vanishes modulo $R$.

## Spacing and stability

Let $D$ be the [common determinant product](thin.md#a-common-integer-scale) with $`\log_2 D=O(l^3\log l)`$. Take $`h=10(g+10)`$. There is a positive multiple $`D'`$ of $D$ that is a sum of signed powers $`2^{hi}`$ at distinct indices, of bit length $`O(h(1+\log D))=o(l^4)`$. Among binary subset sums of $`1+\lceil\log_2 D\rceil`$ such powers starting at index zero two agree modulo $D$. Their positive difference suffices. Set

```math
 K=D' B^6,\qquad C=\sum_{j=0}^{\lfloor19l^4/g\rfloor}2^{gj},\qquad
 \widehat q=E(Kq+CZ).                                             \qquad (2)
```

This is one affine extension on all the comparisons. Integrality, nonnegativity of genuine measures and all their affine identities persist. The added measure has zero loss on every tested old cut. The new mass is still below $`2^{32l^4-1}`$, since the number of patterns in $Z$ is polynomial in $l$. The old unit loss becomes $`-KL^2`$.

Divide each reading at $`e\in G`$ by $`L^2/4`$, a power of two. The result is an integer of the form

```math
             z_e C+H'_e B^{20}+
                    D'\sum_{j\in\{6,9,11,12,14,17\}}a_{ej} B^j.    \qquad (3)
```

Here $`H'_e`$ is an integer independent of the comparison and $`|a_{ej}|\le128`$. To verify the list, the common base is a multiple of $B^{14}$, and the scaled center changes use $B^{17}$. The constant trades and the column corrections use $B^6$ and $`4B^{12}`$. The repairs add terms at $`B^{14}-B^{11}`$, $`B^6`$, $`4B^6`$ and $`4B^9`$ by [the integral repair formula](../cc-marginal-coupling/coupling.md#the-two-integral-repairs). At a fixed edge the product sum and orientation sum each contribute at most one unit per trade type, and the old pair coefficient after division has magnitude at most four. These bounds give the stated loose constant.

Between positions $l^4$ and $`18l^4+2g`$, the background digits are periodic in blocks of length $g$, each containing both digits. In fact writing $`z_e=Rk+s`$ with $`1\le s\lt R`$, the low part of $`z_e C`$ is $`sC-k`$ modulo $`2^{g(1+\lfloor19l^4/g\rfloor)}`$. Subtracting $k$, polynomial in $l$, affects only $`O(\log l)+g`$ low digits. The last term of (3) adds or subtracts a number of magnitude at most $128$ at each of a list of bit positions spaced at least $h$ apart, all between $`6l^4`$ and $`17l^4+o(l^4)`$. Each affects at most the next $`9+2g`$ digits including its starting digit. After its first eight bits any carry or borrow stops at the next appropriate periodic digit. Thus there are disjoint altered intervals with long untouched periodic gaps. All runs of identical digits in the stated band have bounded length, for example at most $h$.

For each edge separately start at a one within $g$ positions of $l^4$ on its upper side, and end at a zero within $g$ positions above $`18l^4`$. These choices are common to the comparisons. Use the final zero as the positive carry bit at the top, leaving the preceding $d$ digits as the integer $n$ in (1). All bits **outside** this band can be fixed identically at the original positive encoding. Restoring the power of two just shifts the positions. The value of $n$ on this family is affine in the pair reading. Its odd low bit and the run bound give the margin in (1), for instance with $`a=2^{-h-4}`$. This tiny constant is independent of size. The argument is asymptotic.

## Checks

[band.py](band.py) checks all 9,362 box corners through five digits, 23,552 tight base patterns at four groups, and 340 signed sparse perturbations of periodic strings. [Band.lean](Band.lean) verifies the two transition margins with carry deviations of size $b$ at margin $4b$, the centered difference and equal-pair mixing. Lean 4.19 at trust zero reports `propext`, `Classical.choice` and `Quot.sound`. The placement, polynomial counting and stability argument are manual. These are witness constructions for a lower bound. There is no assertion of efficient generation of the measures.

```sh
D=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-marginal-selected
python3 -B "$D/band.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Band.lean")
```
