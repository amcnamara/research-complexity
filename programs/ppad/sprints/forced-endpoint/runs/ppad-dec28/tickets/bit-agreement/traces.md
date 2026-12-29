# Agreement for circuit End-of-Line with a linear number of bits per vertex

**Promise obligation.** Take the decision version of **Unique-End-of-Line** that asks for a specified bit of its unique answer. More generally, give a Boolean circuit $L$ and ask for its common value on *all* other endpoints of an exact End-of-Line instance. There may be exponentially many endpoints. A deterministic polynomial-time map to the [forced endpoint bit](../../../../../../CONTROL.md) preserves the two sides and the number of answers of each colour, even on mixed instances. Here is a first proof at a fixed locality. It also gives the intermediate representation for reducing the locality to two.

## Source and cost

On $n\ge 1$ bits take arbitrary acyclic fan-in-two circuits $S,P,L$ with $n,n,1$ outputs. The known source $s=0^n$ satisfies $P(s)=s$, $S(s)\ne s$ and $P(S(s))=s$. Edges are mutual proposals, including loops. Write

```math
o(x)=[P(S(x))=x],\qquad i(x)=[S(P(x))=x],\qquad z(x)=[x=s],\qquad \ell(x)=L(x)\land\neg z(x).
```

The answers are $x\ne s$ with $o(x)\ne i(x)$. At least one exists by finiteness and the degree bound. The yes and no sides require every such $L(x)$ to be one and zero respectively. No advice, randomness, error, promise test or choice of a preferred component is available. Both descriptions are public, including every index and table. The bit version sets $L(x)=x_j$ with the requested coordinate $j$ in the input.

For comparison, [Ghosh, Goldberg and Hollender, v1, Definition 2.7, p. 8](https://arxiv.org/pdf/2612.13114v1#page=8) use the disjunction of failures, with the incoming failure excluded at zero. Their graph convention sets missing pointers to self. In that convention the nonzero solutions coincide with our endpoints. Even on raw proposals, if zero has a mutual outgoing edge, every exact answer is a disjunctive answer. Under uniqueness there is therefore exactly one exact answer and it is the same vertex. If only $P(s)=s\ne S(s)$ is required syntactically and $P(S(s))\ne s$, the disjunction accepts zero. Under uniqueness its requested bit is then zero. This case is detectable by evaluating the circuits at the source and maps to the single blue edge $00\to01$ with other proposals self. The bijection below concerns the source-valid exact convention.

Let $r$ be $n$ plus the total gate count. Use a topological gate list with explicit output pins. Build one circuit of $h=O(r)$ wires containing the inputs, the three outputs and the displayed tests. Copies for the two compositions and balanced trees for the equality tests cost $O(r)$ wires. Its depth $D$ is $O(r)$ and can be $O(d+\log(n+1))$ for original maximum depth $d$. Constants can be unary gates ignoring an input. Let $A(x)$ denote the full trace, including input layer zero. A prefix $A_{\le j}(x)$ through depth $j$ has zeros in the unused positions. Depth $-1$ means empty.

## A graph with local tests for valid words

Use two $h$-bit registers, a three-valued tag and a clock with bits $c_k=[k\le j]$ for $0\le k\le D$. Each row below specifies an entire word. Write $x\to y$ for a mutual edge in the source.

| Tag | Clock index | Left | Right | Condition |
|---|---|---|---|---|
| $H$ | $-1$ | $A(x)$ | zero | Any $x$ |
| $F$ | $-1\le j\le D$ | $A(x)$ | $A_{\le j}(y)$ | $o(x)=1$, $y=S(x)$ |
| $R$ | $-1\le j\le D$ | $A_{\le j}(x)$ | $A(y)$ | $i(y)=1$, $x=P(y)$ |

These are exactly the words passing $O(h)$ constant-local tests. Check the tag, adjacent clock bits for a prefix of ones and the empty clock at $H$. In a full register check each gate against its at most two parents. In a partial one check each absent bit is zero, each present input is the indicated output of the opposite full register, and each present gate agrees with its parents. Check the degree flag on the full side and the blank right register at $H$ where applicable. Induction on depth proves the table, since the flag certifies the inverse direction even before the opposite input is present. No global conjunction needs to be computed by a coordinate.

Replace each edge by the path

```math
H(x)\to F_{-1}(x)\to\cdots\to F_D(x)\to R_D(y)\to\cdots\to R_{-1}(y)\to H(y).
```

There are $2D+5$ steps. The full register determines the edge at every interior word, including with empty prefix. At the middle both registers coincide across the change of tag. They represent a mutual pair by the two degree tests. Thus these paths have disjoint interiors. Loops become cycles. At a hub the incoming and outgoing flags are $i(x),o(x)$, and the source indicator is $z(x)$. At interior words the three flags are $1,1,0$. They are constant-local functions on valid words.

For the forward map follow this diagram. For the backward map reverse it. On an absent port stay at the hub. Leaving or entering a hub just copies the full register to or from the indicated side, with the other side blank. Growing a prefix shifts the clock right with a leading one. Shrinking shifts left with a trailing zero. The new bit at each position is zero if absent and otherwise given by the same input or gate rule as in the tests. When growing, all its parents are already present. At the middle keep the registers and clock. These instructions use only the tag, clock ends, the relevant hub flag, a constant number of neighbouring clock bits for the requested layer, and constantly many fixed data positions per output. In particular, selecting a gate by a binary address is unnecessary. Extend arbitrarily on unused tag codes by a fixed default. The functions and each legality test have bounded fan-in descriptions of constant depth and $O(h)$ total size.

## Enforcing every test on both sides of every edge

For each failed-test bit $b$ use a distinct three-bit register $(a,u,v)$, updated identically by both maps using [Lee, v1.0.0, Lemma 3.1, p. 9](https://zenodo.org/records/25293698/files/Main.pdf#page=9),

```math
T_b(a,u,v)=(b,a\land\neg v,u).
```

On a mutual pair with failure bits $b,b'$ the original register must equal

```math
T_{b'}(T_b(a,u,v))=(b',b\land\neg u,a\land\neg v).
```

The second coordinate forces $b=u=0$. Exchanging ends forces $b'=0$ and the other middle bit zero. The remaining bits at both ends vanish. Conversely, passing tests with zero registers leave them zero. This excludes even a single incident mutual edge at any corrupt word. The two proposals on the data ignore these registers.

A missing port that proposed self is never mutual if the opposite port exists. Where both are missing it yields a loop and no endpoint. Hence every non-source endpoint is exactly a hub with zero added registers, and its orientation is unchanged. Put the left $\ell$ wire first. Conjugate both maps by bitwise XOR with the full encoding of $H(s)$, whose first bit and input field are zero. This permutes the mutual graph, preserves the colour and gives $P'(0)=0$, $S'(0)\ne0$, $P'(S'(0))=0$ because the known hub had no incoming edge and had the first forward step. A bit permutation and fixed XOR only change table entries and names. Projecting the left input bits decodes every answer. Encoding an answer just evaluates one trace.

There are $O(r)$ data, clock and check bits in all. Each output has at most an absolute constant number of arguments. Enumerate its local input patterns, printing their values and the binary coordinate names. For $m=O(r)$ bits this gives $O(r\log(r+1))$ bits, including both maps, with uniform polynomial construction time in the input list length. The result is linear in a fixed-width source format using $\Theta(\log(r+1))$ bits per gate or output reference. High input occurrence is allowed. No part of this argument charges time for traversing a path.

## What agreement buys

* Both unique-answer sides occur already at $n=2$ with a single edge $00\to01$ or $00\to10$ and the first-bit label. With $n=3$ take $0\to1,2\to3$ for blue or $0\to4,5\to6$ for red. In all examples other pointers default to self. The detached source and sink both count.
* In contrast, $00\to01,10\to11$ gives a blue reachable sink and two red answers. This is minimal for a detached path of positive length, since disjoint nontrivial paths require at least four vertices. It remains mixed after encoding. A promise only about the reachable answer does not justify this transfer.
* More generally any promise decision presented by an exact circuit End-of-Line instance and a polynomial-size, uniformly produced circuit decoding the correct bit from **every** answer maps to the same fixed locality. Conversely, substituting gates for the constant-size tables gives the original presentation with the first coordinate as decoder. A polynomial-time separator would transport through the map with its preprocessing cost plus the separator time on $O(r\log(r+1))$ bits. This proves no lower bound for that presentation and gives no way to force agreement for an arbitrary search task.

This is structural evidence for `promise`. The signed or parity representation and any lower bound for it are unnecessary. The local tests and explicit flags above will allow the locality to be set to two without storing the entire trace separately at each original depth.
