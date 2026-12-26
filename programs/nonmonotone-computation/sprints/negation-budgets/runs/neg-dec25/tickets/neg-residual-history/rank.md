# A shortest history rank can require expensive cuts

For the [shared-history test](history.md) there is a difference between strictly counting changes and **computing** thresholds of such a count. Here is an explicit example on either of its scales. Put $`J=\lfloor(\log_2 n)/4\rfloor`$. The following are simultaneous properties of one positive polynomial-size DAG on $`n^2`$ independent bits.

* Its output vector changes at most $`J+1`$ times along any increasing chain. This bound is attained.
* The shortest increasing integer rank strictly separating every comparable change has width $`J+1`$. Every such rank whose cuts each have polynomial-size positive circuits requires width **at least** $`2^J`$. This is attained with shared polynomial size.
* Even with no cost restriction, a rank determined solely by the observed vector requires width $`2^J`$.

One may also obtain $`2^{\Omega(n^2)}`$ distinct histories while adding exactly two to the first two width optima. The proof uses just the [reviewed one-size Hall separation](https://github.com/amcnamara/research-complexity/blob/1f7b76a7351b3f6d2237da83da9786727c558f1d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-hall/review.md), independently of the proposed rectangular estimate for the stage lower bound.

## The measure and a sufficient condition

Take any increasing vector $F$ on a Boolean cube. An integer rank $`r(x)`$ is increasing, with strict inequality on $`x\le y`$ whenever $`F(x)\ne F(y)`$. It may use all raw inputs and vary even on comparable inputs with equal observations. Normalize it to have minimum zero. Its width is its maximum, equivalently its span before normalization. All cut costs count binary AND and OR with free wires and constants. With no cost restriction the minimum width is exactly the chain change count $C$. The lower bound follows by summing strict rises. For the upper bound take the largest number of changes on a chain ending at $x$ and append the larger endpoint of any comparison. This rank may distinguish equal histories.

If a polynomial width rank has polynomial-size positive cuts $`[r\ge i]`$, every message satisfying [condition (2)](history.md#model-and-necessary-answers) can be clipped to each rank. In the copy for rank $i$ replace each nonfinal exit $f$ by

```math
[r\ge i+1]\lor([r\ge i]\land f).
```

Use the modified replies in subsequent blocks of that copy. On rank $i$ they agree with the actual replies by induction. Every nonfinal exit is increasing since equal ranks on comparable points imply equal histories. No additional NOTs are needed inside those copies. One can select the correct inputs for a **single** original final block by balanced bisection on the positive cuts with $`\lceil\log_2(1+\mathrm{width})\rceil`$ more NOTs. At a depth, OR the active flags AND their comparison bits, complement that OR once and split each active flag by the two signs. Pad completed paths with constant tests. For each incoming message take the OR of its copies gated by their rank flags. This recovers the actual message, after which the original last block runs once. All selection wires stay inside that block. This gives polynomial overhead for cheap ranks and charges the last block's original NOTs only once. The local equality argument in [history.md](history.md#the-local-equality-test) avoids this sufficient condition.

## Two positive certificate tests

Use a separate board $X$ of side $`m=\lfloor n^{3/4}\rfloor`$ and put $`u=\lfloor m^{1/16}\rfloor`$, $`B=m^{u/200}`$. For sufficiently large $n$ the referenced Hall theorem rules out a positive circuit of at most $B$ gates which accepts each permutation on $X$ and rejects every $`H(U,V)`$ formed by restricting $u$ rows to $`u-1`$ columns and retaining all other entries. This budget dominates every fixed polynomial in $`nN`$. At $`n=L^{32}`$ we have $`m=L^{24}`$ and $`u=\lfloor L^{3/2}\rfloor`$, so $`\log_2 B`$ dominates $`L=\lfloor\log_2 N\rfloor`$. At $`n=N`$ this follows from $`u\to\infty`$.

Add a fresh board $Y$ and two strings of length $m$ denoted by $`Z=(Z^R,Z^C)`$. Let

```math
\begin{aligned}
a&=[|Y|\ge m+1],\\[0pt]
p&=a\lor[\text{every row and column has a cell with }Y_{il}\land X_{il}],\\[0pt]
q&=[|Z|\ge 2u-1],\\[0pt]
s&=[|Z|\ge 2u]\lor\left(q\land\left(
 [|Z^R|\ge u+1]\lor[|Z^C|\ge u]\lor
 \bigvee_{i,l}\left(Z^R_i\land X_{il}\land [|Z_{\setminus C_l}|\ge 2u-1]\right)
 \right)\right).
\end{aligned}
```

The subscript in the last test omits the column indicator for $l$. All gates are positive and polynomial in $m$ by ordinary threshold tables. If $`p=1,a=0`$, the selected entries of $Y$ are exactly a permutation contained in $X$. Conversely any such certificate works. If $`q=1,s=0`$, the strings select exactly $u$ rows and $`u-1`$ columns. At that weight the omitted-bit threshold detects a column outside the selection. Hence $X$ is contained in the corresponding $`H(U,V)`$, and conversely these sets work on any such subboard. A board containing a permutation cannot be below such a board, by counting its distinct neighbors on the selected rows.

## Recursion and chains

Let $`F_0`$ be the identity on one bit. Concatenate the following two halves to make $`F_{j+1}`$, using one fresh set $`(X,Y,Z)`$ and disjoint raw copies $l$ and $r$ of the inputs to $`F_j`$. Operations on a vector are coordinatewise.

```math
F_{j+1}=\left(
 a\lor(p\land F_j(l)),\quad
 a\land(s\lor(q\land F_j(r)))
\right).                                                          \qquad (7)
```

Each output is a prefix of ones followed by zeros, with length $`2^{j+1}`$ counting all coordinates. Indeed the second half can be nonzero only if the first is all ones. At the two corners all coordinates agree with the corner. Through level $J$ there are $`2^J`$ leaves and $`2^J-1`$ internal nodes. The raw bit count is $`2^J+(2^J-1)(2m^2+2m)=O(n^{7/4})`$, which fits on the original cube for all sufficiently large lengths. The gate count is $`O(2^J\mathrm{poly}(m)+J2^J)`$. These board labels just index disjoint raw bits. No restriction on their joint values is imposed.

Write $`h_j`$ for the maximum number of strict changes along a chain. Each half is initially zero, then may follow a child along a subchain, then is all ones, allowing any piece to be absent. For the first half the child is exposed at $`p=1,a=0`$. For the second it is exposed at $`a=1,q=1,s=0`$. Such a subchain can be extended by the two child corners, so the half changes at most $`h_j`$ times. A half never exposed changes at most once. Both exposures on one chain would place a board containing a permutation before a deficient board, since $a$ increases. This is impossible. Counting a simultaneous change only once gives $`h_{j+1}\le h_j+1`$. Equality follows by holding $X$ and $Y$ at a permutation, $Z$ and $r$ at zero, and running a longest lower child chain from corner to corner. Then set all inputs to one. Extend to a saturated chain if desired. Thus $`h_j=j+1`$.

## Width doubling for every cheap rank

Induct on $j$ to show that **every** rank with each cut of cost at most $B$ for $`F_j`$ has width at least $`2^j`$. This includes circuits sharing gates across cuts if their entire size is at most $B$. The base is one strict rise. For a rank $`R`$ of width $W$ at the parent consider the following fixed section, with only $X$ free.

```math
e(X)=(X,Y=\mathbf 1,Z=\mathbf 0,l=\mathbf 1,r=\mathbf 0).
```

* For any permutation $X$, fix $`Y=X`$ to that constant permutation, $`Z=0,r=0`$ and vary $l$. This embeds $`(F_j(l),0)`$ on a subcube below $`e(X)`$. The restricted rank, shifted by its minimum, inherits the cut bound by fixing inputs and changing the threshold index. Hence $`R(e(X))\ge2^j`$.
* For any $`X=H(U,V)`$, take $Z$ equal to its constant certificate, $`Y=\mathbf 1,l=\mathbf 1`$, and vary $r$. This embeds $`(\mathbf 1,F_j(r))`$ above $`e(X)`$. The same argument gives $`R(e(X))\le W-2^j`$.

If $`W\lt2^{j+1}`$, the single cut $`[R(e(X))\ge 2^j]`$ separates the two Hall layers within budget. Only constants were substituted in that cut. This contradicts the reviewed lower bound and completes the induction. The prefix length itself attains the bound since its cuts are output coordinates. In particular at depth two, already four positive observations of chain count three force a fourth unit of width.

For a rank depending only on the vector, even unrestricted cuts cannot help. Every pair of consecutive prefix lengths lifts to some comparable pair by the same two embeddings and induction, using separate inputs for different pairs. The common prefix length at the junction is $`2^j`$. A function of the observation must give this prefix the same rank on the two embeddings. Summing the consecutive inequalities gives the bound. This also explains why blindly ordering the image overcounts changes on a single input chain.

## Exponentially many histories

On the remaining $`M=\Theta(n^2)`$ bits $z$ put $`w=\lfloor M/2\rfloor`$ and append the vector

```math
A_i(z)=[|z|\ge w+1]\lor([|z|\ge w]\land z_i).
```

Its values on the middle layer are all distinct, giving at least $`2^M/(M+1)`$ images. Its chain count is two, with a cheap rank given by the sum of its two weight thresholds. Counts add for independent products by running the chains successively. The sum of this rank and the prefix length has cheap cuts by enumerating the three possible splits. Conversely fix $z$ at a middle word. Restriction forces span $`2^J`$ there, and the two comparisons to the global corners cost one more strict rise at each end. Thus the exact unrestricted and cheap widths become $`J+3`$ and $`2^J+2`$ respectively.

This separates the logarithm of the shortest width from the logarithm of the cheapest realizable width even in order of growth. In particular a proof which first computes one scalar rank with positive thresholds can lose the entire logarithmic stage obstruction on a history with only logarithmically many changes.

## Ordinary computation of an optimum rank

Even for the shortest width, the bottleneck here is specific to **positive** cuts. There is a polynomial-size ordinary computation of a shortest rank. Start with the input bit at depth zero. Suppose the child rank $R$ has width $`h=j+1`$, attaining zero and $h$ at its two corners. Let $`d(X)`$ be ordinary perfect matching on the switch board. At the parent use

```math
\begin{array}{c|c}
\text{condition}&\text{rank}\\[0pt]
\hline
a=0,\ p=0&0\\[0pt]
a=0,\ p=1&R(l)\\[0pt]
a=1,\ s=0,\ q=0&1+(h-1)d(X)\\[0pt]
a=1,\ s=0,\ q=1&1+R(r)\\[0pt]
a=1,\ s=1&1+h
\end{array}
```

The five rows can only be traversed in order along an increasing chain. In the second row $`d(X)=1`$ and in the fourth $`d(X)=0`$. Thus going from the second to the third yields $h$ in the third, going from the third to the fourth starts with one in the third, and the second cannot reach the fourth. Within the third row the word is fixed and the rank increases weakly. For any child, rank zero forces the zero word and rank $h$ forces the full word by comparison to its two corners. Hence the second row can enter the third without a rank rise only at its full word. The third can similarly enter the fourth at equality only with zero upper word. Comparisons involving the first and last rows satisfy the same endpoint check. Within either exposure use induction. The resulting rank has width $`h+1`$, increases and separates all comparable changes. Each internal node uses polynomial work including one ordinary matching circuit. This construction also gives ordinary polynomial cost for all cuts together.
