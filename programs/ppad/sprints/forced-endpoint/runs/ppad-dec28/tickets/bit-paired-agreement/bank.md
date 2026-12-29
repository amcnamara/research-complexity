# A fixed enlargement that makes the condition necessary

Here is a characterization for **all** printed inputs. The new requirement is a pair of circuits for a matching. There is no agreement promise on the inputs to those circuits.

Fix $K\ge2$ and any positive nondecreasing integer schedule $r(m)=O(\log(m+1))$. Start with every [source-valid print](wires.md#model) on $m$ bits. Add one detached edge

```math
a_v\longrightarrow b_v
```

for **every** old name $v$, including zero. A fixed tag suffices. Preserve the old graph including its distinguished source. Give all three names $v,a_v,b_v$ the projection $v$. This enlargement is fixed before any helper is chosen. In particular the endpoints of the enlarged graph include copies of old nonanswers. They cannot simply be returned.

Let $C_r(m)$ be the minimum joint price of circuits on the original print and a tagged endpoint that propose partners in both directions, pairing sinks with sources other than $s$. Use the role and reciprocity checks of [the direct splice](wires.md#explicit-partners). Require the following on every input.

1. At most $r(m)$ endpoints other than $s$ remain unmatched in the enlarged graph.
2. **Every** unmatched endpoint other than $s$ projects to a genuine old answer.

The number and locations of unmatched vertices are unreported. All gates for producing the maps are charged even if some look only at the print. One fixed fan-in-two DAG at the width suffices for the two directions, selected by a bit if desired. Measure $W_K^{\rm all}$ on the original prints for all counts. Use [the prices of the comparison](transfer.md#quantifiers-and-gate-inequality).

**Equivalence.** Polynomial $W_K^{\rm all}$ holds if and only if both $F_2(m,r(m))$ and $C_r(m)$ are polynomial. In particular, conditional on polynomial colour size for all counts, the unrestricted joint choice question is exactly whether $C_r$ is polynomial. One can take $r=1$. Under the colour hypothesis any polynomial bound for this matching task with logarithmically many survivors therefore gives one with only one survivor. There is no claim that arbitrary separators supply the matching.

## Covering all old endpoints

The baseline below needs just the original mutual proposals. Write $T$ for old sinks and $A$ for old sources other than $s$. The following table directs the *proposed new edges*, from sinks to sources.

| Condition | Pair |
| --- | --- |
| $v\in T$ | $v\to a_v$ |
| $v\in A$ | $b_v\to v$ |
| Old mutual edge $x\to y$ | $b_y\to a_x$ |
| Old isolate $v$ | $b_v\to a_v$ |

For a bank source $a_x$, an old outgoing edge from $x$ gives its partner by the third row. Absent that edge, $x$ is a sink or an isolate. For a bank sink $b_y$, an old incoming edge to $y$ gives its partner by that same row. Absent that edge, $y$ is a source or an isolate. A loop uses only the third row. Thus both directions have constant local overhead in old proposal evaluations, **every old answer is covered** and the only free bank name is $b_s$. The free name projects to zero, which is forbidden.

Suppose a joint choice circuit supplies $w\in E$. Exchange the two positive names $b_s,b_w$ in this matching. In the sink-to-source circuit relabel the argument first. In the reverse circuit relabel the output last. The result just reassigns the former partner of $b_w$ to $b_s$, leaving $b_w$ free. This works even when $w\in A$. The two new circuits use the same computed $w$ and need no traversal of old paths. [Bank.lean](Bank.lean) checks both directions and the relabelling.

With $N=N_K(m)$, multiplexing each of $O_K(m)$ addresses against the vertex costs at most $O_K(m^2+N)$ gates including the table logic. Thus

```math
C_r(m)\le C_1(m)\le W_K^{\rm all}(m)+O_K(m^2+N).
```

The colour hypothesis follows separately from joint choice by padding locality two to $K$ and taking the first output wire. This proves necessity.

## From any valid matching to choice

Use the supplied matching on the enlarged graph. Add precisely its reciprocal pairs. There is no collision with an old edge since both ports were free. The old distinguished source still satisfies all three source checks. Every survivor projects to an old answer and there is at least one by balance. This works with completely redesigned matches, including ones that leave old vertices free or connect bank vertices in cycles.

Use the labelled projections from [the comparison](transfer.md#the-smaller-set-to-encode) with $R=L=r(m)$. A template uses $O_K(m+C_r(m))$ gates after hardwiring any bits of $X$ read by the matching circuit. The enlargement takes a tag, copies of the old tables and equality and selection logic. The role and reciprocity checks need constantly many evaluations. Generate the entire locality-two print independently per label if needed. For some $M=O_{K,r}(m+C_r(m))$ with $M\ge m$, the resulting inequality is

```math
W_K^{\rm all}(m)\le
 O(m^3 R^5 16^R) F_2(M,R)
 +\big(N_K(m)+N_2(M)+C_r(m)+2^R\big)^{O_{K,r}(1)}.
```

All good prints have at most $R\le r(M)$ physical answers. When $R=1$ only $m$ calls are needed. All coordinates then belong to the same old answer. For larger $R$ the final validation uses only old incidence. This proves sufficiency without charging a gate per occurrence of its value.

## Why a description per row is insufficient evidence

Every individual row admits the reassignment above with a hardwired $m$-bit index. Even a common small evaluator for all indices is immediate. The cost of producing a suitable index on all rows is precisely the resource at issue. In this particular one-edge construction, the partner at $b_s$ followed by the **baseline** inverse gives $b_w$. Thus producing just that forward partner already pays for an old answer up to polynomial overhead. The characterization allows all matching designs, including those with no such short recovery.

There is also a precise distinction for the same one-edge change with only a **pair test**. Consider any circuit $V(X,v)$ accepting exactly one name $w$ on each source-valid print, with $w\in E$. It gives a cheap verifier for the reassigned matching. At $b_v$ for $v\ne s$ keep its baseline pair precisely when $V(X,v)$ is false. At $b_s$ accept a proposed mate if its baseline inverse is $b_v$ for a nonzero $v$ with $V(X,v)$ true. Elsewhere use the baseline unchanged. Check both roles. Conversely, from a verifier promised to describe exactly such a reassignment, test the pair of $b_s$ with the baseline mate of $b_v$ for a proposed genuine $v$. This accepts exactly the chosen name. These conversions cost polynomial size. Testing the reassignment is equivalent to verifying a unique chosen endpoint in this format. It need not deliver the partner as an output of the test.

For arbitrary matchings the table of reassignments above is only a control. A useful sufficient condition would permit a different matching on each print through a single polynomial circuit on the print and the local name. The first missing step for general colour circuits is obtaining such a matching with the small residual and valid projections, or another way of bounding joint choice. Existence of many partner pairs without the projection condition has no force here. The baseline already demonstrates that failure.
