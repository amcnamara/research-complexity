# A depth-independent bound for the shifted formal certificate

**Candidate.** Let $G$ be a simple graph on $n$ vertices and $m$ edges with edge connectivity at least three, fixed degree bound $\Delta$, and edge boundary at least $`h|U|`$ for every vertex set $U$ of size at most $`n/2`$, with fixed $`0\lt h\le\Delta`$. Take the [original expander family](../bt-depth/depth.md#base-estimate-and-conclusion) and give one vertex charge one and the others zero. Use the shared pool below. For all sufficiently large members, and for **each** real shift

```math
2^{-hn/12}\le\epsilon\le1,
```

the following are proposed lower bounds on the number $g$ of operation gates in **any** nonnegative arithmetic circuit for the certificate. There is no limit on depth, sharing, fan-in or type of output gate. The same asymptotic estimates hold for wires.

| Address representation | Lower bound on log-size |
|---|---|
| Redundant selectors | $`\log_2 g=\Omega(m)`$ |
| Ordinary binary selectors | $`\log_2 g\ge m\exp(-120\sqrt{\ln m})`$ |

Here $`K=\Theta(m^2)`$ is the total number of input bits. Thus the first family needs $`2^{\Omega(\sqrt K)}`$ size throughout $`2^{-c\sqrt K}\le\epsilon\le1`$ for small fixed $`c\gt0`$. The second includes the exact binary DNF from the depth-four test. These claims include ordinary depth seven. They concern prescribed shifts in the [certificate convention of Part, sections 2.1–2.2](https://arxiv.org/pdf/2611.01055v1#page=10). The minimum over arbitrary positive shifts remains open.

The argument has two ingredients. [Balanced products at two scales](dag.md) replace level-by-level expansion of gates. [The charge estimate](charge.md) controls a mixture of products of small tables without exposing all selectors. We use the ideas of the [depth-six calculation at b98083d4d](https://github.com/amcnamara/research-complexity/blob/b98083d4da4ed6462c98f0450cbef97c09066139/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-nested/direct.md) and rederive the needed estimates. No correctness verdict on that calculation is assumed.

## Family and coefficient model

Take $N$ a power of two, $`2m^2\le N=\Theta(m^2)`$. The ordinary binary family uses the least such power of two. Each edge role has its own $r$ raw bits and selects one of the same $N$ data bits. For binary words put $`r=\log_2 N`$. For redundant words put $`r=8\log_2 N`$. Decode by $`r/8`$ binary linear forms whose every nonzero combination has weight greater than $`r/8`$. The [greedy construction](../bt-nested/local.md#inner-instance) works in polynomial time. Indeed the ball of radius $`r/8`$ has size at most $`2^{r/8}(3/2)^r`$ by weighting words of weight $i$ by $`2^{-i}`$. Even taking such a ball at each element of the span of the previous rows excludes fewer than $`2^r`$ words. Deleting any at most $`r/8`$ columns preserves full row rank. Thus a fair word gives a uniform address after revealing any such subset of raw bits.

Use the same DNF in both cases, with the indicated decoding.

* For each unordered pair of distinct edge roles and each pair of raw words decoding to the same location, include a term fixing these words.
* For each vertex, each tuple of incident raw words with distinct locations, and each data pattern there violating the vertex charge, include a term fixing those words and data bits.

There are $`K=N+mr`$ bits and at most $`\binom m2 2^{2r}+n2^{(r+1)\Delta}`$ terms of width at most $`(r+1)\Delta`$. Both enumeration time and total literal cost are polynomial in $K$. Write $`c(a)`$ for the number satisfied by $a$. On a collision at least one pair term holds. On an injection the sum of the parity violations is odd, so $`1\le c(a)\le M=\binom m2+n`$ on the whole cube. Injective addresses and zero data attain one.

The required formal polynomial in $`2K`$ indeterminates is

```math
\sum_{a\in\{0,1\}^K}(c(a)-\epsilon)\prod_{i=1}^K x_i^{a_i},
```

where $`x_i^0,x_i^1`$ are distinct variables. The unshifted count and all-ones tensor have polynomial-size depth-three monotone formulas by padding unconstrained bits with unary sums. Signed arithmetic may subtract their weighted difference directly. The Boolean OR of the terms is constant one. The claim is about the cost of producing the displayed coefficients using nonnegative operations.

## A lower bound on each valid slice

Draw raw bits independently and fairly. Given the event $I$ of distinct locations, use the common raw setting and average all unused data uniformly. In the polynomial, pinning sets the selected variable of a raw bit to one and its partner to zero. Averaging sets both variables of an unused bit to one half. This gives on edge signs $`z_e=(-1)^{a_e}`$ the tensor

```math
T_\epsilon(z)=n/2-\epsilon-\tfrac12\sum_v(-1)^{c_v}\prod_{e\ni v}z_e
```

with $`c_v`$ the charge at $v$. After renaming the live bits this tensor is independent of the slice. On every slice its charge, the least possible sum of maxima of nonnegative unary products in a decomposition, obeys

```math
\kappa(T_\epsilon)\ge\epsilon 2^{hn/6}.
\qquad (1)
```

Here is the needed [Lee cut estimate, proof of Theorem 1.1](https://zenodo.org/records/24668142/files/Main.pdf#page=6), also in [the earlier proof](../bt-depth/depth.md#base-estimate-and-conclusion). Set $`d=\lceil hn/2\rceil-1\ge\Delta`$ for sufficiently large $n$. Sum normalized Walsh coefficients at cuts $`\delta(U)`$ of size at most $d$ with $`|U|\lt n/2`$, signed by $`(-1)^{\sum_{v\in U}c_v}`$. Connectedness makes these cuts distinct. The value on the displayed target is $`-\epsilon`$ by the vertex stars.

On an indicator prescribing signs on an edge set $E'$ only cuts contained in $E'$ contribute, each with magnitude $`2^{-|E'|}`$. If $`|E'|\le d`$, removing these edges leaves a component larger than half the vertices, since otherwise summing the expansions gives $`hn\le2|E'|`$. The contributing sets are precisely the unions of other components. Their signs multiply over components, so their signed sum is a product of nonnegative factors of the form one plus a sign. If $`|E'|\gt d`$ and there are $p$ components, there are at most $`2^{p-1}`$ contributions by complement pairing. We have $`p-1\le2|E'|/3`$ by edge connectivity when $`p\gt1`$, and trivially otherwise. The value is at least $`-2^{-(d+1)/3}\ge-2^{-hn/6}`$. Every unary product divided by its nonzero maximum is a convex combination of these indicators by normalizing each bit separately. Linearity proves (1).

## Choosing the two widths

Convert the input circuit to a binary DAG of $s$ nodes as in [the splitting lemma](dag.md#gate-scopes-and-size). Put $`P=2+16sN^8`$. Let $\rho$ upper-bound the probability of a given address after fixing any at most $`2\theta r`$ raw bits of its role. Choose

```math
\begin{aligned}
\eta &= \frac{h\ln 2}{4096\Delta},&
\alpha &=\eta\theta,&
\tau &=\frac{\eta\,2^{-48/\theta}}{8\rho N},&
w&=\tau N/m .
\end{aligned}
\qquad (2)
```

For redundant words take $`\theta=1/16`$ and $`\rho=1/N`$. For binary words take $`y=\sqrt{\ln m}`$, $`\theta=1/y`$ and $`\rho=N^{-1+2\theta}`$. For both choices eventually $`0\lt\theta\le1/16`$, $`1\le w\lt\alpha N/3`$ and $`1/m\le\tau^2/2`$. Indeed $\tau$ is fixed for redundant words. For binary words $`\ln\tau=-(48\ln 2+4)y+O(1)`$ since $`N=\Theta(m^2)`$.

Suppose

```math
\log_2 P\le \tau^3m/8 .
\qquad (3)
```

Apply [the splitting lemma](dag.md#recursion-and-the-number-of-labels) with thresholds $`\alpha N`$ and $w$. Pay for at most $`P^{3/\alpha}`$ coarse products. For each one, discard it if identically zero. Otherwise normalize each factor by its maximum over both its data and **all its own raw bits**. Their product of maxima is the maximum of this coarse product by disjoint scopes, at most $M$ since the nonnegative sum gives the target on all words. This argument includes collisions. Each normalized factor has the fine representation in (D), with the normalization absorbed into the weights.

Apply [the joint charge estimate (B)](charge.md#two-levels-of-products) to this one normalized coarse product. Use

```math
T=4(N/w)\log_2 P+2m .
```

By (D) this gives $`B\le T-2m`$. By (3),

```math
T/N\le\tau^2/4+1/m\le\tau^2,\qquad
\xi\le 2^{48/\theta}\rho N(2\tau+2\tau)\le\eta .
```

Since $`\alpha/\theta=\eta`$, (B) bounds its expected charge by $`2^{-m}+\sqrt2\,e^{31\eta m/2}\le3e^{16\eta m}`$. The partitions, normalizations and auxiliary labels may differ by product. The distribution of the raw words and the averaging operation on data are identical for all. Consequently subadditivity on each slice followed by expectation yields

```math
\epsilon 2^{hn/6}\le 3M P^{3/\alpha} e^{16\eta m}.
\qquad (4)
```

Since $`m\le\Delta n/2`$, the exponential on the right costs at most $`hn/512`$ in base-two logarithms. The left side is at least $`2^{hn/12}`$. Absorb $`\log_2(3M)=O(\log n)`$ to get $`(3/\alpha)\log_2 P\ge hn/24`$ eventually. Hence

```math
\log_2 P\ge\frac{\alpha h}{36\Delta}m\gt\tau^3m/8 ,
```

contradicting (3). For the strict comparison use $`\rho N\ge1`$, $`2^{-48/\theta}\le\theta`$ and $`\eta=h\ln 2/(4096\Delta)`$. In particular $`\tau\le\alpha/8`$.

Finally $`\log_2 P=O(\log(g+K+1))`$ including even unbounded fan-in, and $`\tau^3 m`$ dominates $`\log K`$. With redundancy $\tau$ is a positive constant. For plain words $`\ln(\tau^3)=-(144\ln 2+12)\sqrt{\ln m}+O(1)`$ with $`144\ln 2+12\lt120`$. This proves both stated asymptotic estimates as a candidate argument.

The first independent test should address the two different prices in (D) and the conditional ordering in (E). Paying the number of fine labels or treating all free addresses as independent while still conditioning on a valid injection would not give this argument.
