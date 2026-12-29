# The forced endpoint bit

## Input and promise

Fix a positive integer $K$ independent of length. Vertices are $m$-bit strings, $m\ge 1$. Each output coordinate of $S,P$ is a truth table on at most $K$ named vertex coordinates. Supply the input names and tables explicitly. Charge the entire binary description length $N$, including wiring. For fixed $K$ this takes $O_K(m\log(m+1))$ bits in the usual fixed-width format. Algorithms see every bit. The colour of $v$ is its first bit.

Use only mutual directed edges $u\to v$ with $S(u)=v$ and $P(v)=u$. A loop contributes one incoming and one outgoing edge. Require $s=0^m$, $P(s)=s$, $S(s)\ne s$ and $P(S(s))=s$. Thus $s$ is a blue source. An endpoint has exactly one of the two equalities $P(S(v))=v$ and $S(P(v))=v$. Isolated vertices, loops and internal vertices never qualify. Exclude $s$ from the answers.

Promise that all remaining endpoints have a common colour $b$. A separator outputs $b$ on every promised description. Either answer is allowed elsewhere. Require polynomial time on every input, with arbitrary behaviour off promise within that bound. Never charge the separator for recognizing the promise. Fix one $K$ before ruling out every polynomial time bound.

## Why a lower bound would suffice

A path from the known source terminates because each vertex has at most one predecessor and the source has none. Any valid answer to unrestricted exact endpoint search therefore gives the promised colour on these instances. A reduction may first use unrestricted circuits. It need not preserve locality on its output if it aims only at ordinary PPAD membership of the underlying search problem. For the permissive search formulation, isolated vertices can be made self-loops using the two mutuality tests, retaining genuine edges and the known source. Keep the source convention explicit.

There is also a direct decision implication. Let $L_R$ be the language of descriptions admitting a red endpoint other than the known source. Reject malformed encodings. An $m$-bit witness and the two local compositions verify membership in polynomial time. On promised inputs its characteristic function equals $b$. Thus if no polynomial-time separator exists then $L_R$ is outside P and P differs from NP. Hardness of $L_R$ on arbitrary inputs alone would leave this implication unusable. The analogous blue certificate works for the other side of the promise. The two existential languages may intersect off promise.

## Signed identity

Let $R$ be the red vertices and $B$ the blue ones. Put $d(v)=\deg^-(v)-\deg^+(v)$. Every internal edge cancels, so

```math
\sum_{v\in R} d(v)=\#E(B,R)-\#E(R,B)=b.
```

The last equality uses the promise. Total divergence is zero, the source contributes $-1$, and only other endpoints contribute away from the source. A red source contributes negatively. Merely counting red sinks can give a different answer. The parity of the number of red endpoints also equals $b$ on the promise. These identities provide different representations of a bit. They impose no requirement that a separator explicitly construct either count.

## Cases every proposed transfer must survive

Use three-bit vertices, written as integers with red starting at four. Set unspecified successor and predecessor proposals to self, and implement each listed edge by its two matching proposals. An unused vertex can instead be isolated by setting both its proposals to zero when no listed edge reaches it and it differs from the known source. Full tables have locality at most three.

| Edges other than loops | Expected result | What can go wrong |
|---|---|---|
| $0\to 1$ | Blue | A solution need not cross the cut. |
| $0\to 4$, $5\to 6$ | Red | Two red sinks and one red source give one unit. |
| $0\to 1$, $2\to 4$, $4\to 2$ | Blue | Crossing a cut in both directions can be irrelevant. |
| $0\to 4$, $1\to 2$ | Free | Both existential certificates succeed. |
| $0\to 1$, $2\to 4$ | Free | The signed difference can equal one even when colours disagree. |

For a scalable control, keep the first bit as colour and add a separate tag selecting either a base instance or a component that flips the colour bit in both maps. On the base component leave the tag unchanged and use the original maps. On the added component keep every other bit unchanged. Use tag zero at the source. The added $2^{m-1}$ two-cycles each contribute one crossing in each direction, create no endpoint and change locality by at most a constant. Report the new locality. A lower bound derived from either raw crossing count would misclassify these examples.

These are baseline derivations for testing. They have no independent review credit.
