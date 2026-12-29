# Direct influence can survive every original deletion round

Here is one family in the surviving regime. At success $2/3$ with public binary tables and a unique answer its adaptive costs for either output are

| Single observation | Depth |
|---|---:|
| One map bit at an arbitrary word | $`\Theta(m)`$ |
| Both maps on one arbitrary word | $`\Theta(1)`$ |
| One printed bit | $`\Theta(m\log m)`$ |

Every varying record reads a position that survives **forever** under [deletion by essential inputs](../bit-random-depth/peeling.md) at `24b52e0d48494438ab33b6cf4572a1ef458fafb7`. On one intact instance, changing any of linearly many different surviving dependencies can change the colour. A second record changes to keep the use cap. Its value at every mutual test on the path is forced to zero. There is no separate copy component added to inflate the count.

## Records

Use the single-cycle idea of [bit-bounded-unary](../bit-bounded-unary/wires.md) and its [aligned offsets](../bit-bounded-unary/costs.md#printed-names) at `731db365827c149f2fdf31544c79d83bf3826cdd`. We need a new placement of the remaining uses and **swaps** of pairs of addresses.

Let $s$ be a power of two at least two. There are $2s$ offsets $b$ from zero to $2s-1$ and $2s$ labels $i$. Of the labels, $s$ are live and $s$ are dead, with public indicator $`\lambda_i`$ equal to one on the live labels. Split the offsets by parity of Hamming weight. Take a bijection $\gamma$ from labels to offsets sending live labels to even offsets. Take a bijection $\beta$ from offsets to labels sending even offsets to live labels, so that $`\beta\gamma`$ on the live labels is a single cycle. Use these maps on the intact input. A changed input will only change $\gamma$.

The positions are $`w_b,r_i`$ and distinct private zeros $`a_b,c_i,e_i`$, the latter only for dead $i$ in the case of $`e_i`$. Both maps have constant-zero output at all private zeros. With $x$ the supplied word use

```math
\begin{aligned}
S_{w_b}(x)&=x_{r_{\beta(b)}},&
P_{w_b}(x)&=x_{w_b}\land x_{a_b},\\[0pt]
S_{r_i}(x)&=\lambda_i\oplus(x_{r_i}\land x_{c_i}),&
P_{r_i}(x)&=\begin{cases}
x_{w_{\gamma(i)}}&\lambda_i=1,\\[0pt]
x_{w_{\gamma(i)}}\land x_{e_i}&\lambda_i=0.
\end{cases}
\end{aligned}
```

The width is $m=9s$ with $8s+5s=13s$ reads. Each $`w_b`$ and $`r_i`$ has exactly two uses, each auxiliary one. All arguments are essential on unrestricted words. Every record at a $w$ or $r$ position has an input among the $4s$ such positions, in each direction. Thus all $4s$ remain under the original deletion rule for any number of rounds. In contrast the [refined restriction](face.md#restrict-the-tables-as-well-as-the-names) fixes the private zeros at the first round. At the second round every $w$ loses its predecessor dependence and every $r$ its successor dependence.

## Every edge

On a mutual pair $`x\to y`$ the zeros vanish on both sides. Hence $`x_{w_b}=0`$, $`y_{r_i}=\lambda_i`$ and $`y_{w_b}=x_{r_{\beta(b)}}`$. Put $`R_i=x_{r_i}`$. The remaining necessary and sufficient conditions are

```math
R_i=\lambda_i\land R_{\beta(\gamma(i))}.
```

On the intact cycle $R$ is zero or $\lambda$. This gives the path $`0\to U\to V`$, where $U$ contains precisely the live label bits, and $V$ contains them and the even offset bits. Put $`w_0`$ first, so $U$ is blue and $V$ red. In particular $P(0)=P(U)=0$ and $S(0)=U$.

Swap $\gamma$ at one live label and one dead label, breaking the live cycle by sending one arrow to a dead label. Every live orbit reaches a dead label, and a dead bit of $R$ must vanish regardless of its outgoing arrow. Only $R=0$ is now possible, giving just $`0\to U`$. In both cases these are all edges, with one endpoint besides the source. The first proposal remains valid. The changed live record distinguishes $P(V)$ from $U$ in the broken case, and the changed dead record reads zero on $V$ by its private gate. If a direct role for a surviving dependency is required, it is exactly this bit of $P(V)$.

## The print and a fixed distribution

Give $`w_0`$ physical name one and each $`w_b`$ for $`b\ne0`$ physical name $2s+b$. Let the labels fill the remaining names up to $4s$. Give all private zeros larger names. The names within every record are sorted and the two tables of a swapped pair keep their respective orders and arities.

For each nonzero even offset, choose any one of its $`q=\log_2(2s)`$ low digits and flip it, reaching an odd offset. Swap $\gamma$ at the two labels using these offsets. Neither offset is zero. Exactly **two** print digits change, the same digit in the first name of those two predecessor records. The $`(s-1)q`$ sets of two digits are pairwise disjoint. A particular offset and digit determine the other offset, including when starting on the dead side.

Give the intact instance mass $1/2$ and otherwise choose a uniform swap from this list. On the intact branch any fixed deterministic tree of depth $t$ in printed bits can touch at most $t$ of the changed pairs. The others yield exactly the same branch by induction. If the answer there is red the error mass is at least $`(1-t/((s-1)q))/2`$, and answering blue costs at least $1/2$. The argument applies to every fixed tape and thus also to a randomized tree with an arbitrary input-independent tape. This proves the printed lower bound, since per-input error at most $1/3$ implies the same average bound. Reading all $`N=2m(6+2\ell)`$ bits suffices.

For map-bit observations use the very same distribution. Each probe on the intact branch can touch at most $q$ swaps, because a single requested output record has at most $q$ neighbours in the list. This holds for inconsistent assignments to all private zeros. The analogous lower bound is $`(1-t/(s-1))/2`$. The two words $S(U)$ and $P(S(U))$ suffice at cost $2m$ map bits or two whole observations. Zero whole observations cannot distinguish the colours, which have equal probability and the same public tables. The lower bounds also apply to full search since the full answer determines its first bit.

Padding the largest fitting scale by zero rows keeps $`s=\Theta(m)`$, preserves the affected low digits and leaves a linear number of survivors and colour-sensitive live rows. Every path here is short. This comparison shows a gap on a shared surviving family, without claiming that its linear map-bit cost is the worst possible across the class.
