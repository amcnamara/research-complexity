# What the actual lists impose on the graph

Use the [model of (2)](bound.md#model-and-estimate), including the promise option. The following test of realizability will distinguish the graphs below from actual lists with the same budgets.

## A single circuit comparing two words

Assume $`T=(1+b)\sum_i T_i\lt2^m`$. There is a positive circuit $C$ of size $`O(d^3 T)`$ on **two** groups of $m$ formal input bits. Write $`D(u,v)=C(u,\overline v)`$, where the bar denotes bitwise complement. Put $`L=1+2b`$ and $`\Delta_i=g_i+2B_i`$ on winning-losing pairs. Then, simultaneously for all such $`y,z`$,

```math
\begin{aligned}
(\exists i:\ \Delta_i(y,z)\le Lg_i(y,z)) &\ \Longrightarrow\ D(y,z)=1,\\[0pt]
D(y,z)=1 &\ \Longrightarrow\ (\exists i:\ \Delta_i(y,z)\lt4Lg_i(y,z)),\\[0pt]
D(z,y)&=0 .
\end{aligned}
\qquad (6)
```

In particular $D$ is increasing in its first word and decreasing in its second. This is a description of pairs. If implemented on two raw words it would additionally cost $m$ NOTs. No complements of raw inputs are supplied to a positive separator in (2).

**Sampling.** Fix a list of mass $W$ and draw one of its tests with probability proportional to weight. For an ordered pair $`u,v`$ put

```math
X=P(u)-P(v),\qquad
H=X-|X|/(2L),\qquad
q=\mathbb E|X|,\qquad r=\mathbb E X.
```

For $`y,z`$ in that order, $`q=\Delta_i/W`$ and $`r=g_i/W`$. The opposite order changes just the sign of $r$. We have $`|H|\le2`$ and $`\mathbb E H^2\le4q`$. For $`\lambda=1/(32L)`$ and $`\sigma\in\{-1,1\}`$, the inequality $`\exp(x)\le1+x+x^2`$ for $`|x|\le1`$ gives

```math
\mathbb E\exp(\sigma\lambda H)
\le\exp\left(\lambda\left(\sigma(r-q/(2L))+q/(8L)\right)\right).
\qquad (7)
```

Take $`J=\lceil4096LdW\rceil`$ independent draws and compare $`\sum H`$ strictly to zero.

* If $`r\ge1/W`$ and $`q\le Lr`$, use $`\sigma=-1`$. The parenthesis in (7) is at most $`-3r/8`$.
* If $`r\ge1/W`$ and $`q\ge4Lr`$, use $`\sigma=1`$. It is at most $`-r/2`$.
* In the reverse order $`r\le-1/W`$, so with $`\sigma=1`$ it is at most $`-1/W`$ for all $q$.

By Markov's inequality each specified error has probability at most $`\exp(-48d)`$. There are at most $`2^{2m+1}`$ requirements per list. Total charged sample price has expectation $`JT_i/W`$. Fix successful samples costing at most four times this expectation by another use of Markov and a union bound. Fix them separately for each list. This sharpens the [fine count comparison](https://github.com/amcnamara/research-complexity/blob/48d53f07b999a61fd8c664b6237402c3bf741ce0/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-common-box/neighbors.md#the-fine-comparison) by including an estimate of the disagreement itself.

**Positive gates.** Let $A$ and $B$ count sampled outcomes $`(1,0)`$ and $`(0,1)`$ in the indicated order. The comparison is

```math
(2L-1)A\gt(2L+1)B .
\qquad (8)
```

Use $`P(u)`$ and the positive dual of $P$ on $`\overline v`$, whose value is $`1-P(v)`$. Their AND counts toward $A$ and their OR toward $`J-B`$. Compute both lists of unary thresholds by [binary odd-even merging](https://github.com/amcnamara/research-complexity/blob/7c6110c78ed9f30bf3b3d58cc8c5a6253526890b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-reverse-box/proof.md#gate-count). For each $`a_0=1,\ldots,J`$, take $`[A\ge a_0]`$ AND the threshold on $`J-B`$ corresponding to the largest integer $B$ allowed by (8) at $`A=a_0`$. OR these results. The real $b$ only determines those choices of wires. Since $`W\ge1`$ and $`LW\le2T`$, the extra cost is $`O(Jd^2)`$. OR the list outputs. This proves (6) and its size bound, including the two copies of each sampled circuit.

For the hard distributions of [the previous (14)](https://github.com/amcnamara/research-complexity/blob/48d53f07b999a61fd8c664b6237402c3bf741ce0/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-common-box/distribution.md#rare-exceptions-for-every-list), the support of $D$ on the product has probability at most $`O(d^6)T/(M+1)`$. Indeed apply that result at $`b'=(4L-1)/2`$ by the second line of (6). The last line of (6) is additional information, unavailable from a bound on the forward mass.

## An application to arbitrary labels on paired inputs

Let $`V=2^\ell`$ addresses appear as $`m=2\ell`$ raw bits, one high rail per address bit. Give each address an independent fair sign. With probability tending to one, the following holds **simultaneously** for all prescribed families, even chosen after seeing the signs. On the positive and negative classes, with arbitrary base charge $`a\ge1`$ and $M$ the minimum positive separator price,

```math
M\le R+O(d^5 T).
\qquad (9)
```

For the proof use the following counting observation, also useful with additional inputs. Write $n$ for total raw length and $`d_*=n+1`$. On the addresses take any directed graph specified independently of the signs by a circuit description of size $`c\le 2^{n+1}`$, with at most $`\exp(C_0d_*(c+1))`$ possible descriptions of that size. The rule generating the graph from the circuit is fixed and may use unbounded computation. A binary circuit on $`2n`$ bits satisfies this count by listing the gates and output. Call a graph compatible if it has no arc from a minus to a plus.

Choose a maximum matching of arcs with distinct endpoints and no loops before exposing the signs. If it has size $r$, compatibility has probability at most $`(3/4)^r`$, since the signs of all the endpoints are independent. One can also condition on balance, losing at most a factor $`V+1`$ since the central binomial coefficient is largest. A union bound over descriptions and $c$ implies, except with probability $`\exp(-\Omega(d_*))`$, every compatible graph admits a set of

```math
O(d_*(c+1))
\qquad (10)
```

addresses meeting every nonloop arc. Indeed for $`r\ge C_1d_*(c+1)`$ the probabilities are summable with this bound for large absolute $`C_1`$. Use the endpoints of a maximal matching. The probability argument counts a fixed matching per graph, avoiding a union bound over all matchings.

For (9) use $`n=m`$ and put an arc from $u$ to $v$ when $`D(u,v)=1`$ at those addresses. By (6) this graph is compatible. If $`T\ge2^m`$ or $`O(d^3T)`$ exceeds the description cutoff the bound follows directly, since $`M\le2(2^m-1)`$. Otherwise discard the addresses of (10). All remaining winning-losing pairs are eligible. Buy one separator at price at most $R$, or a constant for an empty side. Restore every discarded address with its raw minterm or exclusion clause at cost at most $m$ per address. This proves (9).

A full increasing extension accepts double highs and rejects incomplete words without a double high. The two validity masks cost $`O(m)`$ more gates. For nonconstant labels the valid points are extremal. In this control the usual counting bound already makes the full one-NOT price $`\Omega(V/\ell)`$ with high probability, since ordinary circuits of sufficiently small size have fewer than $`2^{V/2}`$ descriptions. The restriction lower-bounds that price and a positive lookup costs $`O(V)`$ gates. Thus the useful content of (9) is for the **promise with arbitrary base charge**, particularly $`a=1`$. The next control keeps the source charge even when it is small relative to $M$.
