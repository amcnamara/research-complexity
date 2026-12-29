# What the source and the common colour force

**Result.** On every promised input the red signed cut and red endpoint parity both equal the answer. Each colour has an existential witness language in $`\mathrm{NP}`$. Ruling out every uniform polynomial-time separator at one fixed locality would separate $`\mathrm P`$ from $`\mathrm{NP}`$. That lower bound remains open.

The [mixed-input construction](mixed.md) shows why it matters which decision is charged. At locality two, both witness languages and their intersection are $`\mathrm{NP}`$-complete even using reductions whose images have a visible answer on every promised input. The hard instances can exploit the freedom to answer either way.

## Mutual edges

Use the [control at the starting revision](https://github.com/amcnamara/research-complexity/blob/2139d0d6124d90480ecb0406e0071046c1f85062/programs/ppad/CONTROL.md). Fix $`K\ge 1`$. Vertices are $`V=\{0,1\}^m`$ for $`m\ge 1`$. Let $`s=0^m`$, let $`w(v)`$ be the first bit, and write $R$ for red (one) and $B$ for blue (zero). An edge $`u\to v`$ requires **both** $`S(u)=v`$ and $`P(v)=u`$. Thus

```math
o(v)=[P(S(v))=v],\qquad i(v)=[S(P(v))=v],\qquad d(v)=i(v)-o(v).
```

There is at most one edge in each direction at a vertex. The tests are its outdegree and indegree, respectively. An endpoint passes exactly one. Sources have $`d=-1`$ and sinks have $`d=1`$. A loop passes both tests and an isolate passes neither. With both tests true a non-loop vertex is internal to a path or belongs to a cycle.

Require $`P(s)=s`$, $`S(s)\ne s`$ and $`P(S(s))=s`$. The first two imply $`i(s)=0`$, and the last implies $`o(s)=1`$. Starting there, a first repeated vertex would either give the source an incoming edge or give a later vertex two distinct predecessors. Finiteness therefore gives a different sink. In any weak component, following unique edges forward and backward likewise gives a path, a cycle (including a loop), or an isolate. No further path can attach to a cycle. Every nontrivial path contributes one source and one sink. Hence the total number of endpoints other than $s$ is odd and positive. All are eligible witnesses, even in other components.

## Signed and unsigned counts

For any integer weight $w$ on vertices, counting the head once positively and the tail once negatively gives

```math
\sum_{v\in V}w(v)d(v)=\sum_{u:\,P(S(u))=u}\bigl(w(S(u))-w(u)\bigr).
```

Each term on a path telescopes to its terminal minus initial weight. Cycles telescope to zero. The constant weight one gives $`\sum_v d(v)=0`$. If every endpoint except $s$ has weight $b$, subtract the constant weight $b$ to get the exact dependence on the distinguished vertex,

```math
\sum_v w(v)d(v)=(w(s)-b)d(s).
```

This identity still holds with an invalid source and even with no other endpoint. For the red indicator and a valid blue source the right side is $`(0-b)(-1)=b`$. In particular, with $`E(X,Y)`$ the edges from $X$ to $Y$,

```math
D=\sum_{v\in R}d(v)=\# E(B,R)-\# E(R,B)=b.
```

Let $q$ and $p$ count red sinks and red sources. On **every** well-formed instance, $`D=q-p`$ and the red endpoint count is $`q+p=D+2p`$. Thus its parity is $b$ on promise. Merely counting red sinks overcounts the signed value by $p$. The [small cases](checks.md) show why the converse fails even when both statistics look correct.

## Total verification and the separator

The input is a complete binary description of $S$ and $P$, including every wire. Each of the $`2m`$ output records gives at most $K$ coordinate names and its full truth table. For example, use a self-delimiting binary dimension, fixed arity and index fields for the given $K,m$, and fixed slots padded to $K$ names and $`2^K`$ table bits. Check field lengths, range, declared arities, padding conventions and exact end of input. This illustrates the usual format, and the proof works with any such polynomially parseable explicit layout. The printed length $N$ satisfies $`2m\le N=O_K(m\log(m+1))`$ on well-formed inputs. Compare a claimed dimension to the available record space **before** allocating or looping over it, even on malformed input.

Let $A$ be the polynomial-time test language of well-formed descriptions satisfying all three source checks. For $`c\in\{0,1\}`$ define

```math
L_c=\{x\in A:\exists v\in\{0,1\}^m,\ v\ne s,\ w(v)=c,\ i(v)\ne o(v)\}.
```

Use $`L_R=L_1`$ and $`L_B=L_0`$. The verifier rejects malformed descriptions, then invalid sources, then any witness of wrong length, origin or wrong colour. It computes both compositions at the **same** witness and checks exclusive-or. A constant number of full map evaluations suffices including the source tests. Even scanning a stored argument for each coordinate name costs polynomial time, for example $`O_K((N+1)^3)`$ bit steps on multiple tapes with binary counters. The witness has $m$ bits. There is no test of agreement in either verifier.

| Description | Red witness | Blue witness | Required bit |
|---|---|---|---|
| Malformed | No | No | Free |
| Well formed, invalid source | No | No | Free |
| Valid, blue only | No | Yes | Zero |
| Valid, red only | Yes | No | One |
| Valid, mixed | Yes | Yes | Free |

Existence gives $`L_R\cup L_B=A`$. Put $`M=L_R\cap L_B`$. The promised sides are $`A\setminus L_B`$ and $`A\setminus L_R`$, respectively red and blue. For any total Boolean answer with acceptance set $C$, exact separation is equivalent to

```math
A\setminus L_B\ \subseteq\ C\cap A\ \subseteq\ L_R.
```

In fact $`L_R=(A\cap C)\cup M`$ and $`L_B=(A\setminus C)\cup M`$ for every such separator. On mixed inputs the characteristic function of $`L_R`$ and the complement of that of $`L_B`$ give opposite legal answers.

**Sufficient lower bound.** Fix one $K$ first. For every single deterministic machine and every polynomial time bound in $N$, show either that some binary input violates the time or Boolean output requirement, or that a promised input receives the wrong bit. Equivalently, every polynomially clocked deterministic Boolean machine must err on some promised input at this same $K$. The machine sees the entire description, may share arbitrary intermediate results and needs zero error only on promise. Its constants and exponent may depend on $K$. There is no advice or randomness.

If $`\mathrm P=\mathrm{NP}`$, the red verifier language has a deterministic polynomial-time decider on **all** inputs. This supplies exactly such a separator. Complementing a blue decider also works. Thus the stated exclusion implies $`\mathrm P\ne\mathrm{NP}`$. No promise recognition, search completeness, path traversal or required computation of $D$ is used. Hardness under reductions entering $M$, a fixed exponent, or the cost of one prescribed extension does not establish the exclusion.

[Verification, comparisons and scope](checks.md) · [Locality-two control](mixed.md)
