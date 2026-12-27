# What survives off the tag promise

Use [the gate and price conventions](proof.md#claim). In this note $h$ is the base bit, with $`M=S_0(h)`$, $`s=S_1(h)`$, $`d=m+1`$. Write $`D_1`$ for the minimum charged price of a unit-gap solution, as in [the unit penalty definition](https://github.com/amcnamara/research-complexity/blob/1d70a8b0726d656fdde2cd303d8e933ce5cfbc5b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-slack/penalty.md#two-prices). The cost of a product itself counts positive gates alone. We compare a product, an extension retaining the old tests, and a full redesign.

## Input from the earlier tag construction

Use [the split and counting argument](https://github.com/amcnamara/research-complexity/blob/a33ddcf932b8f380013be616967ee01561fd107b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-reverse/tags.md#splitting-the-tag-set) at `a33ddcf`. Here is the needed statement. Take $`L=2^k`$ the least power of two at least $`2^{24}d^5(M+1)`$, so $`k=O(d)`$. Add $k$ pairs of tag bits. Write $A$ for the OR of the pairwise ANDs and $C$ for the AND of the pairwise ORs. A valid tag has exactly one high bit in each pair. It gives both literals of a $k$-bit string. Set

```math
H(x,t)=A(t)\lor(C(t)\land h(x)),\qquad a=S_1(H)+1 .
```

Fixing any valid tag recovers $h$, so $`S_j(h)\le S_j(H)\le S_j(h)+4k`$ for $`j=0,1`$. Every pair with a base extremal word and a valid tag is extremal for $H$ with the same label.

There is a balanced sign table $R$ on valid tags with classes $`T_+,T_-`$. On

```math
\mathcal Y=Y\times T_+,\qquad \mathcal Z=Z\times T_- ,
\qquad (11)
```

the minimum positive separator price is **exactly** $M$. Indeed the cited counting argument ensures every circuit of size at most $`2M+1`$ correct there has some valid cofactor correct on all base extrema. For a positive circuit that cofactor computes $h$ by monotonicity. The other direction ignores tags. In contrast, for **any fixed pair of tags** from opposite classes one differing rail is a free separator of the two tagged sides, even as the base inputs range over all of $`Y,Z`$. The unions in [the digit products](proof.md#one-product-per-digit) are essential to a price test.

Put $I$ equal to the largest power of two at most $a$ and $`K=L/I`$. We have $`a\le M+4k+1\le L`$. The [signed character construction, equation (9)](https://github.com/amcnamara/research-complexity/blob/a33ddcf932b8f380013be616967ee01561fd107b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-reverse/tags.md#why-no-reweighting-of-the-support-works) supplies tests on tags with mean $`(1+R(t)/\sqrt K)/2`$ at each valid tag. Its row selectors and both signs of each parity use $`O(I(k+1))`$ gates. Use weight $`\sqrt K`$ times this law. Extend every test $P$ by $`A\lor(C\land P)`$ so all invalid inputs are classified exactly.

## A cheap unit solution on the split

Add weight $`\sqrt K`$ times a uniform signed Walsh character of the whole tag. This means drawing a uniform subset of the $k$ positions, taking its parity, and independently choosing a uniform output sign. Maintain a parity and its complement on the paired rails by positive gates in $`O(k)`$ size, including the same validity rule. On valid tags each answer has mean one half. At distinct tags half the subsets give a parity difference, by toggling a differing coordinate. Hence the probability of either directed difference is one quarter.

The combined score on a valid tag is $`\sqrt K+R(t)/2`$. The gap on (11) is one and $`B\ge\sqrt K/4`$ throughout. For every $`1\le b\lt \sqrt K/4`$ the entire product is eligible and $`R_b=M`$ on this promise. Its charged price satisfies

```math
T_0=O(ad\sqrt K)=O\left(d^{7/2}\sqrt{a(M+1)}\right).
\qquad (12)
```

Here we used $`a/2\lt I\le a`$ and the upper bound on $L$. On the [diverging sequence](https://github.com/amcnamara/research-complexity/blob/a33ddcf932b8f380013be616967ee01561fd107b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-reverse/tags.md#a-sequence-on-which-the-losses-diverge), under the dense matching input there, $`M/a`$ grows faster than every polynomial. Thus (12) can be superpolynomially smaller than $M$ and the range covers every fixed polynomial $b$ eventually. This comparison needs the large ratio only. It does not assume $a$ is polynomial in $m$.

## Retaining the tests

At a common valid tag all tag-only tests tie. On the opposite sign split the particular list in (12) gives gap minus one. Hence no reweighting of tag-only tests yields unit gap on the total bit. To repair this particular list **by addition**, the extra price must be at least $`D_1(h)`$ by restriction to a common valid tag. The restricted tests cost no more, and $`a\ge s+1`$. Conversely take an optimal unit solution for $h$, lift each test through the validity rule, and double the added weights. Pairs with invalid endpoints can only improve since each invalid winner receives one and each invalid loser zero. Every full gap is now at least one. The additional price is at most $`2(1+8k/(s+1))D_1(h)`$, counting the rise of both source and test costs.

For a concrete total control, instead add weight two on the exact test $H$. On valid tags gaps now lie in $`\{1,2,3\}`$, equal tags give no reversal and invalid endpoints give none either. For $`1\le b\lt\sqrt K/12`$, the eligible pairs are **exactly** the cross-label pairs with distinct valid tags. All such products can use $h$ at cost $M$ and (11) forces that cost. Thus $`R_b=M`$ even though each fixed pair of distinct tags admits a free wire. The full price includes $`2(a+S_0(H))`$ in addition to (12).

## Even new tests cannot cheaply erase the noisy product

For **any** weights of price $`T'`$ giving unit gap on (11), retain just the requirement that the signed uniform character component of mass $`\sqrt K`$ is included. All other tests may change. Let $`R_b^{\mathrm{split}}`$ use only subproducts of (11) for those weights. Then

```math
M\le R_b^{\mathrm{split}}+
O\left(\frac{d^3 b^2 (T')^2}{aK}\right)
\le R_b^{\mathrm{split}}+
O\left(\frac{b^2 (T')^2}{d^2(M+1)}\right).
\qquad (13)
```

In particular, even if the new list solves the full bit, when $`bT'=o(dM)`$ one product within the old split still requires $`(1-o(1))M`$ gates.

Take the midpoint of the new gap on (11). Call points within distance **strictly less** than $`u=\sqrt K/(8b)`$ of it low and the remaining points high. Between low points on opposite sides, $`bg\lt 2bu=\sqrt K/4\le B`$. Take a separator $Q$ for this one low product, or a constant if a side is missing. Obtain $F$ separating the high winners from all losers and $G$ separating all winners from the high losers. Then $`(Q\lor F)\land G`$ separates (11).

Each nonempty high product has gap at least $u$. Let $`W'`$ be the new total mass, hence $`u\le W'\le T'/a`$ in that case. On $`n=m+2k`$ inputs sample $`J=\lceil32(n+1)(W'/u)^2\rceil`$ indices proportional to their weights. For the single difference $X$ on a pair, $`\mathbb E X\ge u/W'`$ and $`\mathbb E X^2\le1`$. The [same moment computation](proof.md#one-shared-sample-for-nearby-pairs) with $`\lambda=u/(2W')`$ gives failure at most $`\exp(-8(n+1))`$ per pair. A common threshold of the sampled count works at total charged sample price at most $`4JT'/W'`$ by the same union and expectation bounds. Sorting costs $`O(Jd^2)`$ with elementary networks for $`J\le2^n`$. Otherwise directly use $h$ in $`O(2^m)`$ gates. The total per high product is at most

```math
O(d^3 W'T'/u^2)=O(d^3 b^2 (T')^2/(aK)).
```

This also pays for the two combining gates when needed. With both high sides empty just use $Q$. The price $M$ on (11) and $`aK\ge L`$ give (13). The argument uses only the uniform component's lower bound on $B$.

## Replacing all tests

For any full unit solution on $H$, restrict to a fixed valid tag. It gives a base solution with no higher price. Its $`R_b`$ is at most that of the given full solution. Indeed embed any base eligible product at this one tag. Its minimum separator size is unchanged by restriction and by ignoring the tag in the converse direction.

In the other direction start with any base solution and apply the validity lift to each test. The total price rises by a factor at most $`1+8k/(s+1)`$. On all valid pairs the scores and reverse weights are inherited exactly, and no invalid endpoint can introduce a reversal. Every eligible product now projects onto a base eligible product. A separator for that projected product suffices, even when different words have different tag sets. Consequently, with superscripts indicating the target and specifying this lift,

```math
R_b^{H}=R_b^h,\qquad R_{b,Lj}^{H}=R_{b,j}^h\quad(j\ge1,\ Lj\le 2^n,\ j\le2^m).
\qquad (14)
```

For the second equality every projection loses at most a factor $L$ in cardinality per side. Conversely use all valid tags at each base endpoint. Fixing a common tag certifies the lower bound on separator cost. This uses the [size-restricted definition](large.md) with the same $b$.

Thus allowing all new tests recovers the old unrestricted problem at comparable cost. Small unit price on (11) alone buys no such lift. Even an exact separator of (11) must be extended with care. At size at most $`2M+1`$, take the guaranteed good cofactor of the positive separator and apply the validity rule for at most $`4k`$ further gates. For a larger size just use the direct $`M+4k`$ upper bound. This last conclusion depends on the simultaneous cofactor property of the chosen split.
