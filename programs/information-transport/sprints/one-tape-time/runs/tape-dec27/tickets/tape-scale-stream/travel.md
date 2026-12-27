# Charging work-head moves on a free final quarter

Use the [exact model and identity (2)](cut.md). **Result.** Let $`M\le N^{O(1)}`$. If $`\log |F(A)|=o(S\log S)`$, then for every fixed $`0\lt\varepsilon\lt1`$ and all sufficiently large $`n`$, there is a **single YES run** with both

```math
\begin{aligned}
|P_f\cap R_f|\log a &\ge (1-\varepsilon)S\log S,\\[0pt]
\text{work-head moves from the three-quarter cut to halt}
 &\ge c_\varepsilon NS .
\end{aligned} \qquad (4)
```

Here $`c_\varepsilon\gt0`$ can depend also on the exponent, machine and polynomial stretch bound. A move means unit displacement, including returns. Neither stationary delays nor free precomputation before the last quarter buy relief. The two conclusions can involve the same cells and moves. We never sum them.

The argument combines three ideas from prior work. [Li's materializer theorem](https://rstation.ai/problems/p_vs_np/papers/2/v3) uses one monitor per possible output. [Khanukov's adaptive splicing](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/paper.tex#L59-L124) uses local records and [aligned rows](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/paper.tex#L182-L210). [Thistlethwaite's polynomial source](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex#L215-L243) supports many jointly uniform rows. The point of grouping **whole** local histories below is to pay a large probability slack very few times. The bound then survives a union over exponentially many monitored outputs. Using ordered excursions without times makes the cost depend on moves alone.

## Source parameters and gate cost

Fix $`0\lt\delta\le1/3`$ and let $`U=\lfloor\delta S\rfloor`$. For every $`f\in I`$ keep the prefix $`fff`$ fixed. Independently of the machine choose the following distribution for the remaining $`L=N/4`$ bits $`z`$. It is supported on $`Y_{n-2}(U)`$ and is exactly uniform on any fixed set of at most $`J_0=\Theta_{\mu,\delta}(S)`$ rows of $`b=2^{\lceil\log n\rceil}`$ bits each. Here $`b`$ divides $`L`$ eventually. Uniformity concerns the original distribution, with seed multiplicities.

For clarity here is the circuit argument, adapted to a power of two row width and the budget $`U`$. Take $`t=\lfloor\sqrt{\mu U/2^{18}}\rfloor`$, $`J_0=t^2`$. Over the field of $`2^b`$ elements in a fixed binary basis, evaluate a polynomial with $`J_0`$ independent uniform coefficients of indices zero through $`J_0-1`$ at each row index, viewed as a distinct field element. Use the coordinates as the row bits. Interpolation gives surjectivity onto any prescribed list of at most $`J_0`$ row values. The map is linear, so all fibers are equally large.

Use as an external theorem [Ballet et al., v2, Corollary 8.10](https://arxiv.org/pdf/1906.07456v2#page=31), the upper limit $`M_2\le7`$ for bilinear complexity divided by extension degree. We need only that for all sufficiently large $`b`$, field multiplication admits an expansion

```math
uv=\sum_{\ell=1}^{R} w_\ell\lambda_\ell(u)\eta_\ell(v),
\qquad R\le 8b ,
```

with binary linear forms and fixed field vectors. No assumption on small degrees or cost of finding the forms is needed for circuit existence. For each fixed coefficient tuple write

```math
P(x)=\sum_{i\lt t}(x^t)^i\sum_{j\lt t}a_{it+j}x^j.
```

The high address bits give the row argument $`x`$ by wires and zeros. Compute powers through $`t`$ in $`O(tb^2)`$ gates, using the expansion with each XOR at most four gates. For each $`\ell`$ compute the $`t`$ bits $`\eta_\ell(x^j)`$ and multiply this vector by the fixed binary matrix with entries $`\lambda_\ell(a_{it+j})`$. Split the columns into consecutive groups of width at most $`d=\lfloor(\log t)/2\rfloor`$. Prepare all subset XORs per group, each from one earlier subset and one bit. Each output row needs one selected wire per group combined by XOR. The matrix work over all forms is at most

```math
4R\lceil t/d\rceil(2^d+t)\le128bt^2/d .
```

Computing the input forms, recombining the resulting bits against $`w_\ell`$, outer Horner evaluation and choosing the lane by the low address bits cost $`O(tb^2+b^2)`$ more. Since $`d/n\to\mu/4`$ and $`b\le2n`$, eventually $`b/d\le16/\mu`$. Thus the displayed cost is at most $`U/128`$ and the other costs are $`o(U)`$. This gives the required source inside the exact integer budget.

There is also an elementary fallback. Using packed coefficient groups with schoolbook field multiplication, **without** the rank theorem, one may take $`J_0=\Theta_\mu(U/n)`$. For example use [Khanukov's packed source](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/paper.tex#L213-L241) directly at arity $`n-2`$ with its row width $`2^{\lfloor\log(n-2)\rfloor}`$, $`r=\lfloor U/(64(n-2)^2)\rfloor`$ and $`J_0=r\lfloor\log r\rfloor`$. That substitution below gives $`\Omega(NS/n)`$ moves for $`\log |F(A)|=o(S)`$. This already covers every fixed power gap in the thresholds.

## A finite bound for one possible final word

Fix $`f`$ and one word $`y\in F(A)`$. The machine enters the final quarter from a common configuration, however much tape or time it used earlier. Equivalently start it there with its actual state, head and **arbitrary fixed initial tape**. Test output equality to $`y`$ in the finite control by counting bits emitted and discarding a path on the first mismatch or overflow. The already emitted part must match. Accept only on completion with the correct count and scan the rest of the input in a stationary-work final mode if needed. There are at most $`Q=(q+3)(M+2)`$ states. This is an individual nonuniform test in the proof. It costs no extra work moves and does not change the physical machine. Every accepted tail $`z`$ satisfies $`fffz\in A`$.

The following argument works for any local transition relation in these parameters with the same initial configuration and all-time soundness on this slice. In particular we make no upper bound assumption on the number of steps. Let $`D\le N^2`$ be an integer movement budget and choose integers

```math
1\le k\le J_0 b/4,\qquad 1\le W\le k,\qquad
g=\lceil\log a\rceil,\qquad
F_0=128(n+1+\lceil\log(Q+1)\rceil).
```

Use $`k\le L`$, $`b\le 2n`$ and sufficiently large $`n`$. If a nonnegative integer $`d_0`$ satisfies

```math
\log |A|+F_0(1+D/W+L/k)+2gWL/k+(1+L/k)d_0\lt L,\qquad (5)
```

then the probability of **any** finite accepting path of at most $`D`$ work moves under the original tail law is at most $`2^{-d_0}`$.

### Decompose a path

For every successful seed choose one such path. Center the work coordinates at the common initial head. Partition the tape into consecutive slabs of width $`W`$, clipping at a possible wall. Of the $`W`$ shifts choose one giving at most $`D/W`$ crossings on this path, since each actual move crosses for exactly one shift. The shift can vary among donors.

Assign each step to the slab of its **old** work cell. In each slab order all its steps by occurrence, keeping consecutive groups separated just after each $`k`$-th local input consumption. Consumption means advancing from a bit, excluding marker steps. Call one such group a piece. A piece can span many excursions into the slab. A stationary step that neither consumes nor moves is also assigned. There are at most $`L/k`$ divisions into successive pieces of the same slab. A visit below means a maximal consecutive string of steps in the same piece, split even on an internal division with no movement.

The visits partition the steps. Their number is at most $`1+D/W+L/k`$, by counting boundaries. For each pair of successive pieces of a slab take the slab contents immediately after the earlier piece ends. No intervening step writes there before the next piece begins. Use the snapshot on **both** pieces. At most $`2L/k`$ copies are used. No snapshot is needed for the start of the slab or its final contents.

**Grouping step.** Order whole pieces by first occurrence, then accumulate them into packets until each reaches at least $`k`$ consumptions, closing it before starting the next packet. Keep any remainder, even if it consists only of stalls. Each packet owns at most $`2k`$ consumed positions and the packet count is at most $`1+L/k`$. In particular a single short excursion, or a long sequence of distinct lightly visited slabs, does not force a separate probability charge per slab. Keep the ordering of all visits in each packet.

### What a record fixes

Use a common prefix-free encoding for a single packet. For each of its visits record

* the shift, slab index and local piece number,
* the state, relative work head, input cursor and current input symbol at entry and immediately after exit,
* whether an incoming or outgoing piece snapshot belongs at this visit and, if so, its contents,
* a final-visit flag ending the record.

An incoming snapshot is attached to the first visit of its piece and an outgoing one to the last. The absence of the incoming snapshot on the first visit specifies the first piece in that slab. Include zero padding for clipped cells. Centering at the common head bounds the head coordinates by $`N^2`$ regardless of preprocessing. Signed slab indices have magnitude at most $`N^2+1`$, local piece numbers at most $`L+1`$ and the shift at most $`W-1`$. Thus the fixed fields fit easily in $`F_0`$ bits per visit, for example with at most twenty fields of width $`2n+4+\lceil\log(Q+1)\rceil`$. Pad these fixed fields. Flags determine exactly how many blocks of $`gW`$ bits follow and when to stop. The records are nonempty and prefix-free even though packet counts and lengths vary. There are **no step times**.

For packet record $`p`$ let $`v_p`$ count visits, $`s_p`$ snapshot copies and $`\ell_p=F_0 v_p+gW s_p`$ its bit length. The input positions $`J_p`$ it consumes are fixed. For each visit they are the half-open interval from the entry cursor to the exit cursor. Let $`T_p`$ be the set of **distinct** bit tuples on $`J_p`$ among all chosen paths having this packet record. This definition allows other packets and global schedules to differ.

### Why independent replacements work

Fix a reference path and choose any tuple from $`T_p`$ for every packet occurrence. For each such choice take a realizing donor with that same packet record. Assemble a tail from the chosen tuples. Their positions partition the input because the reference consumes it all. Execute the reference's list of visits in order, replacing each by the corresponding donor visit of its packet, with that donor's own duration.

1. The public state, work position and cursor at a boundary agree with the reference on both sides. The output comparison and its index are part of the state. No external clock is used.
2. A slab starts with the common contents. Its first piece therefore starts correctly in the replacement. Between successive visits of one piece no other visit uses that slab, in either the reference or the donor. The replacement stays with this donor for the entire piece. At piece changes the two snapshots are the reference contents. Induction in slab order gives every visit the donor's correct work symbols, including for pieces spread over disconnected time intervals.
3. Within a visit every observed bit strictly before the exit cursor belongs to its tuple. The bit at the exit cursor may have been inspected many times without consumption. If it is still a bit, the subsequent visit that consumes it starts at that cursor, potentially after many empty visits. Its entry symbol is recorded, hence agrees with the reference and with the earlier exit symbol. At the end the permanent marker suffices. This proves input consistency even across stalls. Distinct visit durations cause no mismatch.

All replacements give legal accepting paths. The hybrid might take longer or make more moves than the original budget. We use full soundness here. Different tuple selections yield different tails. Consequently for **this one reference**,

```math
\prod_{p}|T_p|\le |\{z:fffz\in A\}|\le |A| . \qquad (6)
```

The product ranges over packet occurrences. This bound relies on no statistical independence between packets of the original law.

### Probability of a deficient record

Call a realized record deficient if

```math
|T_p|\lt 2^{|J_p|-\ell_p-d_0}.
```

Such a record has $`\ell_p\lt |J_p|`$, since $`|T_p|\ge1`$. Each cursor interval meets at most its length divided by $`b`$ plus two rows. Thus the number of rows meeting its projection is at most

```math
|J_p|/b+2v_p\le 2|J_p|/b\le4k/b\le J_0 ,
```

using $`F_0\ge2b`$. For this **fixed** projection the original seed law assigns mass $`2^{-|J_p|}`$ to any tuple. Occurrence of the deficient record implies the tuple lies in $`T_p`$, so its probability is below $`2^{-\ell_p-d_0}`$. Summing over distinct deficient records by prefix-freeness gives probability at most $`2^{-d_0}`$. Neither conditioning on acceptance nor conditioning on a chosen global partition would justify the uniformity statement.

If successful mass exceeded that probability there would be a successful path with no deficient packet. For it, (6) and the bounds on total fields give

```math
\log |A|\ge \sum_p\log|T_p|
\ge L-F_0(1+D/W+L/k)-2gWL/k-(1+L/k)d_0 .
```

This contradicts (5), finishing the finite bound.

## Output diversity versus displacement

Let $`K_f`$ count distinct complete output words on these donors with prefix $`fff`$, and let $`h_f=\log K_f`$. It suffices to use the actual support of the tail law. If $`e'_f`$ bits had already been emitted before the last quarter, then

```math
h_f\le\min\{h,M-e'_f\} .
```

Under (5), a union over the $`K_f`$ separate tests gives

```math
\Pr_z[\text{at most }D\text{ moves on the last quarter of }fffz]
\ \le\ K_f\,2^{-d_0}. \qquad (7)
```

One transducer is fixed first. No single machine stores this list. In particular if all those inputs make at most $`D`$ moves, (5) must fail at $`d_0=\lfloor h_f\rfloor+1`$. Hence a necessary finite tradeoff is

```math
L\le \log |A|+F_0(1+D/W+L/k)+2gWL/k
 +(1+L/k)(\lfloor h_f\rfloor+1). \qquad (8)
```

Take

```math
k=\lfloor J_0b/4\rfloor,\quad
W=\lfloor k/(16g)\rfloor,\quad
D=\lfloor LW/(8F_0)\rfloor,\quad d_0=\lfloor k/16\rfloor .
```

For polynomial $`M`$ and fixed alphabet and control we have $`F_0=\Theta(n)`$, $`k=\Theta_{\mu,\delta}(Sn)=o(L)`$, $`D=\Theta(NS)\le N^2`$ eventually and $`d_0=\Theta(Sn)`$. The four terms in (5) are bounded respectively by $`o(L)`$, $`L/8+o(L)`$, $`L/8`$ and $`L/16+o(L)`$. Thus (7) applies. Unless the image on **each** such fixed prefix has at least $`2^{d_0}`$ words, some tail requires more than $`D`$ moves. Even a fast transfer with a very large total image would have to leave at least $`d_0`$ output bits for the last quarter on every one of these prefixes.

Under $`h=o(S\log S)`$, for each row all but a $`2^{-\Omega(Sn)}`$ fraction of the original seeds require more than $`D`$ moves. Select one such tail per row. Apply [the middle-cut count (3)](cut.md) to these choices, taking $`\delta=\varepsilon/4`$. If every intersection were shorter in bits than $`(1-\varepsilon)S\log S`$, the log row count would be at most $`h+(1-\varepsilon)S\log S+O(n)`$. But (2) gives at least $`(1-\varepsilon/2)S\log S-O_\mu(S\log n)`$. This proves (4) with a common run. The slow tail selection can depend on the row and the machine.

The only resource used in (7) is actual motion from the three-quarter cut through the end of output. Even when no bits are emitted during input, the test follows the run through halt. The slack $`d_0`$ is of order $`Sn`$ because an entire packet can own that many bits. Charging this slack separately to each of $`1+D/W+L/k`$ visits would make (5) fail at the stated movement budget.
