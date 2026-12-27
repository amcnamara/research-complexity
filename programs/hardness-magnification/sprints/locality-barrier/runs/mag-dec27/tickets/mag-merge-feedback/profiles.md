# How much can one transcript hide?

MERGE · Hand proof for individual recorded transcripts in [the exact model](answer.md). Here $q$ constrains the **one trace under test**. Other traces need not have a large outside cylinder. Requiring all traces to have one has the exact obstruction in [the global result](answer.md).

Let $`A_j`$ be the number of block patterns of weight at most $j$, and put
```math
A=A_t,\quad H=\log A,\quad K=\log|Y|,\quad
\ell=\log s,\quad L=s\ell,\quad \Delta=s\log\ell .
```
In both regimes $`d=\log B`$, $`H=td+O(t\log(t+1))`$, by the product bound on $`\binom Bt`$ and the elementary upper bound $`A\le(t+1)B^t`$. The same error estimate works for every $`j\le t`$ with $`H,t d`$ replaced by $`\log A_j,jd`$. Also $`K\le L+O(s)`$ by [the pin count](answer.md#reaching-exactly-the-threshold).

Let $`Q_+(r)`$ be the least number of outside bits one needs to prescribe to have a cylinder inside the outside cell of **some accepting trace** containing at least $r$ distinct block patterns of weight at most $t$. Define $`Q_-(r)`$ likewise for a rejecting trace. These minima range over all exact deterministic protocols with the answer recorded. Every monochromatic rectangle can occur in such a protocol. The parties first test membership in the two sides and, if needed, fall back to sending the row and deciding exactly. Postprocessing size is unrestricted in these definitions.

**Two thresholds.** Uniformly for all integers $`1\le r\le A`$ and every prefix, the candidate bounds are
```math
\begin{aligned}
m-L+\log r-O(s)&\le Q_+(r)\le m-L+\log r+O(\Delta),\\[0pt]
L-\log(A-r+1)-O(\Delta)&\le Q_-(r)\le L-\log(A-r+1)+O(s).
\end{aligned}\qquad (2)
```
Thus a collision on two sparse rows first becomes possible on a **rejecting** trace at
```math
Q_-(2)=\begin{cases}(31/32)L+O(\Delta) & h=\lfloor n/2\rfloor,\\[0pt] L+O(\Delta) & B=\Theta(n^4\log n).\end{cases}
```
Indeed $`t=\lfloor n\log n/8\rfloor`$ gives $`td=L/32+O(n\log n)`$ in the first case and $`td=O(n\log^2 n)`$ in the second. An accepting collision needs $`m-L+O(\Delta)`$ prescribed bits. A rejecting cylinder excluding even the zero row along with every other sparse row needs $`L+O(\Delta)`$ bits. The error does not resolve the smaller block's $`O(n\log^2 n)`$ contribution. At sufficiently small $q$, a recorded trace with such a cylinder cannot contain **even one** sparse row.

## Counting in both directions

An accepting rectangle has at least $`r2^{m-q}`$ positive words if its outside cell contains a cylinder fixing $q$ raw bits. This proves the lower bound on $`Q_+`$.

Conversely fix **any** $q$ outside positions. Among their $`2^q`$ labelings one agrees with at most $`|Y|2^{-q}`$ positive words, hence at most that many extendible block patterns. Choose the least integer $q$ with $`2^q(A-r+1)\gt |Y|`$. The chosen labeling is incompatible with at least $r$ sparse patterns, giving the upper bound on $`Q_-`$. Here $`A\le |Y|`$ by sparse synthesis. The plus one and strict inequality handle equality ties. For $`r=A`$ this gives a genuinely unextendible partial assignment using $`\lfloor K\rfloor+1`$ outside bits. For $`r=2`$ one needs only a prescription incompatible with two local patterns. There is no need to exclude every positive word.

## The paid extension estimate

There is an absolute constant $c$ with the following two properties for $`0\le j\le t`$ and $`0\le v\le L`$ satisfying
```math
\log A_j+v\le L-c\Delta .\qquad (3)
```

1. Every pattern of weight at most $j$ on the whole block extends together with **any** assignment on **any** $v$ outside positions.
2. There is a fixed set of $v$ outside positions on which the same arbitrary values can be prescribed with **zero at every other outside position**, for every such local pattern.

The first is a partial function bound. The second is a simultaneous product of a sparse ball and a full subcube. We give the gate details to track the leading constant.

### A multi-output table

Put $`u=\lfloor\ell-6\log\ell\rfloor`$, $`R=2^{\lceil3\log\ell\rceil}`$. For $M$ a positive multiple of $R$ with $`M=O(s/\ell^5)`$, store $M$ rows of $g$ bits, $`Mg=O(L)`$. A binary row address selects all $g$ bits for at most
```math
Mg/u+O(s/\ell)\qquad (4)
```
gates. The address is a high field for $`M/R`$ choices and a low one for $R$ choices. Unused high addresses give zero. Make the two sets of equality indicators in $`O((M/R+R)\ell)`$ gates including negations. Partition low indicators into groups of at most $u$. Form all subset ORs in each group by one additional OR per nonempty subset with a common empty zero, at cost at most $`\lceil R/u\rceil 2^u+1`$. For each high address and each output bit, OR the desired subsets, mask by that high indicator and then OR over high addresses. The remaining count is bounded by
```math
g(M/R)(\lceil R/u\rceil+1)\le Mg/u+2Mg/R.
```
All terms other than $`Mg/u`$ sum to $`O(s/\ell)`$. This is the shared storage calculation of [the earlier MERGE proof](https://github.com/amcnamara/research-complexity/blob/9556fa27c22bbd34ba6f0ed909e70d0e94fcf758/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge/common.md#a-linear-family-inside-the-yes-set). One table lookup reads all outputs simultaneously.

### The entire sparse block

For $j$ or fewer specified suffixes, a linear map to $`b=\lceil2\log L\rceil+1`$ bits is injective on them for some choice of its binary coefficients. Each nonzero pairwise difference has collision probability $`2^{-b}`$, so a union bound suffices. Use $`O(nb)`$ gates by four gates per XOR. Test equality to each specified compressed name. Assign those names distinct row indices from zero up and form their binary index by ORs of the equality flags. This takes $`O((j+1)\ell)`$ gates.

Now store the **original** suffixes as rows of length $d$ in (4), padding the row count up to a multiple of $R$. For nonempty support, test that the name was present and the entire suffix equals the selected row. No unlisted suffix can pass, even if it has a listed compressed name. Use a constant for empty support. Padding adds fewer than $`Rd`$ bits. Since $`j=O(n\ell)`$, the whole cost including the final comparison is
```math
jd/u+O(s/\ell).
```
Testing every listed point separately by chunk minterms would give a worse leading constant here.

### Arbitrary outside prescriptions

We show the cost $`v/u+O(s/\ell)`$ for a partial function at any $v$ distinct outside positions. The zero case is immediate. Compress the points injectively to $b$ bits as above. Correctness outside these compressed names will not be required. Take
```math
M=2^{\lfloor\log(s/\ell^5)\rfloor},\qquad g=\lceil v/M\rceil,\qquad
P=2^{\lceil 2\log g\rceil}.
```
Thus $`g=O(\ell^6)`$, $`v\le Mg\lt v+M`$, and $R$ divides $M$ eventually.

Choose independent binary affine maps to bucket addresses $`[M]`$ and secondary addresses $`[P]`$. Each map is pairwise independent on distinct points. Assign to each secondary address an independent uniform binary row of length $g$ in a common table $V$. For each bucket $i$ we will store a $g$-bit vector $`Z_i`$. A point with addresses $i,a$ gets the provisional label $`V_a\cdot Z_i`$ over the binary field.

* A bucket load $J$ has mean $`v/M\le g`$ and variance at most $g$. Keep up to $g$ points, discarding an expected $`\mathbb E(J-g)_+\le\sqrt g`$ per bucket.
* Conditional on the bucket map, keep one per secondary address within that bucket. At most $`\binom g2/P\le1/2`$ further points are discarded in expectation.
* The remaining $`j'\le g`$ rows of $V$ in a bucket are independent uniform draws. Their expected left-kernel size is $`1+(2^{j'}-1)2^{-g}\le2`$, by counting linear combinations. The expected nullity is therefore at most one. Keep a row basis. The linear equations for its prescribed labels now admit a choice of $`Z_i`$.

Independence between buckets in the last two estimates is unnecessary. Summing expectations gives some choice with at most $`M(\sqrt g+2)=O(s/\ell^2)`$ discarded points in all. Use a point test on the $b$ compressed bits for each discarded position that is wrong. OR these tests and XOR their result into the provisional label. This costs $`O(s/\ell)`$. The affine maps and the small table $V$ cost $`O(n\ell+\mathrm{poly}(\ell))`$ gates. The large table of $`Z_i`$ costs (4). All choices are made when constructing the inner witness. This proves the required bound including every correction.

### Free outside coordinates with all other outside labels zero

For the second property of (3) use the same $M,g$ for $`v\ge1`$. Choose a subcube outside the block by fixing the first prefix bit oppositely, leaving $`\log M+\lceil\log g\rceil`$ free coordinates and setting the rest to zero. Use these as a bucket address and a bit index. Pick the first $v$ valid pairs in a fixed order. Table (4) stores their labels with zeros at every other pair. A selector and range test output zero for unused bit indices, and a guard enforces the chosen subcube. This costs $`v/u+O(s/\ell)`$ including the $`O(n+g\ell)`$ additional gates. When $`g=1`$, no bit index is needed.

Finally choose between the sparse and outside functions by the prefix equality, at cost $`O(n)`$. In both constructions the total is at most
```math
\frac{jd+v}{u}+O(s/\ell)
\le \frac{\log A_j+v}{u}+O(s/\ell).
```
Here $`t\log(t+1)=o(s)`$. Since $`u\ge\ell-6\log\ell-1`$, (3) suffices for an absolute $c$ and all large $n$. This concludes the charged estimate.

## Obtaining the other two bounds

For each $`1\le z\le A`$, let $j$ be least with $`A_j\ge z`$. Then $`\log A_j\le\log z+d+1`$, since $`A_0=1`$ and each increase multiplies the count by at most $`1+B`$.

* Set $`z=r`$ and $`v=\lfloor L-c\Delta-\log A_j\rfloor`$, positive eventually even at $`j=t`$. The second property of (3) gives an accepting rectangle with at least $r$ sparse rows and $v$ free outside positions. It fixes $`m-v`$ bits, proving the upper bound on $`Q_+`$.
* Set $`z=A-r+1`$. If $`q\le L-c\Delta-\log A_j`$, the first property of (3) yields at least $z$ distinct sparse rows each with a positive completion **somewhere in the cylinder**, possibly a different completion for every row. None of these rows can occur in a rejecting rectangle containing that cylinder on the outside. Fewer than $r$ eligible rows remain. This proves the lower bound on $`Q_-`$.

The same conclusion holds if identification means that a sparse row must be unique even among nonsparse alternatives, to the stated precision at first failure. Below the lower bound for $`Q_-(1)`$ no sparse row can appear on a rejecting trace. On an accepting trace even a single row requires $`q\ge m-K`$. The upper examples for two sparse rows already violate the stronger identification condition.

## If the condition covers only traces meeting a sparse row

A third quantifier gives an intermediate statement. Suppose every recorded trace reached with a sparse row must pass the cylinder test. Each of the $A$ rows has a positive completion with zero outside. Counting at least $`2^{m-q}`$ positive words for **each distinct row** forces
```math
q\ge m-K+H.
```
This does not require those rows to share a transcript.

Conversely let $`v=\lfloor L-H-c\Delta\rfloor-1`$. The second property in (3) on $`v+1`$ positions gives two disjoint outside cylinders $`V_0,V_1`$ of dimension $v$, both accepted with every sparse row. Split on one of the free bits. Use also two disjoint globally unextendible cylinders $`J_0,J_1`$ by taking two impossible labelings on the same $`\lfloor K\rfloor+2`$ outside bits. Each is disjoint from both positive cylinders.

The block party first announces whether its row is sparse. For a nonsparse row send it and decide as usual. For a sparse row, the outside party ends the protocol with acceptance on $`V_0`$ and rejection on $`J_0`$. Otherwise request the row and answer exactly. For each such remaining sparse row the outside acceptance cell contains $`V_1`$ and the rejection cell contains $`J_1`$. All required cells qualify at $`q=m-v=m-L+H+O(\Delta)`$. All sparse rows collide on a common accepting trace and also on a common rejecting trace. This proves sharpness to the stated error even under this changed global condition.

## Small controls

Run `python3 -B profiles.py` here. [The finite controls](profiles.py) test 12,288 relation and list-size combinations, with 411 equality cases in which weakening the strict pigeonhole inequality would fail. They check 40,256 sparse address lookups, including 9,216 aliases rejected by comparing the original suffix, and 70,514 secondary row matrices. At $`\ell=4096,8192,16384`$ both parameter regimes pass the integer cost estimates with $`v=L-td-10s\log\ell`$ and explicit numerical allowances for the lower-order gates. These are samples of the estimates, not netlists or a claim about the onset of (2).

## Prior comparison

The two storage tasks are classical. See [CSLib Frontier on Lupanov and Sholomov](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Boolean/SparseSynthesis.html) and [the charged arbitrary-support partial bound after Andreev](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Boolean/PartialSynthesis.html). The latter states the leading partial-function cost with a fixed relative tolerance and additive linear term. The direct estimates here give the error used in (2) and combine exact sparse storage with outside prescriptions. No external sharp synthesis theorem is required. The claimed contribution for review is the pair of transcript thresholds, independently of any question of priority for synthesis.
