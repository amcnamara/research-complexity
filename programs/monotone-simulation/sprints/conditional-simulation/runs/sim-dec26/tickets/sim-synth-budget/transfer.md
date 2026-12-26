# Two one-sided layers and the cost of padding

**Conditional implication for BAND.** Fix one target $X$, K3 or native HC, with its original coordinates. On every large allowed length $M$, suppose one positive circuit of size at most $`M^b`$, for fixed integer $`b\ge1`$, accepts all yes words of weight $l$ and rejects all no words of weight $u$, where

```math
\lceil M/3\rceil\le l\le u\le\lfloor2M/3\rfloor,\qquad d(M)=u-l+1 .
```

The two weights can depend on $M$. Even correctness on the other answer at either weight is unnecessary. The result below uses the **span** $d(M)$, which can be much larger than two. It requires positivity of the same output on comparable fillings. Separate positive outputs for the two promises would be vacuous.

## The input needed from the existing projection

Take [LIMIT, (1)–(2)](https://github.com/amcnamara/research-complexity/blob/8ae934dd6fc30795cd5a9b55945c6c917d483e9e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/layers.md) as a posted hand argument. See also [ROOT's one-edge restriction](https://github.com/amcnamara/research-complexity/blob/8fb51528d0eb5aab1b30aa6685c7c63bd931db78/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-restrictions/restrictions.md). For an increasing $n$-input bit $f$ with ordinary size $s$, require available vertex count $`v\ge\max(256,64(4s+2n+4))`$. Here $v$ is the native graph order or the K3 root order. For each input $x$ there are nested fillings $`Y_j(x)`$, for $`0\le j\le F`$, setting a prefix of optional positions high. At fixed $j$ this is a positive projection using constants, wires and one occurrence per input. For some fixed offset $a$,

```math
X_M(Y_j(x))=f(x),\qquad |Y_j(x)|=a+|x|+j,\qquad
a+n\le l,\qquad u\le a+F. \qquad (1)
```

Only the interface (1) is used. The load-bearing fact about the optional positions is that *every* fill preserves the answer. Arbitrary representations of the same weight do not in general form an increasing chain.

**Sandwich.** Let $H$ be the posited output and $`y=|x|`$. Both $`i=l-a-y`$ and $`k=u-a-y`$ lie in $`[0,F]`$. For $`i\le j\le k`$, on a yes input $`H(Y_i(x))=1`$ forces acceptance at $j$. On a no input $`H(Y_k(x))=0`$ forces rejection at $j$. For a desired source interval starting at $z$ of at most $d(M)$ weights take **one** $`j=l-a-z`$. It is legal and lies between the two bounds on every word in that interval. Substitution in $H$ gives an exact common positive circuit of size at most $`M^b`$ there. The proof uses no gates to choose the fill per input. In particular LIMIT's interface also gives this conclusion for widely separated promises, irrespective of gaps in a list of successful layers.

## A common schedule with an explicit degree

Fix a source degree $A$ and an integer $`\rho\gt\max(A,1)`$. At each sufficiently large receiving length $n$ choose

```math
v=n^\rho,\qquad M=\binom{4v+1}2=8v^2+2v,\qquad B=2\rho b+2 .
```

At this same $M$ the K3 root has order $v$, and the native order is $`4v+1`$. Either one suffices for (1) for every $`s\le n^A`$, by the strict inequality on $`\rho`$. The width is common to all these sources. Use [the ordered selector](budgets.md#explicit-upper-charge) on $`K=\lceil n/d(M)\rceil`$ intervals, truncating the last and handling a constant one separately. Total size is at most $`K M^b+O(n^2)\le n^B`$ eventually. At most $`\lceil\log K\rceil`$ NOTs suffice. All the $M$-length choices precede the choice of source, and the certificate wiring can depend on the source and interval. No uniform construction follows.

For either receiving target under its own ordinary-size hypothesis, this gives the same upper on the very lengths in [the lower comparison](schedules.md). Native receivers may charge only $`P=n-\binom{\lceil w/2\rceil}2+1`$ weights at $`n=\binom w2`$. For K3, apply (1) to the $n$-bit function after fixing ignored bits low, ask only for blocks of weights up to $p$, and then fix the corresponding input wires low in each certificate. Compute selectors on the $p$ active coordinates. Thus (2) in [the schedules](schedules.md) applies with either smaller $P$ when desired.

* If $`d(M)\to\infty`$, the full count is $o(n)$ at one degree. This gives a diverging saving from $`\lceil\log n\rceil`$. Width $`o(\log M)`$ along this schedule leaves the selector above $`h(N)`$ by a diverging amount for $`P=\Theta(n)`$.
* If $`d(M)\ge\alpha\log M`$ for a fixed $`\alpha\gt0`$, every fixed margin $t$ can be reached by taking $`\rho`$ large enough. For example $`2\rho\alpha\gt32\cdot2^t`$ suffices eventually even on the full $n$ weights for K3, by the lower extreme in (3) and $`\log M=2\rho\log n+O(1)`$. The resulting $B$ can grow with $t$. At one fixed $`\rho`$ and width only $`O(\log M)`$ this argument cannot reach an unbounded margin.
* If $`d(M)/\log M\to\infty`$ on this schedule, even a fixed $`\rho`$ gives $`K=o(n/\log n)`$. It would reach the fixed-degree exclusion eventually, hence cannot coexist with the specified receiving source and lower witness. In fact the direct smaller-HC test below needs no source hypothesis.

**Sparse successful lengths.** If the premise holds only on an unbounded set of $M$, it may miss the displayed forward schedule. For each successful $M$ take $v$ to be its actual available order. Use $`n=\lfloor v^{1/\rho}\rfloor`$, or the largest triangular number at most this value for a native receiver. This rounds $n$ by a relative $o(1)$, gives $`v\ge n^\rho`$, and retains $`M=O(n^{2\rho})`$. The same degree works. On an unbounded subsequence of distinct receiving lengths, eventual lower witnesses still apply. An independently chosen sparse lower subsequence might miss them. There is no all-length conclusion without further density information.

## What the published degree dependence would force

Assume the deterministic [panel row](schedules.md#which-integer-to-compare), with $`C=2048c_*`$. Suppose a transfer to native HC under its ordinary-size premise gives all large $M$ with $`d(M)\ge\alpha\log M`$. On the high-capacity triangular sequence of (3), (2) needs only $`(3/8+o(1))2^t\log n`$ weights for the trimmed native charge. For each fixed integer $t$ and fixed admissible $`\rho`$ this implies

```math
2\rho\alpha\gt (3/8)2^t
\quad\Longrightarrow\quad 2^t\lt C(2\rho b+3). \qquad (2)
```

Indeed the left side supplies the width infinitely often, and the right side is (1) of [the schedules](schedules.md) at degree $B$. Consequently $`\alpha\le(3/8)Cb`$. Otherwise choose one sufficiently large fixed $t$ and $`\rho=\lfloor(2^t/C-3)/(2b)\rfloor`$. This meets the left side and violates the right. There is no substitution of a growing $t$ into a fixed-degree result. The test gives a constraint on how degree can scale with a proposed logarithmic width. The external Lean statement with unspecified constants alone does not give the displayed numerical coefficient.

## Earlier finite controls on fixed targets

The following narrower tests were developed before the posted general projection was used. They preserve a direct way to falsify an overwide pair with no small-source assumption. They are unnecessary for constructing (1).

* At native order $v$ let $`r=\lfloor v/8\rfloor`$, $`k=\lceil v/2\rceil`$, $`h=\lceil r/2\rceil`$ and $`p=k-h`$ here only. Retain a graph on $r$ vertices, join a clique of $p$ new vertices completely to it, and give the remaining independent vertices arbitrary edges to those new vertices alone. A clique meeting an independent vertex has at most $`p+1\lt k`$ vertices eventually. The threshold thus tests HC on $r$. With $`R=\binom r2`$ free graph bits, the offset $a$ plus $R$ is $`\binom{p+r}2`$. At full optional fill the offset is $`a+F=M-\binom{v-p}2`$. Since both $`p+r`$ and $`v-p`$ are at most $`3v/5`$ for $`v\ge24`$, the inner strip from $`\lceil3M/8\rceil`$ to $`\lfloor5M/8\rfloor`$ has the needed room.
* For K3 at $M$, fix the opposite children. Leave $R=Q$ root bits and use the ignored coordinates for filling. The same inner strip fits since the active support has at most $`3M/16`$ bits. Alternatively retain **all** active bits and move a desired block starting at $z$ to the pair starting at $l$. If $y$ is active weight and $t$ is ignored weight, set the new ignored weight to $`\min(F,\max(0,l+t-z))`$, using ordered positive threshold wires on the ignored bits. On $`z\le y+t\lt z+d`$ the new total lies in the promised span. This costs $`O(M^2)`$ positive gates. A fixed fill alone need not align full weights when $t$ varies.

In the smaller-HC tests $`R=\Theta(M)`$. Hence an inner pair gives $`\lceil R/d\rceil`$ common intervals on HC with total polynomial cost at a fixed degree, with no ordinary source premise. If $S$ is the power-of-two capacity at an excluded nonnegative budget for that degree, the exact consequence is $`Sd\lt R`$. In particular $`d=O_b(\log M)`$ even on subsequences by the external lower row. For the wider thirds strip this conclusion follows as well from (1) by using the simple core with $`r=\lfloor v/16\rfloor`$ in the native construction above, since both vertex fractions then tend to $`17/32\lt1/\sqrt3`$. K3 already has room. This last observation concerns fixed HC subgraphs only.
