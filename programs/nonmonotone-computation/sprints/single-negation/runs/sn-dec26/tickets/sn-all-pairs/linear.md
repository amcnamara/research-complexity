# A linear-size lift

The [full-layer transfer](transfer.md) already handles a gain of order the inverse input length. A different accounting question arises when the promised gain depends on the **sum of input length and source gate count**. In this note $`s=n+B+1`$ is the size parameter of the original instance, and $`s'=N+B'+1`$ that of a lifted instance with $N$ inputs and $`B'`$ binary gates. Each source has one NOT.

**Claim.** A universal polynomial mean bound with success at least $`3/4+1066/s'`$ at every pair and pivot, for all sufficiently large instances, implies polynomial exact last-NOT deletion. The constant is chosen for simple estimates. In particular the same follows if the excess is $`\omega(1/s')`$. Conversely polynomial exact deletion gives perfect agreement with polynomial maximum cost. A gain of $`1/(4s)`$ is unconditional by [balanced choices](transfer.md#from-independent-choices-to-balanced-choices).

The construction keeps the total answer increasing on the full cube. Only the tests used for extraction are confined to selected words. No exact linear positive circuit for majority is assumed.

## Counting on selected words and their neighbors

Let $m$ be the smallest power of two at least $`\max(s,512)`$. Use $m$ new tag positions and a complete binary tree on them. A block at height $j$ consists of the $`2^j`$ leaves below a node. For $`j\ge1`$ its deviation is the number of ones minus $`2^{j-1}`$. Call a tag word admissible if in every such block

```math
|\text{deviation}|\le j^2 .
\qquad (6)
```

The counting circuit stores unary thresholds in each block. At leaves use the actual bit. At height $j$ add the two represented child counts and clip the sum to the integer interval

```math
[0,2^j]\cap [2^{j-1}-j^2-2,\ 2^{j-1}+j^2+2] .
\qquad (7)
```

Thresholds at or below the lower endpoint are constant one and those above the upper endpoint are constant zero. Compute a remaining threshold $r$ as the OR over possible represented left counts $a$ of the AND of left threshold $a$ and right threshold $`r-a`$. The condition is equivalent to the sum being at least $r$ by taking the actual left value. This realizes (7) positively on all words.

Every word within Hamming distance two of an admissible word has true counts inside (7) in every block. Induction from the leaves proves exact counting on all such words. From the root take $L$ for the test at $`m/2`$ and $K$ at $`m/2+2`$. With $`w_j=2j^2+5`$, both the number of count values and the number of nonconstant thresholds are bounded by $`w_j`$, including the leaf case. The total binary cost is bounded by

```math
m\sum_{j\ge1}2^{-j}2w_j w_{j-1}=1062m .
\qquad (8)
```

For example, expanding the product gives $`2(4j^4-8j^3+24j^2-20j+35)`$. The sums of the zeroth through fourth powers with weights $`2^{-j}`$ starting at one are $`1,2,6,26,150`$ by repeated application of $`x\,d/dx`$ to $`x/(1-x)`$ at one half.

Use these $K,L$ in [the single-guard identity (3)](transfer.md#a-transfer-against-arbitrary-laws). Even if some counts outside the selected words are clipped, $`A\lor K\lor(f\land L)`$ is increasing everywhere. Thus the actual lifted source has

```math
N=n+m,\qquad B'\le 2B+1062m+6,\qquad
s'\le 2s+1063m+6\le1066m .
\qquad (9)
```

## There are many comparable tests

Take all admissible tag words of weight $`m/2`$ on the left, all of weight $`m/2+1`$ on the right, and join pairs that differ by one insertion. Write $M$ for the number of left words. It is positive since each bottom pair can have one high bit. We show the right has at most $M$ words and there are at least $`11mM/24`$ edges.

A nonnegative finite sequence on the integers that is even and nonincreasing away from zero is a nonnegative combination of indicators of centered integer intervals, by taking consecutive differences. Convolution preserves this property. For two interval indicators the convolution counts the overlap of two intervals as their centers separate, which is constant until the shorter one starts to leave the longer one and then decreases to zero. Products and restrictions to centered intervals also preserve the property.

Within a block count assignments by deviation, requiring admissibility in that block and all descendants. At height one the sequence on $`-1,0,1`$ is $`1,2,1`$. Higher up convolve the two child sequences and restrict to (6). Thus the root has at least as many words of deviation zero as of deviation one.

For a specified block, count completions **outside** the block that respect all remaining restrictions and give root deviation zero, as a function of the block deviation. At the root this function is the unit mass at zero. Descend to a child whose proposed deviation is $z$. If $F$ is the outside count at its parent and $S$ the admissible inside count at its sibling, the new outside count is

```math
\sum_y S(y)\,F(z+y)\,[|z+y|\le (j+1)^2]
\qquad (10)
```

for a child of height $j$. This is a convolution because $S$ is even. Thus the outside count is again even and nonincreasing away from zero. Multiplying the inside and outside counts gives the same property for the marginal distribution of this block on a uniform left word.

An insertion can leave the admissible region only in a block at its upper limit $`j^2`$ with room for an absent bit. This requires $`2^{j-1}\gt j^2`$, hence $`j\ge7`$. By the marginal property, the chance of being at that limit in a fixed block is at most $`1/(2j^2+1)`$. Such a block contains at most $`2^{j-1}`$ absent positions. Summing over the blocks at each height, the expected number of lost insertions is bounded by

```math
\frac m2\sum_{j\ge7}\frac{1}{2j^2+1}
\le \frac m2\int_6^\infty\frac{dt}{2t^2}
=\frac{m}{24}.
```

Subtracting from $`m/2`$ proves the edge count. The argument uses no independence among blocks under the conditioning.


## Extracting from unequal degrees

Repeatedly discard any vertex on either side whose current degree is at most four, together with its incident edges. At most $`8M`$ edges are discarded, charging each lost edge at its first lost endpoint. This leaves

```math
E\ge(11m/24-8)M\ge7mM/16
\qquad (11)
```

edges with both endpoint degrees at least five. The final inequality uses $`m\ge512`$.

Choose one remaining edge uniformly, independently of the vector. As in [the full-layer argument](transfer.md#a-transfer-against-arbitrary-laws), predict with $`T_i(x,X)`$ on the lower word $X$ for an inclusion $`X\subset Y=X\cup\{i\}`$. All endpoints give pivots of (3) for each original data pivot. At a fixed left endpoint for low data, count the zero signals on its incident positions. At a fixed right endpoint for high data, count the one signals on its incident positions. At either endpoint let $r$ be its remaining degree and $z$ the count. Two such positions tested together force failure, since the two-change word is in the region of exact counting, whether or not it is admissible. Equation (4) at degree $r$ gives

```math
\mathbb E z\le r(1-p+1/4)+\frac{r}{4(r-1)}
\le r(1-p+1/4)+5/16 .
```

Sum over the relevant side. Its degrees sum to $E$ and there are at most $M$ summands. As before, on high data use $`T_i(x,X)\le T_i(x,Y)`$. Dividing by $E$, the error at each pivot is at most

```math
1-p+1/4+\frac{5M}{16E}
\le 1-p+1/4+\frac{5}{7m}.
\qquad (12)
```

By (9) the proposed success is at least $`3/4+1/m`$, giving advantage at least $`2/(7m)`$. Take $`J=\lceil49(n+1)m^2/4\rceil`$ in [the cost bound (5)](transfer.md#exact-extraction-at-vanishing-excess). If necessary increase the fixed minimum value of $m$ to meet the hypothesis for sufficiently large instances. Since $`m=O(s)`$, this proves the claim with polynomial cost. Only the chosen signal, with fixed tag inputs, is needed from each draw. The graph and its pruning serve to prove existence of a distribution and need no gates.

## Keeping the input-length constant

The linear-size lift can also approach the input-length coefficient $`1/2`$ in the sufficient condition of the full-layer proof. Fix $`c\gt1/2`$. Enlarge the half-width in (6) to $`Cj^2`$ for a fixed positive integer $C$ and add the same buffer of two in (7). The series in (8) remains finite. The expected lost fraction of possible insertions is at most $`1/(12C)`$. Prune up to degree $R$ for a fixed positive integer $R$. The edge count is at least $`(mM/2)(1-1/(12C)-4R/m)`$. Replace the additive $`5/16`$ per vertex by $`(R+1)/(4R)`$. For $`N=n+m`$ the last additive error in (12), multiplied by $N$, is now bounded by

```math
\frac{(1+n/m)(1+1/R)}{2(1-1/(12C)-4R/m)} .
```

Take $C,R$ sufficiently large and then the power of two $m$ at least a sufficiently large constant times $s$, rounding up. This makes the bound at most $`(c+1/2)/2`$ since it tends to $`1/2`$ as $`1/C,1/R,n/m,R/m`$ all tend to zero. Success $`3/4+c/N`$ therefore still gives inverse-polynomial advantage with $`s'=O_c(s)`$.
