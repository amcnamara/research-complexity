# Cancelling pairs on the printed graph

**Candidate for [sharing](../../../../../../OBLIGATIONS.md).** A circuit that names partners both ways is sufficient. There is a second sufficient condition with only a pair test at the crossing. It charges extra circuits for matching rejected names locally. The number of endpoints they leave has an exact formula, even with malformed proposals. A logarithmic bound on the number of **distinct old vertices** supporting the survivors suffices for the size comparison. When many survivors project to the same vertex, the separator still needs coverage of their physical count.

## Model

Use [the control](../../../../../../CONTROL.md) on the full binary print $X$ of width $m\ge2$ and fixed locality $K\ge2$. The source $s=0^m$ satisfies $P(s)=s$, $S(s)\ne s$ and $P(S(s))=s$. Only pairs with $S(x)=y$ and $P(y)=x$ give edges. Let $T$ be sinks and $A$ be sources other than $s$. Write $E=T\cup A$ and $`t=|E|`$. Indegree and outdegree are each zero or one and their sums agree. Thus $`|T|=|A|+1`$. Loops and isolates contribute nothing to $E$. The label of interest is the first vertex bit.

Use the [parent prices](../bit-growing-choice/transfer.md#domains-prices-and-the-width-change) at `c40eaa38f1502ad1c5944b91869e67a36e0a1338`. With $w=\lceil\log_2(m+1)\rceil$ bits per one-based address and zero padding the length is

```math
N_K(m)=m+1+2m\left(\lceil\log_2(K+1)\rceil+Kw+2^K\right).
```

For a domain $\mathcal D_m$ of source-valid prints, $W_{\mathcal D}$ prices all bits of one word of $E$ on every row, even mixed. $F_{\mathcal D}$ prices its common colour when unanimous, unrestricted otherwise. Write $F_2(M,L)$ for colour at locality two on **all** prints of width $M$ with at most $L$ answers, requiring correctness only for a valid source and common colour. Costs are minima over nonuniform Boolean DAGs, binary AND and OR, unary NOT, free constants, wiring and fan-out. Each physical gate counts once. All inputs are available from the start. No error or fresh randomness is allowed. Different optima may use unrelated circuits, witnesses and completions.

## What the helper provides

Fix a test $B_X(t_0,a)$ and keep just pairs with $t_0\in T$ and $a\in A$. Denote the resulting relation by $B$. A flag for membership in a pair is unnecessary. Write $d_v$ for the number of partners of $v\in E$. Usually $B$ is a partial matching. The calculation allows arbitrary degrees.

For each $v\in E$ use a separate copy of the same space $Y$ of $b\ge m$ bits. Store a potential partner as its old name padded injectively by zeros, so actual partners have nonzero codes. Let $C_v\subseteq Y$ be exactly the codes passing the pair test at $v$, with the sink argument first. Both ends can test a crossing and exchange roles using the two old names alone. No enumeration of $C_v$ occurs.

Two more circuits, on $X,v$ and a name, propose a forward and backward step. Keep $y\mapsto z$ in $J_v$ precisely if

* $y\notin C_v$ and $z\ne0$,
* the forward proposal at $y$ names $z$ and the backward proposal at $z$ names $y$.

Optional disable bits may suppress either proposal. Both directions of every retained edge can be tested separately using a constant number of circuit copies. The result is a partial injection. A certificate of perfect coverage of the nonzero targets is unnecessary.

## Exact number of answers

Keep the old mutual edges on root copies of the vertices. Attach a copy of $Y$ only at each $v\in E$. In a sink copy add the edge from its root to name zero and the edges $y\to J_v(y)$ where defined. In a source copy reverse these instructions. For every $(t_0,a)\in B$ add

```math
(t_0,\mathrm{code}(a))\ \longrightarrow\ (a,\mathrm{code}(t_0)).
```

At a named vertex a crossing uses an outgoing port on the sink side and an incoming port on the source side. The name specifies the partner uniquely even when several crossings touch the same copy. No such port can also be used by $J_v$. The zero input of a sink copy and zero output of a source copy are reserved for their roots.

Use a tag and zero auxiliary fields for the roots, retaining $s$ at all zeros. Loop unused encodings. At every free port propose self. A vertex with both ports free becomes a loop and one with exactly one free port gains no mutual edge. Normalizing in this way discards spurious old proposals. The distinguished source has no attached copy and keeps its old verified step, including when this step lands at an old sink. Every other old endpoint has gained its missing direction. Previously balanced roots stay balanced.

Measure directions **before** reversal and self defaults. Define

```math
I_v=\{0\}\cup\mathrm{im}(J_v),\qquad
O_v=C_v\cup\mathrm{dom}(J_v),\qquad
D_v=|O_v\setminus I_v|.
```

The incoming and outgoing sets of names are $I_v,O_v$ in this order over a sink, exchanged over a source. Both displayed unions are disjoint. Their size difference is $1-d_v$. A name with neither port is harmless. In fact one may complete $J_v$ by identity off $I_v\cup O_v$, using just the local tests. After completion **exactly** $D_v$ nonzero targets are missed. There are $D_v$ answers in the direction opposite to the old endpoint and $1-d_v+D_v$ in its original direction. Thus the physical count $L_X$ and the number $r_X$ of distinct projections are

```math
\begin{aligned}
n_v&=|I_v\mathbin{\triangle}O_v|=1-d_v+2D_v,\\[0pt]
L_X&=\sum_{v\in E} n_v=t-2|B|+2\sum_{v\in E} D_v,\\[0pt]
r_X&=|\{v\in E:n_v\ne0\}|.
\end{aligned}
\qquad (1)
```

All answers project to genuine members of $E$. In particular $L_X$ is odd and positive. The signs of the answers over an individual old endpoint can differ. The number $r_X$ can be even.

* For a partial matching leaving $`u=t-2|B|`$ free, $L_X=u+2\sum_v D_v$ and $r_X$ equals $u$ plus the number of **matched** vertices with positive $D_v$. Missing many targets over an unmatched vertex does not enlarge this support.
* If every $D_v=0$, each matched copy has a bijection from rejected names to nonzero names after the identity completion. At each unmatched copy just one rejected name lacks an image, possibly zero. This condition does not demand an explicit test for being unmatched or the identity of that exceptional name.
* A vertex of degree $d_v\ge2$ has $D_v\ge d_v-1$ and $n_v\ge d_v-1$. Extra incidences can restore answers. For instance with two sinks joined to one source, perfect routings at the sinks and a minimal deficit at the source, the sole survivor projects to that source with reversed direction.
* With no internal steps at a matched copy the root port and crossing occupy distinct names and there are two answers. Merely testing the pairs in disjoint copies fails to cancel even a perfect set of incident pairs there. With no steps at an unmatched copy there is one answer.

## Explicit partners

Suppose circuits propose a source at each sink and a sink at each source. Require reciprocal proposals and valid roles in $B$, including any additional pair check. Fixed points, the distinguished source, a wrong type and a nonreciprocal arrow are discarded. At any accepted vertex exchange zero and its partner code, restrict the domain to rejected codes and use the same transposition for inversion on nonzero targets. At every other vertex use identity on nonzero codes. Now $D_v=0$ throughout. A direct splice costs even less space. The [port argument](../bit-agreement/paths.md#a-general-fact-about-pairing-ports) replaces exactly the two unused proposals by the edge from the sink to the source. Both constructions leave just the unmatched answers. They allow cycles and arbitrary interchanges between old components, including the component of $s$.

Thus the direct splice uses an earlier fact. The new count also applies when only a pair predicate is used for crossings and the local circuits act on rejected names. If bidirectional proposals are unavailable, producing the latter circuits is an additional premise.
