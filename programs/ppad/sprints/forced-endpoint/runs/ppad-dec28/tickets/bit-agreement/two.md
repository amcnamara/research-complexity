# Two inputs per table, with linear vertex width

**Claim.** In [the circuit comparison](traces.md), fix $K=2$. With $r$ equal to the input width plus the number of gates (including the label circuit), there is a uniform polynomial-time map producing $m=O(r)$ vertex bits and $`O(r\log(r+1))`$ printed bits. Every non-distinguished endpoint corresponds bijectively, with its orientation and colour, to one in the original graph. The inverse on answers is a coordinate projection. This includes the specified-bit decision for Unique-End-of-Line and the many-answer agreement promise. No assumption on the number or length of disconnected components is used.

The proof adapts the slot construction of [Lee, version 1.0.0, Lemmas 3.1–3.4 and Theorem 4.1(1b), pp. 9–12](https://zenodo.org/records/25293698/files/Main.pdf#page=9). The key size issue is **which circuit determines the number of slots**. We use the two shared registers of [the first construction](traces.md) to make the next step, degree flags and *individual* failure tests constant-depth. We then allocate slots by depth of that local circuit. We never allocate a slot for each depth or wire of the original circuit.

## Interface

Start with the valid words from the table in `traces.md`, *before* adding its three-bit registers. Call their set $V$. Conjugate by the known hub word so that the distinguished word is zero, preserving the indicated colour and original input bits. The following interface suffices.

* The width $w$ and the number of failure tests are $O(r)$. A word $u$ is valid exactly when all failure bits vanish.
* On $V$, $O,I,Z$ indicate an outgoing edge, incoming edge and equality to zero. In particular $(O,I,Z)(0)=(1,0,1)$. For the forward and backward functions $f,g$, an outgoing port at $u$ gives a valid $v=f(u)$ with $I(v)=1$ and $g(v)=u$. An incoming port at $v$ gives the converse. No requirement is placed on a missing port's value. We use the indicated flags even at isolated hubs.
* The functions, flags and **list** of tests together have a fan-in-two circuit of constant depth $d$ on $w$ inputs with $p=O(r)$ wires, using a fixed bounded-size circuit for each local rule. This holds by the clock and register descriptions. In particular, $Z$ reads the stored zero-test output and the tag on valid words. It never compares $w$ bits directly.

Let $`\tau(u)`$ be this circuit's trace, including its input layer. Use $`C(u)=\tau(u)\oplus\tau(0)`$. If a gate $k$ has parents $a,b$ and table $q$, its shifted table is

```math
\widehat q(A,B)=q(A\oplus\tau_a(0),B\oplus\tau_b(0))\oplus\tau_k(0).
```

All shifted gates take zero to zero. Input bits are unshifted. For a named circuit output $J$, denote the indicated stored bit by $`C_J`$ and use $`C_J\oplus J(0)`$ to read its actual value. In a partial trace $`C_j`$ keep layers zero through $j$ only, with $`C_{-1}`$ empty. Input and unary gates follow the obvious conventions of copying or ignoring an argument.

## Coordinates and truth tables before moving the source

Take pairwise disjoint blocks (slots), each with one activity bit $a$ and the following data. In the intended encoding exactly one block is active. All other blocks are entirely zero.

| Block | Data when active |
|---|---|
| $U$ | None |
| $B(u)$ | Full $C(u)$ and a separate bit $z=Z(u)$ |
| $`T_j(u)`$ | Full left $C(u)$ and right prefix $`C_j(f(u))`$, for $O(u)=1$ |
| $`E_j(v)`$ | Left prefix $`C_j(g(v))`$ and full right $C(v)$, for $I(v)=1$ |

The full register of $B$ is on the left when paired with $T$ and on the right when paired with $E$. For $`j=-1,\ldots,d`$, the intended transitions are

```math
U\to B(0),\qquad
B(u)\to T_{-1}(u)\to\cdots\to T_d(u)\to E_d(v)\to\cdots\to E_{-1}(v)\to B(v)
\quad(v=f(u),\ O(u)=1).
```

Here $U$ also denotes the pure word with its activity bit set. Below are simultaneous coordinate assignments on *arbitrary* words. A primed bit is a bit of the proposal. All right-hand sides use the old bits, including when another output is described earlier.

**Activity and marker.** Copy activity forward along each arrow for $`S_*`$, backward for $`P_*`$. The following assignments override ordinary copying, including both routes into a common block. Write $`C^W_J`$ for the shifted wire in the full register of block $W$.

```math
\begin{aligned}
S_*:\quad & a'_U=0,\quad a'_B=a_U\lor a_{E_{-1}},\quad z'=a_U,
\quad a'_{T_{-1}}=a_B\land\neg C^B_O,\\[0pt]
P_*:\quad & a'_U=a_U\lor z,\quad a'_B=a_{T_{-1}},\quad
z'=a_{T_{-1}}\land\neg C^{T_{-1}}_Z,
\quad a'_{E_{-1}}=a_B\land C^B_I .
\end{aligned}
```

All use at most two old bits. The signs use $O(0)=Z(0)=1$ and $I(0)=0$.

**Registers.** For each adjacent pair of blocks along the second path, use these instructions in both directions. A destination gate wire is always the shifted gate applied to its parents in the corresponding old register. They exist because layers change by at most one. These are evaluations on old coordinates, never compositions inside a proposal. Set the destination input wires as follows.

1. Across $`B,T_{-1}`$ and $`E_{-1},B`$ simply copy inputs of the corresponding full register. The forward writer of the $B$ register is $`E_{-1}`$ alone, so the word $U$ sends the all-zero trace there.
2. Between adjacent $T$ blocks copy left inputs. Whenever the destination has right inputs, write them from the old full left register, in parallel, as $`a_{\rm old}\land(C^{\rm old}_{f_k}\oplus f_k(0))`$. Between adjacent $E$ blocks copy right inputs and regenerate the destination's left inputs by the same rule with $g$ and the full right register.
3. At $`T_d\to E_d`$ copy left inputs and regenerate right inputs by $f$ as in step 2. At $`E_d\to T_d`$ in the backward map copy right inputs and regenerate left inputs by $g$.

Every register has exactly one writer in each map. No activity gating is needed on ordinary gate updates since shifted gates preserve zero. Inactive input regeneration uses the explicit activity factor, even when $`f_k(0)`$ or $`g_k(0)`$ is one.

**Forbidden patterns.** Give each of the following events its own three-bit register and use $`T_b`$ from [the guard proof](traces.md#enforcing-every-test-on-both-sides-of-every-edge) in both maps.

* Two different activity bits are set, one event per pair.
* A data bit (including $z$) is one with its activity zero, one event per bit.
* In any active $`B,T_j,E_j`$ the full register reports a failing test, one event per test per block. Use the corresponding output bit separately. In active $`T_j`$ also forbid $O=0$, and in active $`E_j`$ forbid $I=0$.
* Forbid $`z\land C^B_Z`$. Thus an asserted marker requires the stored source test to say yes. We will prove the reverse implication at incident words.

Each event reads at most two bits. Each new output therefore does too. These registers are excluded from the data and never used as tests for other registers.

## Characterization of every mutual pair

Suppose $`Y=S_*(X)`$ and $`X=P_*(Y)`$. By the three-bit calculation all events vanish on both words and every added register is zero. Each word has at most one active block and no inactive data. With no activity the whole word is zero, and before conjugation it is a loop by the update rules. Hence either this is that loop or each word has exactly one active block.

The activity equations restrict the forward transitions to the displayed arrows. For $U$ the successor is $B(0)$ with marker one, and its own backward proposal is $U$. The backward proposal from this $B(0)$ is $U$ since its full shifted trace is zero and $I(0)=0$. Thus the dedicated word $U$ is a genuine source before conjugation. Here and below the new registers remain zero on intended words.

For a pair elsewhere, first note the following trace property. Two corresponding prefixes with the same inputs, updated from each other on all their gate positions, equal the two true shifted prefixes. At depth zero this is the common input. At each later layer the parents in the opposite register have already been proved correct, even for a layer present on just one side. A lone nonempty input layer next to the empty prefix only needs its own inputs specified. Apply this argument as follows.

* Across a pair on the $T$ side (including $`B,T_{-1}`$), the full left inputs agree by copying. Both full traces are exact. All present right inputs must then be $f(u)$ by regeneration from the opposite full trace. The prefix argument forces all remaining right bits. The tests give $`u\in V`$ and $O(u)=1$, hence $f(u)$ is valid and has the prescribed predecessor. At $`B,T_{-1}`$ the backward update additionally forces $z=Z(u)$.
* Across the $E$ side (including $`E_{-1},B`$), the same argument first fixes the right traces and then the left prefixes with input $g(v)$. Here $`v\in V`$, $I(v)=1$. At arrival the marker is zero and this agrees with $Z(v)$ because zero has no incoming port.
* Across $`T_d,E_d`$, the left inputs agree by forward copying, the right inputs agree by backward copying. Both full traces on each side are therefore exact before using either regeneration equation. These then force $v=f(u)$ and $u=g(v)$. The outgoing, incoming and validity tests hold on the two respective full words.

Conversely, in the intended diagram both update rules reproduce every adjacent pair. Copying preserves inputs, regeneration supplies the required opposite inputs, and re-evaluation of each gate gives the true trace bit. All unused data stay zero. At an incident $B$ the source marker is forced by launch, arrival or the $U$ edge. In particular $B(0)$ has no arriving $E$ edge, while a hub with $I=0$ and $Z=0$ receives no edge at all. A missing port can produce a noncanonical proposal, but the classification precludes reciprocity. Thus every incident word other than the blank loop and $U$ is canonical, independent of reachability. This proves both directions without assuming that the first state tested was correctly encoded.

Each $T$ or $E$ word in the diagram has both neighbours. Block $B(0)$ has both as well. For nonzero valid $u$, block $B(u)$ has exactly the two port flags of $u$. Apply this to the shared registers. Only non-source original hubs with one port can be answers.

## Colour, costs and publication scope

Permute the input position for the left label wire inside $B$ to the first coordinate of the entire word. Then conjugate by XOR with $U$. That mask never touches the indicated position. The source becomes zero and satisfies all three source equations. The only endpoint of interest over each original answer $x$ is the shifted $B(H(x))$ with the hub translated as in the interface. Its first bit is $`\ell(x)=L(x)`$. Its original input coordinates still contain $x$. A fixed selection of $n$ wires thus recovers every answer, and the other direction evaluates both traces and writes the indicated encoding. In particular, both colours, multiplicities and the mixed example in `traces.md` survive this second step.

There are $b=2d+6$ blocks with at most $2p+1$ data bits apiece. For $q$ failure tests the number of extra triples is at most

```math
\binom b2+b(2p+1)+b(q+1)+1.
```

Here $p,q=O(r)$ and $d=O(1)$, so the total width is $O(r)$. A step of the first graph has become $2d+5$ steps, plus the single new edge at the source for the whole graph. At width $m$ two maps take at most $`2m(2\lceil\log_2(m+1)\rceil+4)`$ bits for names and tables by padding every output to two arguments, plus a self-delimiting width header. Tables, shifts, offsets and layer lists are uniformly constructible in polynomial time. For example one can scan the gate list for each name and build layers by successive scans. No bound on the number of uses of a given input is claimed.

The proof preserves the multiset of answer colours and gives a linear-width encoding at locality two. Search completeness alone does not force a common bit. A lower bound for an unrestricted separator of these two sides remains open.
