# Which windows can be removed by a polynomial change of time?

Here is a criterion that also covers oscillations between the two [test cases](slack.md). It concerns the implication **at every oracle**. When it fails there is a sparse recursive counterexample.

Let $s$ be a nonnegative integer function computable in polynomial time on unary inputs. Assume for some fixed $`C\ge1`$ that

```math
s(v)\le C(1+s(Y))\qquad(1\le v\le Y).
```

In particular, nondecreasing $s$ are allowed. Call a set of positive integers robust in the sense of [Fortnow and Santhanam, Definition 1](https://arxiv.org/pdf/1012.2034#page=5) if for each positive integer $h$ it contains an entire integer interval $`[x,x^h]`$ with $`x\gt2`$. For each fixed $h$ one then gets arbitrarily large such $x$ by taking a higher power and moving the left endpoint to a power of the original one.

**Theorem.** In the [charged model](slack.md#conventions) the following are equivalent.

1. At every oracle, an exact inspector with a computable polynomial exponent outside the window of radius $s$, including on empty sources, implies an exact inspector with a computable exponent everywhere.
2. There are integers $`p\ge2`$, $`h\ge1`$ such that for every sufficiently large integer $x$ some $`Y\in[x,x^h]`$ has $`s(Y)^p\le Y^{p-1}`$.
3. For some $`p\ge2`$ the set of lengths with $`s(Y)^p\gt Y^{p-1}`$ is not robust.

The equivalence of 2 and 3 is immediate from the endpoint observation. Only the implication from 2 to 1 uses the displayed regularity assumption. If 2 fails, then for any prescribed nondecreasing unbounded $`1\le g(L)\le L`$ computable in polynomial time on unary lengths, a counterexample can have time

```math
O_{s,g}\big(2^{Lg(L)}+(n+1)^c\big),\qquad L=|M|+2 ,
```

outside the window for some fixed degree $c$. The oracle may depend on $s,g$. This is a separate construction from the [linear-time example](sparse.md).

## A finite choice of delays

Assume 2. Let $x=n+6$ and take a good $Y$ between $`x^{5p}`$ and $`x^{5ph}`$ for sufficiently large $x$. Choose the integer $j$ with $`x^j\le Y\lt x^{j+1}`$. Then $`5p\le j\le5ph`$. Use the [exact delay](slack.md#a-single-compiled-source-with-exact-times) with $D=j-1$ and

```math
N_D=F_D(n)+x^{D-1}.
```

For $`x\ge7`$ this gives $`N_D\le7x^D\le x^j\le Y`$. Both finite margins at this query are at least $`x^{j-2}`$. On the other hand

```math
s(Y)\le Y^{1-1/p}\le x^{(j+1)(1-1/p)}\le x^{j-4}.
```

Thus $`s(N_D)\le C(1+x^{j-4})\lt x^{j-2}`$ for large $x$.

The algorithm simply tries the finitely many degrees $`5p-1\le D\le5ph-1`$ arithmetically, selecting any with $`s(N_D)\lt x^{D-1}`$. Run the given inspector once on that compiled source and unary bound. If there is no such degree use finite direct search. This last case occurs only at finitely many bounds, independently of the source. Its cost is bounded computably in the source by maximizing over this fixed prefix and all oracle replies. Existence of the bound suffices here. The algorithm does not need the prefix endpoint. The degree tests take polynomial time in the original unary input, and the finite maximum over compiled descriptions preserves a computable exponent. This works even if the original inspector has no guarantees inside its window.

## A sufficient condition for failure without regularity

Let $Z$ be a polynomial-time unary decidable set of positive horizons containing all powers of two. Write $z,z'$ for consecutive points in increasing order. Suppose that for each $`z\lt n\lt z'`$,

```math
\max\{n-z-1,z'-n\}\le s(n).
```

Suppose further that for every fixed positive integer $d$ and real $`\eta\gt0`$ there are arbitrarily large powers of two $m$ with

```math
\#\big(Z\cap[m,m^{2d}]\big)\le m^\eta .
```

We first verify these grid hypotheses when 2 fails, then prove that they suffice for a counterexample.

### From wide intervals to a grid

In each dyadic block $`[2^k,2^{k+1}]`$ let the spacing be the greatest power of two at most

```math
\min\big(\{2^k\}\cup\{1+s(n):2^k\lt n\lt2^{k+1}\}\big).
```

Take evenly spaced points including both endpoints. This is unary polynomial time by enumeration. At an interior nongrid point both required distances are at most the spacing minus one. The construction also works when $s$ vanishes.

Fix $d,\eta$. Choose $p$ so large that $`2d/p\lt\eta`$. Failure of 2 gives arbitrarily large $x$ with $`s(n)\gt n^{1-1/p}`$ throughout $`[x,x^{4d}]`$. Choose $m$ the least power of two at least $x$. Then $`m^{2d}\le x^{4d}`$. On each whole block between $m$ and $`m^{2d}`$ the spacing is at least $`2^{k(1-1/p)}/2`$. Hence at most $`2\cdot2^{k/p}`$ subintervals occur there. Summing over $`O_d(\log m)`$ blocks and counting the final endpoint gives $`O_d(m^{2d/p}\log m)\le m^\eta`$ eventually. No assumption about smaller blocks has entered.

### Packing with a prescribed setup

Use the [layer argument at the earlier revision](https://github.com/amcnamara/research-complexity/blob/3b5eb71bfca0f0757d688658f7a8bb3387a74801/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-setup/setup.md#a-chain-of-possible-first-times) with the following changes. For a binary source $M$ let $i$ be the integer with binary digits $1M$, including the initial one. For $`z\in Z`$ put

```math
a(L)=L\max(2,g(L)),\qquad
b=\max\{\lceil a(L)/2\rceil,1+\lfloor\log_2 z\rfloor\},\qquad
q(M,z)=4(2^{2b}+2^b z+i)+1 .
```

Use the [same raw convention](sparse.md#subdivide-the-horizon-blocks) and at this all-ones address store acceptance through $z$ in the completed oracle. Since $`i\lt2^{L-1}\le2^b`$ and $`z\lt2^b`$, the leading bit of $`(q-1)/4`$ recovers $2b$ and division of the offset recovers $z,i$. Recheck the formula and grid membership. We have

```math
4z^2\lt q(M,z)\lt 8\cdot2^{2b}
\le 8\max\{2^{a(L)+1},4z^2\}.
```

This gives sparsity, recursion on strictly shorter words and equality of completions through any length of raw agreement.

Handle time zero directly. On a positive grid bound ask through it. Otherwise find the neighboring points by unary search through at most $2n$ and ask through both. Use direct exact search only if $`z\lt t_M\le z'`$, which implies $`|t_M-n|\le s(n)`$ by the grid hypothesis. All invalid sources reject. Calculations and grid search are polynomial in $n+L$, address printing is linear in its length, and $`a(L)=Lg(L)`$ eventually. This gives the claimed additive time. For the explicit wider window use the grid of [the linear construction](sparse.md#subdivide-the-horizon-blocks) from level 16 and all smaller integer bounds. Neighbor computation takes only polynomial time in the bit length once $n$ is counted. Thus **degree two** suffices with the prescribed setup in that example.

### Count only slots that can change

Use the stage enumeration, column sources, trial scales $`m=2^r`$, $`T=m^{2d}=2^K`$ and final freezing rule of [the sparse proof](sparse.md#diagonal-construction). All changes within a trial are raw insertions of lengths at least $m$. Slots of horizon $`z\lt m`$ are immutable in the trial by length recursion, even if their addresses are huge. This exclusion is needed because earlier blocks can have a dense grid.

Count just the slots with $`q\le T`$ and $`z\ge m`$. Write $`l(K)=\max(\{0\}\cup\{L\ge2:a(L)\le K\})`$. We may use the upper bound

```math
H=2^{l(K)+1}\#(Z\cap[m,T]).
```

Indeed every code with a visible slot has $`a(L)\le K`$. This includes all descriptions that encode some of the supplied horizon. Since $g$ tends to infinity, $`l(K)=o(K)`$ by comparison with $K/u$ for each fixed positive $u$. For fixed $d$, along arbitrarily large choices of $m$ the exponent $`\log_m(H+1)`$ can therefore be made as small as desired by the grid hypothesis.

The following details explain why counting slots suffices even if enumerating all monotone tables would cost too much.

* Form $`P=\lceil\log_2(2d)\rceil`$ layers in increasing address length, with boundaries $`M_j=\min(T,m^{2^j})`$ for $`0\le j\le P`$. Every counted slot lies above $m$. A slot in $`(M_{j-1},M_j]`$ has horizon at most $`M_{j-1}`$ by the square bound.
* Add a marker at every multiple of four in $`[m,2m)`$ in decreasing order, computing the completion after each addition. At each step collect the raw probes in the current $m$ capped inspector paths and one accepting branch per currently true counted slot. Choose the next marker outside them. Use $`2^{m-e-2}\gt(m+H)T`$ as the availability test.
* In the first layer with any change, every previously true slot stays true. Its chosen branch misses the raw insertion. The shorter summaries it used are immutable or unchanged earlier slots. The same choices still accept, even for branches using negative replies. Thus the true counts per layer strictly increase lexicographically whenever the table changes. There are at most $`D=(H+1)^P`$ constant pieces. On each, induction on deterministic steps preserves all capped inspector paths since raw probes avoided each insertion.

Discard the initial empty alternative. Select $2w+1$ consecutive completions from a longest constant piece, where $`w=\lfloor m/(16D)\rfloor`$. It has at least $`m/(4D)`$ members. Keep the erroneous extreme or the slow middle as in the sparse proof, retaining the corresponding **prefix** of the marker sequence. First times are again spaced by four. Use the same effective stage tests with this $D$ and the replaced availability test. For fixed $e,d$, $P$ is constant. Arbitrarily large $m$ allow $`D^{e+2}\le m`$, growing $w$ and room for the raw choice. The search requires no computable rate for finding the wide intervals. Freezing through $T$ and choosing future scales above both the stage and the previous cap give the same recursive oracle and lower bound argument. This proves the grid claim and hence necessity of condition 2.

## Endpoint checks

* The power window is nondecreasing and eventually satisfies condition 2, for example with $p=101$ and $h=1$ since $`99/100\lt100/101`$. The explicit degree-101 proof handles the whole prefix too.
* The wider window satisfies the regularity assumption despite its downward jumps. For $`k=\lfloor\log_2(n+2)\rfloor`$ and $`n\ge2`$, it lies between $`2^{k-1-\lfloor\sqrt k\rfloor}`$ and $`2^{k+1-\lfloor\sqrt k\rfloor}+1`$. The integer $`k-\lfloor\sqrt k\rfloor`$ is nondecreasing. Include $n=1$ directly. Thus $C=4$ works. For every fixed $p$ we eventually have $`2^{\sqrt{\log_2(n+2)}}\lt n^{1/p}`$, so condition 2 fails.
* Without regularity take the wider window except set $`s(2^k)=0`$ at every power of two. Condition 2 holds since $`[x,x^2]`$ contains such a point for $`x\ge2`$. Yet the same wide-window grid includes all these points and the exact inspector is fast there. Its grid count through $`m^{2d}`$ is at most $`(K+1)2^{\lfloor\sqrt{K+1}\rfloor}`$ plus a fixed initial constant. Thus the counterexample persists. This refutes sufficiency of 2 for unrestricted oscillations.

The setup rate in the negative direction is relevant even though this question only asks for some computable exponent. At any oracle, a single-exponential setup with a fixed polynomial degree on empty sources alone already implies a computable exponent everywhere by the [binary-bound compiler](https://github.com/amcnamara/research-complexity/blob/3b5eb71bfca0f0757d688658f7a8bb3387a74801/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-setup/quantifiers.md#the-compiled-question). The present construction preserves the failure for any one prescribed unbounded factor in that setup exponent, now with a clock also required far from first acceptance.
