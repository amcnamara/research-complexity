# What a jump of two buys on unchanged data

Let $h$ be increasing on $m$ bits. Use [the earlier unary interface](https://github.com/amcnamara/research-complexity/blob/adc9e4a5005e57bb8727e6e6ff69c016edaac90d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-addressed/slots.md#unary-address-and-shared-wiring)

```math
B_r(x,u)=[|x|+u\gt m+r]\lor([|x|+u\ge m]\land h(x)),\qquad
0\le u\le m+r.
```

Here $r$ is the span, so there are $`r+1`$ weights counting both ends. A positive circuit uses binary AND and OR with free constants, wires and fan-out. An integer supplied positively means all its unary thresholds are supplied jointly. Prices count actual gates once on a common input. Replacing an input by several different bindings can require several copies.

## One step as a family of separation tests

Fix $`0\le s\lt r\le m`$. Suppose a positive supplier produces $`0\le a(x,u)\le m+s`$ with successive increments at most two in $u$. Query a single ideal child $`B_s(x,a(x,u))`$. Require a one on every low yes at $`u=m-|x|`$ and a zero on every upper no at $`u=m+r-|x|`$. These two conditions suffice for every input of the parent after its exterior clips. For fixed $x$ the child response increases weakly with $u$. The two conditions are equivalent to

```math
\begin{aligned}
h(x)=1&\ \Longrightarrow\ a(x,m-|x|)\ge m-|x|,\\[0pt]
h(x)=0&\ \Longrightarrow\ |x|+a(x,m+r-|x|)\le m+s .
\end{aligned} \qquad (1)
```

**Claim.** Such a supplier of size $T$ yields positive tests $`E_t`$ for $`0\le t\le m`$ of joint size at most $`(m+1)T`$ with

```math
\begin{aligned}
 |x|=t,\ h(x)=1 &\ \Longrightarrow\ E_t(x)=1,\\[0pt]
 t+s\lt |x|\le t+D,\ h(x)=0 &\ \Longrightarrow\ E_t(x)=0,
 &D=2r-s-1 .
\end{aligned} \qquad (2)
```

Conversely a common circuit of size $M$ for (2) gives a supplier of size at most $`M+O(m^2)`$ meeting (1), **without using the child**. Exactness here concerns the interface. A test can have incidental implications at other weights from monotonicity of the target and the test.

For necessity set $`u=m-t`$, $`E_t(x)=[a(x,u)\ge u]`$. The low condition is immediate. For a no of weight $w$ put $`v=m+r-w`$. If $`u\le v`$ the address at $u$ is at most $`m+s-w\lt u`$ whenever $`w\gt t+s`$. If $`v\lt u`$ the bound becomes

```math
a(x,u)\le m+s-w+2(u-v)\lt u
\qquad\text{if } w-t\lt 2r-s .
```

Together these give (2). With arbitrary positive address increments the same proof still gives (2) through $D=r$.

For sufficiency take the maximum of zero and the following contributions from all enabled $t$, writing $`b_+=\max(0,b)`$,

```math
a(x,v)=\max\Big(\{0\}\cup
\{(u-2(u-v)_+)_+:u=m-t,\ E_t(x)=1\}\Big).
\qquad (3)
```

These functions increase by at most two, and the maximum does as well. At a low yes the corresponding contribution reaches $u$. On an upper no of weight $w$ each contribution is at most $`m+s-w`$. Indeed, at $`v=m+r-w`$ it exceeds that bound exactly if $`s\lt w-t\lt 2r-s`$, which would disable the test. Clipping at zero is harmless since $`w\le m`$. For each output threshold $`1\le j\le m`$ use one OR over $`u\ge j`$ of

```math
E_{m-u}(x)\land [v\ge\lceil(u+j)/2\rceil].
```

All higher thresholds are zero. This proves the price. The construction resembles a Lipschitz extension by taking the maximum of lower bounds, here with a zero slope on the right and with each term enabled by a positive data circuit.

## A single threshold can be wrong in both directions

Take $`m=6`$, $`r=2`$, $`s=1`$, and

```math
h=x_1\lor\big(x_2\land(x_4\lor x_5\lor x_6)\big),\qquad
E_1=x_1\lor(x_2\land x_3).
```

Set all other tests to $h$. These pass (2). Every true singleton contains position one. A false triple cannot contain positions two and three together. Both endpoint promises at start one are nonempty. But $`\{2,4\}`$ is missed and $`\{2,3\}`$ is wrongly accepted. Formula (3) realizes exactly that threshold at $`u=m-1`$, because no other contribution can reach that positive height at this argument. Thus even with **all** starts available, reading the one threshold at the requested start need not give interval correctness.

## Several reductions

Suppose independently valid steps on unchanged data have spans

```math
r_0\gt r_1\gt\cdots\gt r_e=b,\qquad e\ge1.
```

At each $t$ AND the tests in (2) from every step. This accepts all true words of weight $t$ and rejects every false word with gap in

```math
[b+1,D_*],\qquad D_*=\max_{i\lt e}(2r_i-r_{i+1}-1).
\qquad (4)
```

The individual ranges each contain $`[r_{i+1}+1,r_i]`$ and extend upwards without gaps. Each lower endpoint is at least $b+1$. No assumption that a composite address still has slope at most two is needed. If the last child $`B_b`$ is paid for, include $`B_b(x,m-t)`$ in this AND. It handles gaps zero through $b$. At $b=0$ an ordinary source suffices by standard [slice simulation](https://doi.org/10.1137/0215037), or by the direct construction below.

For start $p$ take the OR over $`p\le t\le\min(m,p+D_*)`$ of these final tests gated by $`[|x|\ge t]`$, and force one above $`p+D_*`$. A true word inside has its own term. For a false word inside, every enabled term sees a covered gap. This gives **every** interval of span $`D_*`$ including truncations. For $`0\le p\le m`$ the construction costs

```math
(m+1)\left(T_b+\sum_{i\lt e}T_i\right)+O(m^2)
\qquad (5)
```

in total, where $`T_b`$ prices the terminal and $`T_i`$ price the respective suppliers. Use one threshold table and share across all outputs. There are at most $m$ steps. Each local step must work across its stated domain. Evaluating a chain on one root tuple costs one binding per actual step and child plus clips. Equation (5) buys a stronger domain when $`D_*\gt r_0`$.

## One step on the seed

Assume every true word contains a true subset of size at most $k$. Then whenever $`k\le t\le |x|`$ and $`h(x)=1`$, the word contains a **true subset of size exactly** $t$. Extend a small witness within the word. Thus $`E_t(x)=1`$ by positivity. No circuit needs to choose this subset.

For every $`p\ge k+s+1`$ use just

```math
C_p(x)=\bigwedge_{t=k}^{p} E_t(x).
\qquad (6)
```

A true word of weight at least $p$ passes. On a no of weight $`p\le w\le p+D`$, choose $`t=\max(k,w-D)`$. Then $`k\le t\le p`$ and $`t+s\lt w\le t+D`$, so this factor rejects. Clip the exteriors by raw weight. Suffixes at the top may be truncated. All these intervals cost $`(m+1)T+O(m^2)`$ together, including a prefix AND chain and all thresholds. **No child answer enters this circuit.** A positive test only on low yes and upper no at exact gap $r$ suffices as well. Set $`s=r-1`$, $D=r$ in the proof of (6).

For the fixed K3 seed take $`L=\log_2 n`$, $m$ the least prime at least $`L^2(\log_2 L)^3`$, and $`k=\Theta(\sqrt m)`$ as in [Kardeş v1, Section 3 and (6)](https://arxiv.org/pdf/2612.00464v1#page=6). Every qualifying image uses at most $k$ points. Put $`r=\Theta(L)`$. The untreated $`k+s+1`$ weights are $`o(m/L)`$. Use one singleton for each and then blocks of $D+1$ consecutive weights, truncating the last. The index of the block, starting at zero, is a single positive rank of width at most

```math
k+s+\left\lceil\frac{m-k-s}{D+1}\right\rceil=O(m/L).
\qquad (7)
```

If ordinary size of the whole K3 family is at most $`n^A`$ eventually, an ordinary seed circuit of size $`S\le n^A`$ follows by [restriction](https://github.com/amcnamara/research-complexity/blob/8fb51528d0eb5aab1b30aa6685c7c63bd931db78/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-restrictions/restrictions.md). At a prescribed weight $t$ replace the complement of bit $i$ by the threshold for at least $t$ ones elsewhere. Use both polarities of every source gate by De Morgan duality, with NOT interchanging wires. All singleton outputs cost $`O(m^3+mS)`$ using a shared threshold table per omitted coordinate. Clip as above. Together with (6) this supplies **all** cuts of twice the rank plus $h$ at joint price

```math
O\big(m(T+S)+m^3\big).
\qquad (8)
```

Even cuts are block boundaries, and the odd cut for a block is its clipped answer. Therefore a polynomial address price at just one step, even from $r$ to $r-1$, already pays for the requested seed rank up to a change of polynomial degree. Existence of such a supplier is an additional premise.

[Earlier BAND](https://github.com/amcnamara/research-complexity/blob/cbf6506143530cb9c7d5157969d540ef378ec9d1/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-profile/layers.md#one-circuit-for-both-endpoint-tests) and [SYNTH](https://github.com/amcnamara/research-complexity/blob/aa104bf859645c6d4aa6ebab100ad6eb6e89bcae/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-budget/transfer.md#the-input-needed-from-the-existing-projection) use an increasing chain of optional fillings preserving the answer. Here the witness bound works on the actual seed coordinates. The test accepts a subset of each large true input. Different thresholds reject different negative weights.

## Checks

Run `python3 -B envelope.py` in this directory. [The replay](envelope.py) checks 151,980 contribution inequalities, 43,831 necessary threshold rejections over all bounded address lists in its small range, 3,728 envelope rows for arbitrary enabled sets, 16,369 span chains, and every one of the 576 clipped rows in the example. It finds three misses and one false acceptance at the interior weight. [Envelope.lean](Envelope.lean) checks six arithmetic and chain lemmas including both ends of the exact window. The synthesis of the positive circuits and the cost bounds are hand arguments.
