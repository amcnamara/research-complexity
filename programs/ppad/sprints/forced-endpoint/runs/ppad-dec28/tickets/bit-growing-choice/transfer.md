# Choosing one endpoint with a growing cap

**Sharing, candidate.** For every fixed locality $K\ge2$ and nondecreasing positive cap $r(m)=O(\log(m+1))$, the following unrestricted nonuniform size hypotheses are equivalent.

1. There are polynomial-size colour circuits on all source-valid prints with at most $r(m)$ other endpoints of one colour.
2. There are polynomial-size joint circuits choosing one genuine nonsource endpoint on **all** source-valid prints with at most $r(m)$ other endpoints, including mixed colours.

This covers all smaller odd counts simultaneously. Neither the actual count nor an endpoint is supplied. Each use of a colour circuit is correct only on its own unanimous promise. Even different legal replies for repeated tests would suffice. The implication to joint choice permits arbitrary gate reuse and complete circuit redesign. It places no lower bound on either optimum by itself.

There is a two-parameter statement independent of monotonicity. It isolates the cap issue for irregular schedules. The logarithmic regime is sharp in order for the restricted method using only Boolean labels of endpoints and polynomially many word tests. There is a separate obstruction to extending that conclusion to unrestricted circuits.

## Domains, prices and the width change

Use [the control](../../../../../../CONTROL.md) at `d9029b517012f07393cfdd16d98b12d1b914647b`. Put $s=0^m$. Require $P(s)=s$, $S(s)\ne s$ and $P(S(s))=s$. A mutual edge $u\to v$ has $S(u)=v$ and $P(v)=u$. Write $E$ for the vertices $x\ne s$ with exactly one of $P(S(x))=x$ and $S(P(x))=x$. No path bound or exclusion of cycles is used. Total indegree equals total outdegree. Since each direction is unique when present, sources and sinks are equinumerous. Thus $`t=|E|`$ is positive and odd. Colour is the first vertex bit.

With $`K`$ fixed, print the [entire description](../bit-three-prefixes/three.md#prices), with $w=\lceil\log_2(m+1)\rceil$ bits per one-based name and zero padding. Its length is

```math
N_K(m)=m+1+2m\left(\lceil\log_2(K+1)\rceil+Kw+2^K\right).
```

Let $F_K(m,R)$ be the minimum gate count for colour on the common-colour rows with $1\le t\le R$. Let $W_K(m,R)$ be the minimum for all $m$ output bits of a single member of $E$ whenever $1\le t\le R$. Take $R\ge1$ an integer, truncating to the largest available odd count when helpful. Use binary AND and OR, unary NOT, free input wires, constants, wiring and fan-out. Every physical gate in a DAG counts once. Each optimum gets its own choice and completion. Existence of these circuits does not require deciding membership in the promise.

For $m\ge2$ there are polynomial bounds on $M_0$ in $m,R$ and a number $Q$ such that for **every** $M\ge M_0$ and $R'\ge R$,

```math
\begin{aligned}
F_K(m,R)&\le W_K(m,R),\\[0pt]
W_K(m,R)&\le Q F_2(M,R')+
  \big(N_K(m)+N_2(M)+2^R\big)^{O_K(1)},\\[0pt]
Q&\le O\left(m^3 R^5 16^R\right).
\end{aligned}
\qquad (1)
```

If $R\le C\log_2(m+1)$ one can take $M_0=c_{K,C}m$. For general $R$, $M_0=O_K(m(m+R)^2)$ suffices. Width one gives only the red nonsource word and is immaterial. In (1) $R$ and $R'$ are numerical caps, with all smaller odd counts included. The left inequality is one output wire. The right applies to **any** separator of the stated price, including one using every input bit and exploiting a special mixed completion. An optimal selector need not contain copies of any separator.

For fixed $K\ge2$, $F_2(M,R')\le F_K(M,R')$ by fixed field padding. In particular the same cap schedule $r$ works whenever at each sufficiently large $m$ there is an $M$ from $c_{K,C}m$ through a fixed polynomial in $m$ whose effective cap is at least that at $m$. The padding width can be fixed separately for each input length. This includes every nondecreasing schedule. For the assertion quantified over **all** logarithmic caps one can also majorize an arbitrary such schedule by its nondecreasing maximum to date.

A big-O restriction alone does not ensure room at a future width for a **single irregular schedule**. For example take $m_{j+1}=2^{m_j}$ starting at four. On $m_j$ take the largest odd integer at most $\log_2 m_j$ and take one elsewhere. For every fixed polynomial and constant expansion factor greater than one, eventually none of the resulting larger widths within that polynomial can carry three answers under this schedule. A promise on cap one says nothing about even unanimous three-answer calls. Equation (1) still applies using $R'=R$ at the larger width. Equivalently, a polynomial separator hypothesis on the nondecreasing envelope suffices. No inequivalence of unrestricted sizes on the spiky schedule follows.

At $K=1$ both bounds are polynomial for arbitrary caps. The [signed equality description](../bit-prefix-loss/loss.md#locality-one) writes each incidence condition as a system of unary parity equations. To exclude $s$ and require failure of the other system, take a union over a position forced to one and a single reversed equation from the other system, in either direction. Each such system has polynomial-size consistency and witness circuits by component parity relative to a fixed anchor, breaking ties by the least index. Equivalently use ordinary linear elimination over two elements. Taking all bits from the first consistent system costs polynomial size even with no sharing across the polynomially many systems. Neither mixed colours nor the cap enter this argument.

## Why guessing compatible sets is expensive

The [three-answer proof](../bit-three-prefixes/unrestricted.md#turning-independent-mixed-replies-into-one-word) tries symbol triples over a polynomial alphabet, obtaining a compatible list at every position. Replacing that scan by a scan of $q^R$ tuples at $q$ polynomial in $m$ need not be polynomial when $R$ is logarithmic. Here a binary code is used **before** interpreting any replies. A single mixed reply can be incompatible with the witnesses to all other replies. Odd sums of words permit cancellation of the effect of every such decision.

## A fixed family of blocks

Let $B$ be the least power of two at least $R^2$, and $H=mR+1$. Fix $H$ binary linear maps from $m$ bits to $\log_2 B$ bits so that every set of at most $R$ words is injectively mapped by some map. For a random matrix, each distinct pair collides with probability $1/B$. For a fixed set the union bound gives failure probability at most $\binom R2/B\le1/2$. There are at most $2^{mR}$ relevant nonempty sets by allowing repetitions in ordered tuples. Independent maps therefore prove existence, including the trivial one-bucket case at $R=1$. Charge $H m\log_2 B$ fixed matrix bits. They apply to every print of the width. No run-time randomness or input-dependent advice occurs.

Fix such a map $A$. Put a marker one followed by $x$ in block $A x$ of an otherwise zero message of $B$ blocks. Pad each block by zeros to $l h$ bits where $l=\lceil(m+1)/h\rceil$. Write $U_A(x)$ for the message. Set

```math
\varepsilon=2^{1-R},\qquad k=B l,\qquad q=2^h,
\qquad q\ge64k/\varepsilon^2.
\qquad (2)
```

Take the least positive $h$ satisfying (2). Since $h\ge2$ and reducing $h$ by one at most doubles $l$, one has $q\lt256k/\varepsilon^2$. In particular $q=O(mR^2 4^R)$ and $h=O(\log(m+1)+R)$. All $B l h$ message bits are accounted for, including padding.

For a map injective on $E$, **every odd sum** of distinct messages from $E$ has a marked block and every such block contains exactly one of the summed words. All sums of messages are bitwise XOR. This property is why a sum will suffice. Without the blocks an odd sum of three answers may be a nonanswer.

## The sign identity

Fix one map for now. Take the binary linear code consisting of full Reed–Solomon evaluation followed by the binary Hadamard code, with the parameters of (2). In a fixed binary basis write the $k$ consecutive $h$-bit chunks as coefficients of a polynomial of degree less than $k$ over the field of size $q$. At **every** field point take **all** $q$ binary linear forms of the resulting symbol, including zero. This gives $n=q^2$ binary coordinates, each a Boolean label on the original vertex. The [print comparison below](#the-physical-circuit) supplies a separator call per label, preserving $E$ bijectively on the answers. Write $y$ for the returned binary word.

Index the true answers in any order as $x_1,\ldots,x_t$, and let $b_i$ be their codewords under this map. For every position $j$ we have only

```math
y_j\in\{b_1(j),\ldots,b_t(j)\}.
```

Fix a field point. A binary form gives a unanimous position if it annihilates the at most $t-1$ differences between the other symbols and the first. Their rank is at most $t-1$, so the fraction of unanimous forms is at least $2^{1-t}$. This holds even for repeated symbols. Thus at least $\varepsilon n$ positions are unanimous.

For each subset $D$ of indices $2,\ldots,t$ put

```math
b_D=b_1+\sum_{i\in D}(b_i+b_1).
```

The right side is an odd sum, retaining the first term precisely when $`|D|`$ is even. Linearity makes it the codeword of the corresponding odd sum of messages. For each position the mean over subsets is

```math
2^{1-t}\sum_D (-1)^{y_j+b_D(j)}
=(-1)^{y_j+b_1(j)}
\prod_{i=2}^t\frac{1+(-1)^{b_i(j)+b_1(j)}}2
=[j\text{ unanimous}].
```

All mixed contributions vanish irrespective of the chosen bit. At a unanimous position the required reply gives sign one. Summing over positions, one and the same $D$ has correlation at least $\varepsilon$ with $y$, in the convention of mean product of signs. [Odd.lean](Odd.lean) verifies the column identity in sum form and the global averaging step. **The circuit is never supplied $D$, $t$ or a list of answers.**

## Standard list theorem and its cost

Use [Guruswami and Sudan, Theorem 8, Section 5.2, pp. 5–6](https://people.csail.mit.edu/madhu/papers/2000/concat-conf.pdf#page=5) in the binary case without erasures. In that theorem the base alphabet is two and the outer field has order $q$ in our notation. For the full concatenation just used, the relative distance is $(1-\delta)/2$ with $\delta=(k-1)/q$. The theorem lists in polynomial time all words at error count $e$ whenever

```math
2e\le n(1-\sqrt{\delta})-O(1).
```

Here $\sqrt{\delta}\le\varepsilon/8$ while the sign bound gives $2e\le(1-\varepsilon)n$. The slack grows without bound by (2). Fixed exceptional sizes, if any, can be charged by finite tables. In the cited proof the field size and the inverse precision for the weighted reconstruction are polynomial in $n$ in this regime. Equivalently one may use deterministic finite-field factoring with time polynomial in the field size as in [Sudan, Section 2, note after step D](https://people.seas.harvard.edu/~madhusudan/papers/1996/reeds-journ.pdf#page=6). Standard polynomial-time circuit simulation includes all bit operations and output wiring. There is no free list operation.

Even a bounded-error implementation of a list theorem with these polynomial bounds would suffice nonuniformly. Cap the running time and amplify success by polynomially many independent trials, testing the claimed words by re-encoding and counting agreements. For a failure probability less than $2^{-n}$ for the whole required list on each received word, a union bound over **all** $2^n$ words fixes a common successful tape of polynomial length. Repetitions, validation and the fixed tape would all be charged. This argument would require no distributional claim about the separator itself.

For an explicit list cap, two distinct codewords have normalized sign inner product at most $\delta$. Indeed they agree at at most $k-1$ entire outer evaluations and otherwise the inner sign vectors are orthogonal. If $a$ codewords each have correlation at least $\varepsilon$ with $y$, Cauchy–Schwarz against their sum gives

```math
a^2\varepsilon^2\le a+a(a-1)\delta,\qquad
a\le\frac{1-\delta}{\varepsilon^2-\delta}\le2\varepsilon^{-2}
\quad(a>0).
```

We can filter to that threshold and remove duplicates. Returning coefficients instead of codewords costs polynomial size, by the systematic unit forms and ordinary interpolation on $k$ distinct points. This is a gate comparison using the published coding theorem.

## The physical circuit

For fixed map $A$, evaluation point $\alpha$ and binary form, the label on $x$ has a compact circuit. If $p_x$ has the coefficients from the single padded block $(1,x,0,\ldots,0)$, the evaluation before applying the form is

```math
\alpha^{l b}p_x(\alpha),\qquad b=A x\in\{0,\ldots,B-1\}.
```

Use coefficient order starting with the constant coefficient, with the multiplier one for block zero even at $\alpha=0$. The map $x\mapsto p_x(\alpha)$ is affine in the bits. For general parameters direct XOR circuits, the matrix for $A$, the $B$ fixed multipliers and the final form cost $O(mh+m\log(B+1)+Bh^2)$ gates. Each multiplier acts linearly on $h$ bits. Computing all options and selecting one by a multiplexer tree is within this bound. Since $B=O(R^2)$, this is polynomial in $m,R$. For example an upper bound is $O((m+R)^4)$.

For $R=O(\log(m+1))$, the label costs **$`O(m)`$**. To see this even when $q$ is a large power of $m$, split the rows of an $O(\log m)$-by-$m$ binary matrix into a constant number of groups of length at most $\lfloor(\log_2 m)/2\rfloor$ for $m\ge4$. In a group there are at most $\sqrt m$ distinct column patterns. XOR the inputs in each pattern class once, then combine those results in the output rows. The total is $O(m+\sqrt m\log m)$ gates per group. Apply this to the evaluation and to $A$. The $O(Bh^2)$ multiplier term is now polylogarithmic. All sizes here include a constant number of binary gates per XOR. For larger $R$ one can also select **one** of the $B$ constants in $O(Bh)$ gates then use one field multiplication. Polynomial-basis multiplication with a fixed modulus costs $O(h^2)$ Boolean gates by convolution and linear reduction. This gives the stated general $O_K(m(m+R)^2)$ width when $R\le m$. For $`R>m`$, one may instead charge exhaustive vertex tests in the additive $2^{O_K(R)}$ term of (1), with zero calls.

Use the [earlier printed-label comparison](../bit-three-prefixes/printing.md) at `424c4b7d9ae7bacd2ad66410c5ddf25f6c81867b` and its [locality-two compiler](../bit-agreement/two.md) at `b986bfa61e7b6d0555982b68efde59e1a41b0185`. For clarity, its preservation is **per nonsource endpoint** and applies to any count. The circuit graph has a fixed two-edge start, after which the old source becomes internal. The intermediate trace graph subdivides mutual edges, with one hub of the old incidence type per old vertex. The compiled local graph's valid hubs retain their ports, and no invalid state supplies an extra endpoint. The original answer bits and its specified label survive by projection. Thus it has exactly $t$ other endpoints, with first bits equal to the desired label. The transformed common-colour row needs the promised separator value. A transformed mixed row is allowed either bit. Appending zero outputs in both proposals preserves this bijection and permits any larger $M$.

For each call, a fixed-$`K`$ template with $O_K(m)$ gates represents original proposal circuits before the label is added. Names become taps into a masked data bank and the truth entries are parameter gates. The fixed start makes the source shifts independent of the input bits. Linear compiler width in the gate count gives the asserted bounds on $M_0$. The entire query of length $N_2(M)$ is printed by a polynomial-size circuit from the original $N_K(m)$ bits and the fixed label. This follows already by simulating the uniform compiler on that explicit template. It includes arities, readdressing every occurrence of every wire name, shifted tables and all padding. Even independent preparation at cost $(N_K(m)+N_2(M))^{O_K(1)}$ **per call** fits the additive budget. Shared gates between calls count once. Identical physical calls can also share the entire output circuit.

In the coding construction there are $Q=H q^2$ parallel label copies, giving (1) by (2). For all $H$ lists at most $2HB\varepsilon^{-2}$ marked blocks need testing after threshold filtering. For an injective map the guaranteed odd sum includes a true word. Reject the original source and check exclusive incidence in the original row without a colour test. Direct evaluation by multiplexing all $O_K(m)$ addresses against the vertex bits a constant number of times costs polynomial size per test, or use the [shared lookup bound](../bit-three-prefixes/three.md#gates-and-completions). A priority selection costs linear size in the total number of candidate bits, using the same winning index for every output. The matrix bits above, field descriptions, hardwired label tables, list circuits, print widths and any fixed tapes take polynomially many bits in $N_K(m)+N_2(M)+2^R$, in addition to the separator copies. Specifying a gate DAG itself takes the usual logarithmic index factor in its description length. No gates are counted by their number of paths or uses. The construction gives (1) regardless of how an optimum shares its own gates.

## What transfers to sharing

For every fixed positive polynomially bounded group parameter, the [chosen-word deletion argument](../bit-three-prefixes/unrestricted.md#arbitrary-redesign-and-actual-deletion-prices) applies on the constant-red capped rows. Use one actual answer jointly within each output group, permitting a new choice and a fresh DAG for every smaller group. A polynomial joint word price upper bounds every such deletion by appending all prefix comparisons to the same word. Conversely descend below $101$ by reversing a split with one OR and paying the cheapest deletion at each overflow. At the leaves verify the demanded vertices and mark only the first hit. With no hit, any answer witnesses the zero vector. Thus a polynomial maximum of minimum deletion losses bounds the price of choosing the $101$ bit. The [unanimous marking](../bit-three-prefixes/printing.md#a-unanimous-physical-prefix) uses one larger red print with unchanged $t$ to force the old colour at that node. Its cap must satisfy the same width condition. For the nondecreasing logarithmic schedules this yields the same polynomial equivalence for choice deletion. It does not convert a chosen bit into an existential question about all answers.
