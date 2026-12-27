# Which tag rejections are impossible by packing alone?

**LAYOUT · candidate · [reuse](../../../../../../OBLIGATIONS.md).** On the actual circuit graph, the logarithm of the independent set size in the [crossed square](https://github.com/amcnamara/research-complexity/blob/433714846563795d56a6ec797a863a6516b18706/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/reports/2026-12-27-144842-crossings.md) is optimal to first order. There is also a cost for the [systematic isolation test](https://github.com/amcnamara/research-complexity/blob/d039e72cc56489a162e496f167801fe140780bdb/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout/isolate.md) if we replace individual isolation by a common prefix table. Even **one** bucket declared clean must have a long name.

## Setting

Use the [sprint](../../../../SPRINT.md) basis of binary AND and OR and unary NOT, free input, output selection and fan-out. Either payment rule for constants works. Fix a rational $`0\lt\mu\lt1/8`$ and sufficiently large $n$. All logs are binary. Put

```math
\begin{aligned}N&=2^n,\quad S=\lfloor N^\mu\rfloor,\quad L=\lfloor\log S\rfloor,\quad U=SL,\\[0pt]
J&=\lceil\log L\rceil,\quad w=2^{3J},\quad v=L-6J,\quad m=w\lfloor 3U/(4w)\rfloor,\\[0pt]
A&=w\lfloor S(L-10J)/w\rfloor .\end{aligned}
```

The graph on the $`V=2^m`$ tags joins distinct $a,b$ if either order ends **any** table of circuit size at most $S$. The square uses words $Fab$ with $F$ any generated body in the crossing experiment, including the all-zero body. Matching tags are YES by that construction. Every independent set gives NO for all unequal pairs, regardless of body. In the reverse direction the obstructions below only use the all-zero body. They apply even if rejection is required just for that generated body and both tags in the chosen set. The machine must still be correct on arbitrary words.

## Packed routing

Here is the precise margin needed from [packed lookup](https://github.com/amcnamara/research-complexity/blob/312495a66ce7521d00505a29e55e4032f14eef98/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse-many/base.md). Route an address of length $n$ to zero, one or an offset in an arbitrary bank of $B$ bits using a constant number of intervals, constant shifts of the *address value* by addition or subtraction, and multiplexers. This costs $O(n)$ gates including synthesizing constants. The entire routed function, for $`0\le B\le 2m`$, costs at most

```math
B/v+\lceil w/v\rceil 2^v+O(n+w+\lceil B/w\rceil)
  = B/L+O(SJ/L).
```

Indeed pad to a whole block. Decode low bits to $w$ indicators, group into lists of at most $v$, and form all subset ORs within each list by adding one term to a previous subset. For each block OR the appropriate selections. Decode the high part to block indicators by a shared tree rounded up to the next power of two, mask and combine. Invalid offsets are irrelevant on the constant branches. The extra linear costs include rounding, negations and both decoding trees. A constant number of banks works with the same order of overhead. For $`B\le A`$ the leading term $B/v$ leaves at least $`4SJ/v`$ gates. The remaining terms are $`o(SJ/L)`$ since $`w=\Theta(L^3)`$, $`2^v\le S/L^6`$ and $`n=\Theta_\mu(L)`$. Thus the cost fits in $S$ even with an additional $`O_\mu(n^2)`$ gates.

## A genuine upper bound on the square

Let $`t_0=2m-A`$. Whenever two tags agree in their first $`t_0`$ bits, store this common prefix once, then the two tails. The bank has $A$ bits. Route both copies of the prefix to the same segment, and all earlier addresses to zero. Every such distinct pair is a real edge. In fact, the zero-body square already forces

```math
\log |D|\le 2m-A=U/2+O(SJ)
```

for every set $D$ with all unequal answers NO. Its projection to these prefixes must be injective. There are at least $`2^{t_0}\binom{2^{m-t_0}}{2}\ge 2^{A-2}`$ genuine edges. The earlier independent set has $`\log |D|\ge (1/2-o(1))U`$. This explains why keeping the original size matters.

## What can a prefix certificate rule out?

Allow any systematic parent

```math
C=\{x\,c(x):x\in\{0,1\}^p\},\qquad
r=\lceil U/4\rceil+S\lceil\sqrt L\rceil,\qquad p=m-r.
```

No constraint on computing the $r$ check bits is needed. Consider a test on the zero body which verifies both memberships and inequality and then decides whether to issue a sound NO using only the two message prefixes of length $h$, $`0\le h\lt p`$. The test can be different at each length, asymmetric, and leave any entries for full fallback. Fix two such names $`\alpha,\beta`$ agreeing for $t$ initial positions, $`0\le t\le h`$. If

```math
2h-t+2r\le A, \qquad (1)
```

the test **must abstain** on that ordered pair of names. Take the two messages $`\alpha 0^{p-h}`$ and $`\beta 0^{p-h-1}1`$. They are distinct even for identical names. Use a bank for the shared name prefix, both name tails and both actual check strings. The remaining bits are fixed constants on intervals. Routing realizes a YES example passing all three preliminary checks. In particular it is immaterial whether these representatives themselves belong to the selected subset $D$.

* Taking $t=h$ forbids any clean bucket when $`h\le A-2r`$. Every bucket then contains a genuine internal edge. Even pair-dependent rules at that precision cannot cover all the unequal pairs of $`D\subseteq C`$ if $`|D|\gt 2^h`$.
* A literal full bitmap storing one isolation flag for every name, with even one positive flag, therefore needs at least $`2^{A-2r+1}=2^{(1/2-o(1))U}`$ cells at one bit per cell. This bounds the explicit format. It gives no such advice bound on a compressed rule or an algorithm inspecting the remaining bits.
* For $`t=\max(0,2h+2r-A)\le h`$, put $`K=|D|\ge 2^{t+1}`$. Among the $`K(K-1)`$ unequal ordered pairs, at least $`K^2/2^{t+1}`$ must escape this test. With $`b_i`$ the occupancies of the $`2^t`$ prefixes, the count is at least $`\sum_i b_i(b_i-1)\ge K^2/2^t-K`$. This uses only the elementary sum-of-squares inequality.

An adaptive partition by a binary prefix tree of **clean buckets** also needs many leaves. A clean leaf has depth at least $`A-2r+1`$ by the same internal-edge witness, so covers at most $`2^{p-(A-2r+1)}`$ tags. To cover $K$ tags requires at least $`K\,2^{A-2r+1-p}`$ clean leaves. Interpreting this as a storage cost requires explicit leaves. A decision procedure may instead generate or access them implicitly.

## Checks

[Pairs.lean](Pairs.lean) proves the finite ordered collision bound with a list of all occupancies including zeroes. Both printed axiom lists contain only `propext` and `Quot.sound`. The routing argument, gate estimates, interpretation of the test and limiting sizes remain hand proofs. [packing.py](packing.py) checks 10,794 prefix routes, 3,168 pairs of representatives with arbitrary check words, 169,986 family and cut counts, and 30 illustrative integral margins. These include the last-bit distinction inside a single bucket. They do not simulate a full machine.
