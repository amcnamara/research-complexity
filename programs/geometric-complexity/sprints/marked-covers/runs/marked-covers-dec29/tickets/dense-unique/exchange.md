# Exact pair words from intact top caps

Consider a plat with adjacent top and bottom caps. Geometric meridians on a horizontal cut are based via one empty front region. They are positive for down strands, inverse to the ordinary positive meridian on up strands. Read path factors in travel order. A positive letter $`R_j`$ moves the right strand over the left and updates consecutive geometric labels by

```math
             R(a,b)=(b,b^{-1}ab).
```

The rule holds for the generators themselves in the exterior group. It also holds in every quotient. A top cap therefore has labels $`(a,a^{-1})`$ if its left geometric meridian is $a$. See [the front basing convention](../based-plat/source.md) and [Eisermann, Theorem 3.1](https://msp.org/pjm/2007/231-2/pjm-v231-n2-p04-s.pdf#page=16) for signed Wirtinger transport.

**Local statement.** Take $k$ consecutive top caps with first labels $`a_0,\ldots,a_{k-1}`$. Below the caps and above the old braid one may expose each pair of labels in its original order in a disjoint four-strand window, without changing the unmarked knot or the preferred filling. There one simple loop with a specified approach reads either $`a_j a_i^{-1}`$ or $`a_i a_j^{-1}`$ for $`i\lt j`$. This is a simultaneous based assertion. The loop itself stays in the window. The approaches used to compare basepoints can be long.

## No conjugation left over

For a meeting with first strand in position $f$, use three levels of crossings

```math
       R_{f+1},\qquad (R_f,R_{f+2}),\qquad R_{f+1}.
```

Parentheses denote disjoint slots. With $`u^v=v^{-1}uv`$, the labels at these levels are

```math
\begin{aligned}
 (a,a^{-1},b,b^{-1})
    &\longmapsto (a,b,(a^{-1})^b,b^{-1})\\[0pt]
    &\longmapsto (b,a^b,b^{-1},a^{-1})\\[0pt]
    &\longmapsto (b,b^{-1},a,a^{-1}).
\end{aligned}
```

Indeed both physical left legs pass under $b$ then $`b^{-1}`$ in the downward calculation. These transport factors cancel. The right legs stay over. On the upward leg one reads the reversed inverse product, still identity. Each crossing between the two caps involves one of the two legs from each. Each cap has one strand of each direction, so the four oriented signs add to zero. This keeps even the raw transport and writhe under control. Keeping just one leg from a moving cap could leave a conjugation. For instance the single positive crossing of $(12)$ under $(23)$ replaces $(12)$ by $(13)$.

Use $k$ stages $`t=0,\ldots,k-1`$. At stage $t$ match positions $p,p+1$ in the current **cap** list, with $`0\le p\lt k-1`$ and $`p\equiv t\pmod 2`$. Read just before interchanging the two complete caps. Use the three levels above in parallel at disjoint matches. Keep idle positions straight. This is the [odd-even reversal schedule](../dense-loops/network.md#exactly-one-meeting), now on two-strand items. A label in an even initial position moves right, waits once at the far end and goes left. A label in an odd initial position moves left, waits once and goes right. This follows by changing matching parity after each move or wait. The final position of $i$ is $k-1-i$. At even width the two stage sizes are $k/2$ and $k/2-1$, equally often. At odd width each stage has $(k-1)/2$ matches. Thus there are exactly $`\binom k2`$ interchanges. Every pair must cross to reverse its order, so it meets exactly once, with the smaller index on the left before the exchange.

After the last stage append the literal inverse braid. Reverse also the letter order within each parallel level when flattening. All readings are on the forward part. Forgetting the marks leaves a braid followed by its inverse. Cancel successively in a ball relative to its ends. This is a diagram of the original knot by ambient isotopy, preserving meridian and preferred longitude. The same fact follows at the cuts from invertibility of the crossing rules. The top tuple extends uniquely through all the new cuts and is unchanged at the entry to the old braid. In particular the new readings never require freely labeling a copy of an input. Introducing this region **after** any hyperbolicity proof for the original plat is legitimate. The enlarged diagram need not be alternating.

## Order matters at the rectangle

Work in the straight interval before the exchange. Use coordinates $(x,y,z)$ pointing right, down the page and toward the viewer. Center the chart between the middle two strands. The straight tubes, of square radius one, have centers at $x=-12,-4,4,12$ and depth $z=0$ for $`-1\le y\le 1`$. On the transverse plane $y=0$ use the boundary of $`[-6,6]\times[-2,2]`$ in $(x,z)$. Start at $(0,0,-2)$, reached from the front through the gap $x=0$. The stem can meet the rectangle on its way to that point. It is auxiliary to the based calculation and is never counted as part of the embedded cycle.

To read the word, slit the transverse disk behind each tube, extending toward negative $z$ from the tube to the back of the disk. The slit complement is simply connected. Traversing a slit toward increasing $x$ reads its positive geometric meridian, as seen on a small counterclockwise square approached from the front. Front approaches to all these small squares can therefore be taken in the same coordinates. They agree with the Wirtinger basing since paths to the front of this chart can all be made in the empty front slab.

* A positive circuit from the back midpoint goes **right** first. It crosses the slit of the third strand and later the slit of the second strand, both positively. Its exact word is $`b a^{-1}`$.
* The opposite circuit gives $`a b^{-1}`$.

Using the front midpoint as the based start would change the order in the first product. The back approach ensures the stated order even for noncommuting labels. The [three-edge replacement](triangle.md) uses the same orientation and extends this stem by a radial segment. Thus both descriptions give the same based word. The crossings implementing the exchanges occur outside all the marked windows.

## Application to the unique classes

Use [the single-fibers plat](../single-fibers/construction.md) at `87cdf97ffa221975a47c2365dc4e59f8e198ebf2` as [independently reviewed](../check-unique/review.md) at `30895ea5f5c0a4a4d557fba8d3638a9f98ff43c0`. Its hyperbolic output is a preferred $1/15$ filling of a plat on $2(n+3)$ strands, with $2401n+970$ literal crossings. Let $`d_i`$ denote the geometric down meridian at slot $2i-1$. Leave the first two cap pairs alone. Use the remaining $k=n+1$ items starting at slot five, with

```math
        a_0=d_3,\qquad a_i=d_{3+i}\quad (1\le i\le n).
```

At the meeting of $0,j$ use the positive circuit. At the meeting of $i,j$ with $`0\lt i\lt j`$ use the negative circuit. The complete list is then

```math
         L_j=d_{3+j}d_3^{-1},\qquad
         L_i L_j^{-1}=d_{3+i}d_{3+j}^{-1}.
```

All words are literal in the old top generators. In particular no independent conjugations at different meetings are needed. Every item occurs in $n$ separate readings while its two physical legs carry one fixed pair of labels at every stage boundary.

Here is the precise input about covers from the reviewed source. The trivial action is allowed. Every other filled $`S_5`$ action has, up to one simultaneous relabeling, down labels

```math
 (D,X,Y,z_1,\ldots,z_n),\qquad
 D=(12)(34),\quad X=(13)(25),\quad Y=(12)(45),\quad Z=(15)(24),
```

where each $`z_i`$ is independently $Y$ or $Z$. Every such choice is legal, determines one action in these coordinates and gives a free orbit of $120$ labeled actions. The triple alone is transitive. Let $`x_i=0`$ or $1$ for the two choices respectively. Then $`h=ZY^{-1}=(14)(25)`$ and the displayed words evaluate to $`h^{x_j}`$ and $`h^{x_i-x_j}`$ respectively. Thus the number of moved sheets divided by four gives every bit and every pair XOR on one and the same cover. Even the all-zero vector gives one connected class. Isomorphism over the base corresponds to the simultaneous relabeling orbit. The local exchanges and the mesh changes add no further classes.

## Formal scope

[Exchange.lean](Exchange.lean) checks the four Hurwitz crossings on arbitrary group elements in both directions, their cancellation even on unrestricted four-tuples, the correspondence of every prefix of exchanges with cap permutations, and restoration by the reversed inverse schedule. No involution or commutation assumption occurs. The earlier [Meet.lean](../dense-loops/Meet.lean) at `0b11c8d638ede05f612345783e455e955aa9975e` checks the meeting schedule, with positions translated from one-based to zero-based here. Identification with the geometric loops, the slope, the subdivision and the action dictionary use the hand arguments and the indicated prior results.
