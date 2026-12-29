# Preserving every endpoint colour with linear state width

**Candidate for the promise obligation.** Take two explicit fan-in-two Boolean circuits on $`n\ge1`$ input bits with $n$ outputs apiece. Write $`s=n+g_S+g_P`$ with $g$ counting gates. Require $P(0)=0$, $`S(0)\ne0`$ and $P(S(0))=0$. A third circuit of $`g_C`$ gates supplies a bit $C(x)$, which can just be the first input. Put $`L_0=s+g_C+1`$.

There is a uniform polynomial-time transformation to the [same exact model](../../../../../../CONTROL.md) with **at most two named inputs per output**, $`M=O(L_0)`$ state bits and $`O(L_0\log(L_0+1))`$ printed bits. The non-distinguished endpoints correspond bijectively, preserving source versus sink and carrying $C(x)$ in the first coordinate. The decoder for the old name is a list of wire projections. The claim holds on mixed instances as well. In particular taking the first bit for $C$ addresses the Exact-EOL part of [Lee, §8, item 5](https://zenodo.org/api/records/25293698/files/Main.pdf/content#page=20). We make no claim about Leaf or priority.

The [earlier comparison](comparison.md) explains why the decision transfer with **quadratic** width already follows from Lee. To reduce the width, first subdivide edges using a single pair of registers in the style of [Rubinstein, Theorem 5.2](https://arxiv.org/pdf/1606.04550v2#page=22). Leave legality as separate tests. Only then apply [Lee, Lemmas 3.1–3.4 and Theorem 4.1(1b)](https://zenodo.org/api/records/25293698/files/Main.pdf/content#page=9), grouping gates of equal depth. The second circuit has *constant depth* because no gate needs to aggregate the tests. Below is a direct proof including the two changes to those constructions.

## 1. An intermediate graph on a locally checked domain

A domain $D$ of words is given by an AND of tests, each reading at most a universal constant number of coordinates. On $D$, flags $o,i$ say whether there is an outgoing or incoming edge. Functions $F,G$ give the corresponding neighbour when the flag is set. We require

```math
\begin{aligned}
x\in D,\ o(x)=1&\ \Longrightarrow\ y=F(x)\in D,\ i(y)=1,\ G(y)=x,\\[0pt]
y\in D,\ i(y)=1&\ \Longrightarrow\ x=G(y)\in D,\ o(x)=1,\ F(x)=y.
\end{aligned}
```

A flag $r$ on $D$ identifies the distinguished source $t$ only. All these functions, including each coordinate of the maps, will be constant-local. Outside $D$ their values are immaterial. At a missing port take the self proposal. These are specifications on valid words. Testing membership globally in a map output would defeat the construction.

### Encoding an edge

For the input graph let $O(u)=[P(S(u))=u]$ and $I(u)=[S(P(u))=u]$. Build one trace $H(u)$ of length $`L=O(L_0)`$ consisting of the input followed by the gate values, in topological order. Include outputs for $S,P,O,I$, the test $[u=0]$ and $`C(u)[u\ne0]`$. This uses a constant number of copies of the supplied circuits and linear-size comparisons. Denote the first $j$ entries, padded to length $L$ with zeros, by $`H_j(u)`$. Write $`H_0(u)=0^L`$.

Use $3L+1$ bits in two $L$-bit registers, a phase bit and a counter $`1^j0^{L-j}`$. The following list **defines** $D$, using $`0\le j\le L`$.

| Name | First register | Second register | Condition |
|---|---|---|---|
| $`A_0(u)`$ | $H(u)$ | $`0^L`$ | Every $u$ |
| $`A_j(u)`$ for $`j\gt0`$ | $H(u)$ | $`H_j(S(u))`$ | $O(u)=1$ |
| $`B_j(v)`$ | $`H_j(P(v))`$ | $H(v)$ | $I(v)=1$ |

For each mutual edge $`u\to v`$, insert the chain

```math
A_0(u)\to A_1(u)\to\cdots\to A_L(u)\to B_L(v)\to B_{L-1}(v)\to\cdots\to B_0(v)\to A_0(v).
```

These are all edges. At the join both registers agree because $v=S(u)$ and $u=P(v)$. At the last step exchange the registers. The reverse step exchanges them back. For an original loop the chain returns to the same word. Isolated names remain isolated. Each intermediate name is internal on exactly one chain since its full register and phase specify the original edge. The only possible endpoints are $`A_0(u)`$ and have flags $O(u),I(u)$. Take $`t=A_0(0)`$.

### Locality audit

* Check each adjacent counter pair for monotonicity. Use the phase, first and last counter bits for the boundary cases. Verify each gate in the full register against its at most two inputs. For the partial register require zero at inactive positions, and the same gate equation at active positions. An active input is compared with the corresponding output wire of $S$ or $P$ in the full register. Check the table's flag conditions separately. There are $O(L)$ tests of constant arity. Induction on wire order proves that their conjunction gives exactly the displayed list, including partial names.
* Shifting the unary counter by one uses adjacent bits and end constants. To grow a register at position $k$, the neighbouring counter bits identify $j=k-1$. Compute the new bit from two earlier wires or the designated input source. Shrinking clears the old last position. The other positions copy. The exchange at $j=0$ is coordinatewise. The direction, phase, zero and full cases, and the flags at $`A_0`$ select among constantly many such rules. No selector reads a variable address. These rules define total local functions by any fixed priority on inconsistent tests.
* On $`A_0`$ the marker $r$ is the stored zero test. Elsewhere it is false. The port flags are both true away from $`A_0`$. On valid words all rules have the two inverse properties above. XOR by the known word $t$ puts the distinguished source at zero without changing any locality. Its input and colour fields were already zero, so those fields still read the intended values at all $`A_0`$ words except that the excluded original source carries zero.

## 2. From a locally checked domain to locality two

Let the intermediate word length plus the number of tests be $`W=O(L_0)`$. Use the just-normalized $t=0$. Build a fan-in-two circuit on a word $x$ for $F,G,i,o,r$ and one output **per failed test**. Its trace has $h=O(W)$ wires and depth $d=O(1)$, by the constant arity bounds. Each output can use its own constant-size formula. Inputs have depth zero and a gate reads only lower depths. Use a dummy gate where needed for constants. The conjunction of all tests is absent from the circuit.

Write $J(x)$ for the trace XOR its value at zero. Implement this by changing each gate's two-input table to undo the two parent masks and XOR its output mask. Every shifted gate now maps zeros to zero. Inputs are unchanged. Thus $J(0)=0$, the shifted $i$ and failure flags retain their values, and the shifted $o,r$ are complemented. In particular an active valid word is the root exactly when its shifted $r$ is zero.

### A single update per output bit

Let $`J_j`$ denote the restriction to depths at most $j$, with $`J_{-1}`$ empty. Allocate disjoint slots with one activity bit each. In the following table $X,Y$ denote trace registers, not additional vertex names.

| Slot | Data fields when canonical |
|---|---|
| $U$ | None |
| $Z$ | $X=J(x)$ and a bit $z=r(x)$ |
| $`T_j`$, $`-1\le j\le d`$ | $X=J(x)$ and $`Y=J_j(F(x))`$ |
| $`E_j`$, $`-1\le j\le d`$ | $`X=J_j(G(y))`$ and $Y=J(y)$ |

The target order of active slots along a chain is

```math
U\to Z,\qquad Z\to T_{-1}\to T_0\to\cdots\to T_d\to E_d\to\cdots\to E_0\to E_{-1}\to Z .
```

Inactive fields must vanish. The successor writes in the displayed direction and the predecessor writes in reverse. All writes are simultaneous. One **refresh** of a register copies its input wires and writes each gate from its two old parents with the shifted table. A refresh with **supplied inputs** instead writes each input from one designated output wire of the other old full register, unshifted using its known mask and ANDed with the sending activity. This gives $F(x)$ or $G(y)$ on a canonical active sender. It gives zero on an inactive zero sender. This operation reads at most two bits per coordinate. In particular, gates never read a value newly written in the same step.

For ordinary links copy the activity bit in each direction and use these rules.

1. Between $`T_j,T_{j+1}`$ refresh $X$ and refresh $Y$ with inputs supplied by $F$ of the old $X$, in **both** directions. Write only depths of the destination prefix. Even when growing, all parents are present because one entire depth is added.
2. Between $`E_{j+1},E_j`$ refresh $Y$ and refresh $X$ with inputs supplied by $G$ of the old $Y$, in both directions.
3. From $`T_d`$ to $`E_d`$ refresh $X$ and refresh $Y$ with inputs from $F$ of $X$. In reverse refresh $Y$ and refresh $X$ with inputs from $G$ of $Y$.

The remaining writes follow explicitly. Denote activity by $a$ with a slot subscript. A tilde on a flag means its shifted wire taken from the specified register. Products act bitwise.

* Successor into $U$ writes zero. Into $Z$ it writes activity $`a_U\lor a_{E_{-1}}`$, marker $`z=a_U`$ and a refresh of the final $`E_{-1}`$ register $Y$. Into $`T_{-1}`$ it copies the activity and $X$ of $Z$, masking each bit by $`\neg\widetilde o_Z`$.
* Predecessor into $U$ writes $`a_U\lor z`$. Into $`E_{-1}`$ it copies the activity and $X$ of $Z$ into the activity and $Y$, masking each bit by $`\widetilde i_Z`$. Into $Z$ it copies the activity of $`T_{-1}`$, refreshes that slot's $X$ and writes $`z=a_{T_{-1}}\land\neg\widetilde r_{T_{-1}}`$.

No output in this list depends on more than two inputs. For example the two sources feeding the activity of $Z$ need no data multiplexer since the root trace is zero.

### Enforcing the tests on both ends

Forbid each pair of simultaneous activities, each nonzero data bit in an inactive slot (including $z$), and each failed test wire in the designated full register of an active slot. This means $X$ in $Z,T$ and $Y$ in $E$. Also forbid activity in $T$ when its shifted outgoing flag is one and in $E$ when its shifted incoming flag is zero. Every bad predicate reads at most two bits.

For each such predicate of value $b$, append a separate triple. In both maps update it by Lee's rule
$`(p,q,w)\mapsto(b,p\land\neg w,q)`$.
For a reciprocal pair the two successive updates with values $b,c$ must restore the initial triple. In particular $`q=b\land\neg q`$, so $b=q=0$. Apply the same argument starting at the other end to get $c=0$ and the other middle bit zero. The first and last bits on each side are now zero. Conversely zero triples are preserved when both tests pass. This is the two-step check in [Projection.lean](Projection.lean).

### Exhausting mutual edges

First suppose there is a mutual edge. By the preceding check both ends have all triples zero, at most one activity, and no data outside it. The all-zero word before the final conjugation is a loop. It cannot touch another vertex. Thus any other mutual edge has one active slot at each end. The activity rules force one of the displayed links. The self proposal at $U$ cannot give an incoming edge since no successor writes activity there.

On a pair of refreshed full registers the inputs agree and induction in depth forces both copies to be the correct shifted trace. The same argument works with one masked copy and one refresh because reciprocity with activity on both sides forces the mask to pass. For two consecutive $T$ slots this first fixes $X$. The supplied inputs now fix the common part of $Y$ and each higher depth follows from lower depths in the opposite register. The extra depth on the longer side follows last, including the first input layer when the other prefix is empty. The $E$ argument fixes $Y$ first and then $X$. At the join, input copy in one direction and supply in the other force common words $x,y$. Depth induction fixes both full traces on both sides, **then** the supplying equations imply $y=F(x)$ and $x=G(y)$. This avoids presupposing that the output wires used to supply inputs were correct.

On $`Z\to T_{-1}`$ the reverse write forces $z=r(x)$. On $`E_{-1}\to Z`$ the marker is zero and the incoming flag is true, excluding the root. On $`U\to Z`$ the trace is zero and $z=1$. Thus no inconsistent marker survives. Every full register required to pass the domain tests indeed describes a member of $D$. Every $T$ names an outgoing word and every $E$ an incoming word. This also covers reciprocal edges entirely between intermediate slots.

Conversely for each edge $`x\to y`$ of $D$ the table gives the entire chain from $Z(x)$ through the $T$ and $E$ slots to $Z(y)$, with all other fields and triples zero. The inverse properties give both input supplies at the join. All displayed writes match in both directions and every test passes. Each intermediate slot forced by the preceding paragraph therefore has *both* incidences, even when first seen away from the root path. The extra edge $`U\to Z(0)`$ is reciprocal, and $`P^*(U)=U`$. Thus $Z(0)$ is internal. At every other $Z(x)$ the two incidence flags are exactly $o(x),i(x)$. No remaining name is an endpoint.

XOR by the word containing only $`a_U=1`$ and conjugate both maps. This makes the source zero with the required three properties. Move the colour field in the input part of $Z$ to coordinate one (first in the printed order) by a permutation. Neither operation increases locality. The original input fields there recover $u$ at the images of $`A_0(u)`$. The map sending $u$ to the renamed $`Z(A_0(u))`$, with the first-stage XOR understood, is injective even on all names and computable by evaluating the two traces. It sends the excluded name to an internal vertex. The incidence proof yields the claimed bijection, even for disconnected components, with exact preservation of each non-distinguished sign.

### Size and scope

Each old edge has become $2L+2$ first-stage edges and each of those takes $2d+5$ final edges, besides the single new source edge for the whole graph. This length counts subdivisions only. The width comes from simultaneous storage. There are $2d+6$ slots, at most $2h+2$ bits per slot before checks, and $`O(d^2+(d+1)W)`$ bad predicates. The three extra bits per predicate leave linear width since $d$ is an absolute constant. Without local tests an AND for membership or a fresh comparison of the entire word with zero could invalidate this count. No fan-out bound is used. The first layer supplies the root marker and the local flags, and each test is enforced separately.

All circuits, masks, offsets and test lists are generated by linear-size lists with fixed templates or bounded-arity truth tables. Evaluate each zero trace once in topological order. For example, under fixed-width binary gate indices one can number the lists by repeated scans, find parents by index, and generate a row by scanning for the relevant gates and masks. Even allowing a full scan per dependency on each of $`O(L_0)`$ passes over the rows takes $`O(L_0^4)`$ bit operations with sequential lists of length $`O(L_0\log(L_0+1))`$, a loose uniform bound. There are $2M$ final output rows, each with at most two indices of $`\lceil\log_2(M+1)\rceil`$ bits, a bounded-length arity field and at most four table bits. Construction and decoding require no path traversal or promise recognition. This is a structural comparison of representations. It supplies neither a time lower bound nor a reduction of general multivalued search to the promised bit.

## Checks and limits

[Layers.lean](Layers.lean) proves reciprocal correctness by depth for two prefixes that differ by at most one layer (`both`), the copy and refresh boundary (`pass`), and the two input equations at the middle link (`join`). It assumes ordered gates, honest evaluation on canonical traces, the indicated input and gate writes, and correctness of the designated output wires on honest traces. Run the file with the toolchain in `lean/`. Lean 4.19.0 reports only `propext` and `Quot.sound` for each of the three declarations. [Projection.lean](Projection.lean) covers the auxiliary triple separately. The register layout, port and domain arguments, counting, and uniform generation are mathematical proofs here, outside that formal coverage.

Run `python3 -B controls.py` in this directory. The [finite test](controls.py) takes $x=(a,b)$ with $`F(x)=G(x)=(\neg a,b)`$, $`o=\neg a`$, $i=a$, $`r=\neg(a\lor b)`$. Only the supplied direction of a present port matters. Its shifted trace is $`(a,b,a,b,a\lor b)`$ with depth lengths $2,2,1$. It tries all $3458$ possible core names left after enforcing at most one activity and zero inactive data, including every incorrect partial register and marker. It filters bad predicates on both names of each proposed pair using the proven triple criterion. The expected edge lists are generated from the two original paths or the single allowed path. Counts include the empty-slot loop and the distinguished source.

| Domain | Predicted and observed mutual edges | Extra edges after copying full gates | Endpoints after copying full gates |
|---|---|---|---|
| All names | 20 | 112 | 52 |
| Require $b=0$ | 11 | 56 | 26 |

The negative control replaces full-register gate refresh by copying those gate values. Both cases then have spurious intermediate endpoints. The enumeration tests the second layer only on these networks. The proof of arbitrary inputs does not rely on enumeration or on correctness of external code.
