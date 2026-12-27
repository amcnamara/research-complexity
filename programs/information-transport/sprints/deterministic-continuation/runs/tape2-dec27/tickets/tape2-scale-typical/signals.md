# Testing a list at both cuts by the cost of the zero restriction

**SCALE · candidate.** Outside an exponentially small set of strings, a polynomial bound on either full YES set is equivalent to the same bound at the other cut. In particular the [unresolved blank final block](https://github.com/amcnamara/research-complexity/blob/d9da0748e11e16d43837d7498a55df5aa197a0a1/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-scale-residual/payload.md#the-exact-exception-for-a-zero-block) cannot by itself spoil this transfer. A polynomial bound requires that setting $y=0$ save **only constantly many gates**, even if one changes the whole circuit after the restriction.

## Fixed experiment

Use the [paired choices](https://github.com/amcnamara/research-complexity/blob/c84c83f65b2f928ee26f1b5ff192483c34b193fa/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source/late.md#parameters-and-observations) with base-two logs and increasing binary addresses. Fix rational $`0\lt\mu\lt1/8`$, constant $`0\lt\epsilon\lt1/2`$ and either public bit $`\beta`$. Write

```math
\begin{aligned}
N&=2^n,\quad S=\lfloor N^\mu\rfloor,\quad L=\lfloor\log S\rfloor,\quad
k=\lfloor L/16\rfloor,\quad R=2^{4k+5},\\[0pt]
m&=\lfloor(1-\epsilon)SL\rfloor,\quad a=\lceil\log m\rceil,\quad d=n-a-4k-5,\quad c=S-2k-1.
\end{aligned}
```

Addresses have fields $`(Z,y,X,D_1,D_2,r_1,r_2,p)`$ of widths $d$, one, $4k$, four single bits and $a$. Draw the source seed $U$, the $m$-bit string $u$ and the bundle choices $A$ independently and uniformly. The selected variables have conjunction $`X_A`$ on $2k$ bits. Write $`E_1,\ldots,E_t`$ for the other $2k$ bits of $X$ and the two $D$ bits, so $`t=2k+2`$. Costs $C$ count binary AND, OR and unary NOT gates, with arbitrary fan-out and free inputs and output choice. Use free constants. Eliminating constants on every nonconstant output here gives the same upper bounds with paid constants.

Let $G$ be the chosen core of cost $c$ and put $`G_0=G|_{y=0}`$, $`\Delta=c-C(G_0)`$. The prefix agrees with $`G\land X_A`$. Write $`Y_1`$ for **all** YES endings $`v\Vert w`$ with $`|v|=m`$ and $`|w|=b_2=(R/2)2^a`$, and $`Y_2=\{w:u\Vert w\in Y_1\}`$. Thus $w$ spans final $Z$ at $y=1$. The first cut leaves $`b_1=m+b_2`$ bits. The [NO count](https://github.com/amcnamara/research-complexity/blob/d9da0748e11e16d43837d7498a55df5aa197a0a1/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-scale-residual/masks.md#the-two-residuals) is at least $`2^{b_i}(1-2^{-\Omega(b_i)})`$ at either cut.

Three facts from [the construction](https://github.com/amcnamara/research-complexity/blob/c84c83f65b2f928ee26f1b5ff192483c34b193fa/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source/late.md#a-cheap-starting-circuit-and-exact-saturation) matter.

1. At final $Z$ the function $`G_0`$ is the padded string $`\bar u=0^{2^a-m}u`$, independently of the $r$ bits. At every other $Z$ starting with $111$ it is zero. There is a one marker at $110$.
2. At $y=1$ every earlier block is zero and the last is $`E_\beta(p)`$, one except for value $`\beta`$ at the last address. Thus $`1\le\Delta\le d+a+O(1)=O_\mu(L)`$. The marker makes $y$ essential and fixing it saves at least one direct reader. For the upper bound reconstruct $G$ by a multiplexer on $y$, adding the test for final $Z$ and $`E_\beta`$ to a minimum circuit for $`G_0`$.
3. The claims hold at **any** literal first crossing. Fix the point order, endpoint and literal order before the draw. A common hard endpoint exists even for all draws, by choosing a function on $`d-2+a`$ bits of cost above $c$ and restricting the completed region $10$ with $`r_1=0`$. The logarithm of the number of choices is $`N/(4R)\gg SL`$. The cheap start is uniform over the draws. Substituting $`r_1\lor r_2`$ for $`r_1`$, appending literals to $`r_2`$ one gate at a time, including all three steps for a negative literal, and specializing $`r_2=1`$ change only region $10$ at $y=0$. Each step raises minimum size by at most one by supplying one new wire at all pins. Specialization cannot increase size. Hence the predecessor of the **first** strict excess has cost $c$ and satisfies facts 1 and 2, even during a negation or before any planned later point. The argument uses no cost monotonicity or choice of a later crossing.

## Distinct wire values on positive addresses

Fix $`0\lt\eta\lt(1-\epsilon)/2`$ and put $`\rho=1-\epsilon/2-\eta`$. Except for a fraction at most

```math
2^{-(2\eta-o(1))SL} \qquad (1)
```

of strings $u$, **every** circuit with at most $S$ gates giving $`\bar u`$ on the $a$ address bits has more than $`S^\rho`$ distinct wire signatures on $`P=\{p:\bar u(p)=1\}`$. A signature is a wire's vector of values on $P$. Include the primary inputs and both constants. In particular the claim applies to the whole trace of any minimum circuit for $`G_0`$ evaluated with final $Z$ and $`r_1=r_2=0`$. Fixed primary inputs there are just constants. Do not discard the rest of the trace.

**Encoding.** Suppose there are only $`M\le B=\lfloor S^\rho\rfloor`$ signatures. Assign labels in order of first occurrence, scanning the inputs and constants before the gates in topological order. Encode the following data.

* Record $M$, the labels of the primaries, constants and output, and one record for the first occurrence of each label. That record specifies either an input or constant, or a gate operation and the earlier argument labels. These records compute representatives $`h_i(p)`$ on **all** addresses by recursion. On $P$ each gives the correct signature, by induction. Away from $P$ it need not equal the value of even its first occurrence.
* Record at most $`M-1`$ addresses of $P$ on which the representatives are pairwise distinct as vectors. Start with no addresses and add a positive address separating two still indistinguishable labels until the partition is discrete. Each addition increases the number of parts.
* Record the unordered set of all gate keys. A key consists only of the operation and its argument labels, with one argument for NOT. Repeated occurrences collapse. There are at most $S$ keys chosen from $`2M^2+M`$ possible keys.

**Decoding without the circuit.** For each key apply its operation to its representative arguments on the sample. Exactly one label has that vector. Existence follows from an original occurrence and uniqueness from the sample. Every occurrence of this key therefore has that same result label. Accept an address if all primary and constant labels give their actual values there, every key computes its decoded result there, and the output representative gives one. All positives pass. Conversely, at any passing address, induction over the original gates shows that **every wire** equals its representative there. In particular the original output is one. This recovers the set $P$ exactly, including when a disagreement on a negative address occurs far from the designated output. The same argument works with a singleton label and empty sample. Keeping only first representatives and dropping the other equations would fail, for example when both inputs to an AND coincide with true on the positive set.

**Price.** The first two parts take $`O((B+a)\log(S+2)+aB)=o(SL)`$ bits, with fixed widths and counts. Pad the key universe to $`3B^2`$ and rank the set. Since $`\rho\gt1/2`$, eventually $`3B^2\ge2S`$ and

```math
\log\sum_{i=0}^S\binom{3B^2}{i}
\le \log(S+1)+S\log(3eB^2/S)
=(1-\epsilon-2\eta)SL+o(SL).
```

The descriptions recover strings of length $`m=(1-\epsilon)SL+O(1)`$. Counting them proves (1). There is no union over the circuits, seeds, path positions or orders. The sample is only a device for the proof and is never supplied to the input machine.

## A selector on unused inputs

For a string outside (1), choose any minimum circuit for $`G_0`$. Choose one available wire for each of $M$ distinct signatures in its restricted trace above. Use the corresponding wires in the **unrestricted** circuit. For each integer $`1\le j\le t`$ with $`2j+4\le\Delta`$, take any ordered tuple $`w_1,\ldots,w_j`$ of those wires, allowing repeats. Compute

```math
H=\bigvee_{i=1}^j(E_i\land w_i),\qquad
F=G_0\land X_A\land
\big(\neg y\lor(Z_1\land Z_2\land Z_3\land H)\big).
```

The selector takes $`2j-1`$ gates, the high bits three ANDs, then a NOT, an OR, one final AND and $2k$ attachments. The total is

```math
C(G_0)+2k+2j+5\le c+2k+1=S .
```

All $y=0$ values agree, including $u$. Earlier $y=1$ entries vanish by fact 1. At final $Z$, $y=1$, $`r_1=r_2=0`$, selected bits high, $`p\in P`$, and only $`E_i`$ high among the spares, the result is exactly $`w_i`$. This recovers the tuple of signatures from the final block. Thus

```math
|Y_1|\ge |Y_2|\ge M^j\gt S^{\rho j}. \qquad (2)
```

## Consequences for the actual gap

* For fixed $`D\ge0`$, put $`j_D=\max(1,\lceil D/\rho\rceil)`$. For sufficiently large $n$ a bound $`|Y_i|\le S^D`$ requires $`\Delta\le 2j_D+3`$. This is stronger in order than the earlier [mask test](https://github.com/amcnamara/research-complexity/blob/d9da0748e11e16d43837d7498a55df5aa197a0a1/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-scale-residual/masks.md#a-sufficient-cost-gap-for-any-core), and includes $`\beta=1`$. An unbounded saving tending to infinity already defeats every fixed degree, since $`t\to\infty`$.
* Suppose any $`v\ne u`$ is accepted, even with $`w=0^{b_2}`$. The [repair inequality](https://github.com/amcnamara/research-complexity/blob/d9da0748e11e16d43837d7498a55df5aa197a0a1/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-scale-residual/payload.md#restricting-a-single-arbitrary-completion) gives $`\Delta\ge 2k+2`$. Indeed set the selected inputs high using the marker. At a string mismatch with both $r$ bits high, fix all spares but one high and the last low. At each step that bit matters when all other free spares are high. Set $y=0$ using the marker. The result is $`G_0`$ and each restriction saved a gate, for at least $`2k+t+1=4k+3`$ gates in total. This uses the same completed word throughout. With $`j=k-1`$, (2) gives $`|Y_2|\gt S^{\rho(k-1)}=2^{\Omega(L^2)}`$. No surviving one in $w$ is required.
* In particular if $`|Y_2|\le S^{\rho(k-1)}`$, then $`Y_1=u\Vert Y_2`$. For every fixed degree $D$ the events $`|Y_1|\le S^D`$ and $`|Y_2|\le S^D`$ agree off (1) for all sufficiently large lengths. Superpolynomial growth transfers too, by taking the smaller of the first count and $`S^{\rho(k-1)}`$. Any joint event of mass $`2^{-o(SL)}`$ loses relative $o(1)$ on excluding (1), uniformly over all fixed orders, either public bit and all bundle choices. This conclusion is about joint mass. A particular exceptional string may occur for every seed.

These are necessary conditions for a short list. The count (2) alone does not show that a diverging saving occurs or that bounded saving suffices for a short list.

## Comparison

The [FRAIG construction, Figure 4 and surrounding text](https://web.cecs.pdx.edu/~mperkows/CLASS_573/febr-2007/fraigs08_full.pdf#page=3) uses simulation vectors to identify candidate equivalent nodes and a satisfiability test to check equivalence. Here equality is only on the unknown positive set. The stored gate equations recover that set even when merging nodes changes the computed function on its complement. The [earlier count of circuit names](https://github.com/amcnamara/research-complexity/blob/7f79c32da9408d24f357920d8e017032abf8665e/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-price/names.md) discounts relabelings of whole circuits. Here only an unordered set of argument keys is priced, the output labels of those keys being determined by a sample. This is a same-author extension of the [two residual tests](https://github.com/amcnamara/research-complexity/blob/d9da0748e11e16d43837d7498a55df5aa197a0a1/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-scale-residual/decision.md). Mathematical priority and independent review are open.
