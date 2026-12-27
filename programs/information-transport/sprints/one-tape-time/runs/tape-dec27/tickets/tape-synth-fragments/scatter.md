# A common NO distribution against arbitrary balanced products

SYNTH · online · candidate · Binary logarithms

## Decision

Use the actual increasing-order truth tables of length $`M=2^m`$ and threshold $s=m^2$. Binary AND, binary OR and unary NOT each cost one gate. Inputs, constants, fan-out and the output wire are free. Let $Y$ be the YES set, $`E=\{0,1\}^M\setminus Y`$ the NO set, $`K=|Y|`$ and $`L=s\log s`$.

A draw consists of a subset $S$ of the physical positions and a product $Q$ of two sets of words on $S$ and $`S^c`$, with $`Q\subseteq E`$. For **any** nonempty menu of splits with $`M/3\le|S|\le2M/3`$, in particular every subset of size exactly $M/2$, allow one arbitrary joint law $`\pi`$ on these outcomes. The price satisfies

```math
\Omega(m\log m)\ \le\ -\log\max_\pi\min_{x\in E}\Pr_{(S,Q)\sim\pi}[x\in Q]\ \le\ \tfrac12 L+O(s). \qquad (1)
```

In fact there is **one** distribution $`\mu`$ on genuine NO tables such that $`\mu(Q)\le2^{-\Omega(m\log m)}`$ for every such outcome. Thus superlinear cost in $m$ survives arbitrary fragmentation. The upper bound uses the [single-split sparse cover](../tape-online-sparse/replay.md#sparse-and-common-replies) at `6549f53351c246de754a2a2cc4263d57e279dc9e` and the count below. We do not establish the sharp order.

## Adverse test and repair

In [the half-interval proof](../tape-synth-adaptive/halves.md) at `9342ef8c25173ac93811a923494710f60b69a020` the same $`U=o(M)`$ coordinates vary on every draw. Choose $M/4$ opposite pairs including all the active pairs and assign both ends of each chosen pair to $S$. Give the rest to its complement. With the outside fixed to zero, allow every inside yielding NO. This single safe product contains every NO word of that cube. The failure also applies to the opposite-pair support with the two leading costs fixed. More generally, any cube varying on at most $M/2$ positions admits this attack when arbitrary balanced sets are allowed.

The quantifier we need is different. Randomize the placement **in the hard distribution**. For each fixed split the probability of a poor placement must be small enough to contribute negligibly even if a rectangle captures the entire poor cube. This requires far more than a constant success probability. The split may vary across the products of a cover. We never require a single placement good for every split.

## One placement

Use the dictionary and selection argument of [the fixed-split proof, (3)–(5)](../tape-synth-cover/reject.md#the-dictionary-and-the-rectangle-bound) at `4edf9918ee77be0b0288ed0419c700c711a0c77c`. Change its block length and hit threshold to pay for the random placement. For sufficiently large $m$ put

```math
\begin{aligned}
h&=\lfloor\log s\rfloor,\quad \ell=\lceil\log(h+1)\rceil,\quad
d=h-30\ell,\quad B=\lceil9h/8\rceil,\\[0pt]
R&=2^{h-3\ell},\quad G=\left\lceil\frac{s(h+\ell)}{RB}\right\rceil,
\quad N=RG,\quad U=NB,\quad T=\lceil N/16\rceil,\\[0pt]
A&=2^{\lfloor\log m\rfloor-16},\quad t=AB,\quad
Z=(R/A)G,\quad k=\log(R/A)+\lceil\log G\rceil .
\end{aligned} \qquad (2)
```

Here $A$ divides $R$ eventually. We have $`R=\Theta(s/h^3)`$, $`G=\Theta(h^3)`$, $`s(h+\ell)\le U\lt s(h+\ell)+RB`$, $`RB=O(s/h^2)`$, $`N/s\to8/9`$, $`t=\Theta(m\log m)`$, $`Z=U/t=\Theta(m)`$ and $`Z\le2^k\lt2Z`$.

All indices start at zero. A row is $`(a,b)`$ with $`a\lt A`$, $`b\lt R/A`$. A column is $`(g,j)`$ with $`g\lt G`$, $`j\lt B`$. Each block $`(a,b,g)`$ has $B$ independent positions. Write $`z=(b,g)`$ in $k$ bits by concatenating fixed-width encodings. There are $Z$ valid strings of this form. Independently for each of the $t$ pairs $`(a,j)`$ draw a uniform $m$-bit string $`(y_{aj},w_{aj})`$ with $k$ low bits $`w_{aj}`$. Put the bit for this row and column at the address

```math
x(a,b,g,j)=\bigl(y_{aj},\,z\mathbin{\oplus} w_{aj}\bigr). \qquad (3)
```

Use the law conditioned on all high labels $`y_{aj}`$ being distinct. Its conditioning event has probability at least $`1-\binom{t}{2}2^{k-m}=1-o(1)`$. Distinct high labels separate the slots $`(a,j)`$, and translation separates the valid $z$ within a slot. The $U$ distinct positions are free. Set all other bits to zero. Denote the resulting cube by $C$.

For each **fixed** $z$ before conditioning, the $t$ displayed addresses are independent and uniform over all $M$ positions. The low translations matter. Without them a split reading just one low coordinate would keep each block wholly on one side. The same translations are reused across $z$. We need no independence between those tests.

## A tail bound without summing over the possible splits

Fix $S$ in the stated range. For a block $`(a,b,g)`$ denote by $`u_{a,z}`$ the smaller of its two position counts. For each fixed $z$ choose one target side for each $a$, independently of the random labels. Let $X$ count among the $t$ slots how many land on their target side. Before conditioning these are independent trials with individual probabilities at least $1/3$. Hence

```math
\mathbb E (2/3)^X\le (8/9)^t,\qquad
\Pr[X\le t/4]\le \theta^t,\qquad
\theta=(8/9)(3/2)^{1/4}\lt1 . \qquad (4)
```

The first inequality multiplies $`1-p/3`$ over the trials of probabilities $p$. The second applies Markov's inequality. Indeed $`\theta^4=6144/6561`$. If $`\sum_a u_{a,z}\le t/4`$, one of the $`2^A`$ choices of target sides realizes that small count. Apply the union bound over choices and $z$. Conditioning on distinct high labels now costs at most a factor of two. Since $`A=t/B=o(t)`$, $`\log Z=o(t)`$ and $`Zt=U`$,

```math
\Pr_C\!\left[\sum_{a,z}u_{a,z}\lt U/4\right]
\le 2 Z\,2^A\theta^t = 2^{-\Omega(t)} . \qquad (5)
```

The quantity on the right does not depend on $S$. The event on the left can depend on $S$. Even if the same cube is obtainable in several ways, all statements about blocks are made on the underlying draw of labels.

## The placement fits inside the true circuit threshold

For a fixed placement use one test for each of the $t$ high labels. Direct comparisons of every bit separately in every test could cost too much. Put $`p=\lfloor h/4\rfloor`$, $`q=\lceil(m-k)/p\rceil`$. Split the high input into $q$ chunks of length at most $p$. Build equality to **all** patterns in each chunk for $`O(qp2^p)=O(m^{3/2})`$ gates, including negations. Each required high-label test is now an AND of $q$ available indicators. The cost of combining the tests is bounded by

```math
t(q-1)\le \left(\frac{9}{2\cdot 2^{16}}+o(1)\right)s . \qquad (6)
```

Here $`A\le m/2^{16}`$, $`B/h\to9/8`$ and $`h/p\to4`$. At most one test succeeds. OR the indicators for the validity bit, and OR appropriate subsets to recover the binary bits of $`a,j,w_{aj}`$. XOR with the low input using at most four gates per bit to recover $`z=(b,g)`$. This adds $`O(th)=o(s)`$. Decode equality to every row $`(a,b)`$ and every valid column $`(g,j)`$ at cost $`O(h(R+GB))=o(s)`$. If $g$ is out of range every valid column test is zero. Mask the final output by validity. No other addresses can have nonzero output.

### Paying for the payload

Use one dictionary of at most $`2^d`$ patterns on $B$ bits as in [parent (4)](../tape-synth-cover/reject.md#the-dictionary-and-the-rectangle-bound). On every internal partition of a block with smaller count $u$, a product missing the dictionary has cardinality at most $`8\cdot 2^{B-d+B-u}`$. To recall the existence argument, take $`2^d`$ independent uniform patterns. A larger product is missed with probability at most $`\exp(-8\cdot2^{B-u})`$. Sum over at most $`2^{2^u+2^{B-u}}`$ products per partition and $`2^B`$ partitions. This is less than one eventually.

A hit means that the actual $B$ bits of a block form a dictionary pattern. At each $g$ prepare the indicators on column labels for every dictionary pattern. Also prepare all patterns on an interval of length at most $d$ inside one block, or on a suffix of one block and prefix of any later block of total length at most $d$. These indicators vanish off the specified pieces. OR the requisite column tests, sharing all patterns across the rows. The two libraries cost $`O(G^2 B^3 2^d)=O(s/h^{21})`$ gates.

In a row with $w$ hits use one indicator per hit. Pack the remaining blocks in order into pieces of $d$ bits with a possible shorter tail. Since $`d\lt B`$, a piece meets at most two remaining blocks, including when many hits divide them. This selects at most $`w+\lceil B(G-w)/d\rceil`$ indicators for the row. All choices are wires for the particular payload. OR the indicators in each row, mask by the row and OR the row outputs. On at least $T$ total hits the gates beyond addressing and libraries number at most

```math
\frac{U-T(B-d)}d+3R
=\left(1-\frac1{144}+o(1)\right)s . \qquad (7)
```

Indeed $`U/(sd)\to1`$, $`T/N\to1/16`$ and $`(B-d)/B\to1/9`$. Since $`9/(2\cdot2^{16})\lt1/144`$, (6) and (7) pay for everything at the exact budget $s$. **Every NO table in this cube has fewer than $T$ hits.** This conclusion holds even on a placement poor for the chosen split.

## Bounding one outcome under the common law

Draw the labels conditioned as above, then fill the $U$ bits independently and fairly. For every fixed placement the YES probability is at most

```math
K\,2^{-U}\le 2^{-s\ell+O(s)} . \qquad (8)
```

For the count, prune to gates used at the output and choose one outgoing use per gate other than the output gate. These edges form a rooted ordered tree toward the output. Its shape, pin choices and gate types take $`O(s)`$ bits. At most $`s+1`$ additional pins name inputs, constants or gates numbered in tree order. Summing over possible sizes and including wires gives $`\log K\le(s+1)\log(m+s+2)+O(s)\le L+O(s)`$. Now condition the whole draw on NO to obtain $`\mu`$. This last conditioning costs at most a factor of two. The distribution is specified without a split.

Fix any allowed $`(S,Q)`$. For each placement the intersection of $Q$ with its cube is a product on the surviving coordinates, because the other coordinates are fixed individually. If nonempty, [parent (5)](../tape-synth-cover/reject.md#the-dictionary-and-the-rectangle-bound) and (7) give

```math
\log\frac{|C\cap Q|}{2^U}
\le -\sum_{a,z}u_{a,z}+N\bigl(B-d+3+2\log(B+1)\bigr)+TB . \qquad (9)
```

For clarity, on each side order possible next block symbols by decreasing continuation count $`c_i`$. Offer the top $r$ for some $r$ with $`rc_r\ge \sum_i c_i/(B+1)`$, which exists by the harmonic sum up to $`2^B`$. Take a hit among the offered pairs if possible, then continue in the chosen fibers. Otherwise the dictionary bounds the product of the two offer sizes, and any offered pair works. Each step costs the product of offer sizes times at most $`(B+1)^2`$ in the ratio of current to subsequent product sizes. The final pair is in the product and has fewer than $T$ hits. Use the trivial offer product bound $`2^B`$ on hits, losing at most $B$ extra bits each. This proves (9) with no independence requirement on the two families of fragments within their respective sides.

Outside the event in (5), the right side of (9) divided by $U$ is at most

```math
-1/4+1/9+1/16+o(1)=-11/144+o(1).
```

On the remaining placements use mass at most one. Thus

```math
\mu(Q)\le2\left(2 Z\,2^A\theta^t + 2^{-(11/144-o(1))U}\right)
=2^{-\Omega(m\log m)} . \qquad (10)
```

Finally the minimum hit of any joint law is bounded by its average hit on $`\mu`$, which equals $`\mathbb E_{(S,Q)\sim\pi}\mu(Q)`$. This proves the lower bound in (1) **without a union over the splits**. For the upper bound on any one split let $`v=\lceil\sqrt K\rceil`$. Half the time draw a uniform row of YES degree at least $v$ with all its NO partners, or the empty product if there are no such rows. Otherwise include columns independently at rate $`1/(2v)`$ and all lighter rows with no YES on the drawn columns. There are at most $v$ heavy rows and the target column of a light NO is independent of the fewer than $v$ forbidden ones. Each NO is hit with probability at least $`1/(8v)`$. Apply (8)'s count.
