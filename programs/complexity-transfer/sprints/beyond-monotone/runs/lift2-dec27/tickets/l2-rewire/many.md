# Losing one replacement can cost superpolynomially many new gates

**Candidate for reuse.** Take the closed two-address vertex promise on simple four-regular expanders of order $v$, with one charged vertex and $P=16v$ ports. There is an explicit sequence with the following property. For **each** $`2\le t\le v/4+1`$ there is a correct circuit with one physical NOT and $t$ outgoing uses of its output such that

```math
E_t=0,\qquad \log_2 E_{t-1}=\Omega\left(\frac{P^{1/4}\log\log P}{(\log P)^{3/2}}\right).
\qquad (3)
```

The lower bound is uniform over this range, including both $t=2$ and $t=v/4+1$. It uses published lifting and expansion results. A separate preprint premise gives an exponent linear in $P$ on a second sequence. At two uses, [a different circuit](two.md) even achieves the exact maximum $`E_1=C_0(G)`$ on the same graphs.

Here $`C_0`$ counts the fewest physical binary AND and OR gates in a monotone separator. For a **fixed** supplied circuit, $`E_j`$ counts new such gates in a common network providing at most $j$ replacement signals. Assign one of them permanently to each outgoing use. Inputs, constants, wires, fan-out and both uniform versions of every old wire are free. Each version fixes **all** uses to the same bit, either zero or one. The rest of the supplied circuit must work as wired after replacement. It must accept every word in the upward closure $U$ of rows and reject every word in the downward closure $V$ of columns. See [the promise](../../../../CONTROL.md#the-promise-matters) and [the two-use case](two.md#the-promise-and-the-producer).

The construction starts with a separator of size $s$. It costs $s+O(v)$ including the NOT. Materializing the free library alone costs at least $`(C_0(G)-1)/2`$ monotone gates. These are large resources. The result concerns the extra cost of a fixed rewiring. The minimum over redesigned one-NOT circuits remains a separate question.

## The graph and a test on negatives

Match simple cubic graphs $L,B$ of order $n$ by a perfect matching. Assume $B$ connected. Put the only charge in $L$. This gives the host $G$ of order $v=2n$. Use $`C_0(L)`$ for the **cubic** promise with eight ports per vertex and the original charge. We will prove

```math
E_t=0,\qquad C_0(L)\le E_{t-1}\le E_1\le C_0(G)
\quad (2\le t\le n/2+1).
\qquad (4)
```

Choose a spanning tree of $B$ and one of its leaves $w$. Add all matching edges to the tree to get a spanning tree $T$ of $G$. Choose $t$ distinct edges $`e_i`$ from the $n/2+1$ edges of $B$ outside the tree. Give each one a designated endpoint different from $w$. Several may have the same designated endpoint.

Use [the earlier marker ports](https://github.com/amcnamara/research-complexity/blob/d7ebf0285b6b69093e0469bcd0c667dcabd947bc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-entries/circuit.md#marker-coordinates). At that endpoint let $`p_i`$ be the port with a single address one on $`e_i`$, and let $`d_i`$ be the port with the matching bit also set. Let $`q_i`$ be the OR of the fifteen other ports besides $`p_i`$ there. Set $`r_i=p_i\lor q_i`$. At each endpoint of each edge of $T$, pair up the sixteen ports by toggling that address. Form $J$ as the AND of the binary ORs of **all** these pairs.

If $`y\in V`$ and $J(y)=1$, every checked pair is complementary. To see this, choose a dominating raw column. Equal table entries on a tree edge would make both endpoint stars full, since each pair agrees in the column and must have a survivor in $y$. A full star makes every incident table constant by toggling one address. Thus fullness would spread along the tree to all vertices, contradicting odd charge at the zero address. Instead, each tree table toggles the pass bit. Each pair retains its unique pass in $y$. Every star meets a tree edge, so $y$ is exactly that raw column. In particular $`d_i=1-p_i`$ and all $`q_i=1`$. This is the [tree argument](https://github.com/amcnamara/research-complexity/blob/d7ebf0285b6b69093e0469bcd0c667dcabd947bc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-entries/circuit.md#an-increasing-test-that-survives-deletions) for arbitrary deletions.

At $w$ there are two incident edges outside $T$. Let $Q$ be the OR of four ports. Keep the tree address within $B$ zero, run through $00,10,01,11$ on those two edges and use matching bit zero except at $11$, where it is one. In a column the pass bit is an affine function of the four addresses over the binary field. When $J(y)=1$ on a negative, the matching coefficient is one. The XOR over the four ports is that coefficient, so $Q(y)=1$. This check will keep the live gates nonconstant.

## The supplied circuit and its free repair

Take a monotone separator $f$ on $G$ using $s$ binary gates and no constant operands. One explicit choice is the OR of the $`2^{2v}`$ raw row conjunctions, with $`s=v2^{2v}-1`$. A minimum separator also works after propagating constants. With a single NOT compute

```math
\begin{aligned}
h&=Q\land\bigwedge_i q_i,& z&=\neg h,& s_i&=z_i\land r_i,\\[0pt]
A&=\bigwedge_i(q_i\lor s_i),&
H&=J\land\bigvee_i(d_i\land s_i),\\[0pt]
m_u&=(A\land u)\lor H,&
F&=f((m_u)_u).
\end{aligned}
```

Each $`z_i`$ reads the same $z$. Each $`s_i`$ feeds both controls. These are exactly $t$ uses of $z$. Keep the inner gates as displayed, then compute the indicated binary trees, using one copy of $f$ with only the transformed inputs. For a deterministic description use index order and left association.

* On positives every $`r_i=1`$. If $`q_i=0`$ then $h=0$, so $`s_i=1`$. Hence $A=1$, the input to $f$ dominates the actual word and $F=1$.
* On negatives $J=0$ gives $H=0$ immediately. If $J=1$ then $Q=1$ and all $`q_i=1`$. Thus $h=1$ and every $`s_i=0`$. Again $H=0$, so the transformed word lies below the actual word and $F=0$.
* **Rewire each use to $`p_i`$.** Then $`s_i=p_i`$, so on positives every factor of $A$ is one. On negatives with $J=1$ every $`d_i\land p_i`$ vanishes by complementarity. Hence $H=0$ on all negatives. This proves $`E_t=0`$ on both full closures.

All live wires take both values on legal words. Compare the zero and one words. The NOT toggles, and all increasing gates except $`s_i`$, $`d_i\land s_i`$, their ORs and $H$ go from zero to one. For those remaining gates, delete just the four ports of $Q$ from the one word. Some tuple remains at $w$ and extends to a raw row, so this is positive. No checked pair loses both members, since the four deleted tuples have different non-tree coordinates. The designated endpoints are untouched. Now $Q=0$, $J=1$ and all remaining gates in the list are one.

For every legal pair there is also a traversal avoiding the NOT. A disagreement path in the original $f$ persists because the positive word is raised and the negative lowered. At its last mask, follow $`A\land u`$ to the disagreeing input $u$, as in [the path proof](two.md#why-the-forced-visit-game-misses-this-cost). Thus the set of pairs forced to the NOT under every choice is empty.

## What a shared output must do

Use [the extensions of rows and columns](https://github.com/amcnamara/research-complexity/blob/d7ebf0285b6b69093e0469bcd0c667dcabd947bc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-entries/circuit.md#a-full-game-across-every-two-different-tags). Vary all addresses $a$ on $L$ and all tables $b$ on $L$, independently.

* For $`X_i(a)`$ take the raw row with address one on $`e_i`$ and zero everywhere else outside $L$, including the matching. Then $`q_i=0`$ and $J=0$, since a raw row has just one port per star. If use $i$ gets zero then $A=H=0$ and every mask is zero. Correctness requires **one** at that use.
* For $`Y_j(b)`$ take the raw column with table $(0,1)$ on every edge of $T$ and on $`e_j`$, and $(0,0)$ on all other edges outside $L$. Then $J=1$, all $`q_i=1`$ and $`d_j=1`$, since the two selected ones in that tuple cancel. If use $j$ gets one then $H=1$ and every mask is one. Correctness requires **zero** at that use.

Both requirements hold for **every setting of all other uses**. With at most $t-1$ signals, two uses $`i\ne j`$ share one signal. Its value must separate the entire family $`X_i`$ from the entire family $`Y_j`$. The choice of $i,j$ depends only on the assignment of physical outputs to uses. No selection or routing of entries on individual pairs occurs.

## Accounting for every saved wire

Fix this ordered pair. Replace each library reference by a constant or a cubic input, simultaneously. It suffices to increase or preserve each saved bit on every $`X_i(a)`$ and decrease or preserve it on every $`Y_j(b)`$. This retains the same joint program and the separating output by [gatewise monotonicity](two.md#every-saved-wire-and-the-lower-bound).

For clarity consider any saved constant vector $c$ on the uses satisfying $`c_i\le c_j`$. Both allowed uniform settings satisfy this. The complete list follows.

| Old signals under $c$ | Permitted replacement |
|---|---|
| Constants and fixed cut values | The same constants |
| Ports in $B$ and every control using only those ports and fixed bits | Their constant value on $`X_i`$ |
| Ports in $L$ with matching bit one | Zero, since no such port occurs on $`X_i`$ |
| Ports in $L$ with matching bit zero | Corresponding cubic port, exact on both sides |
| All OR and AND gates of $J$ | One, since all are one on $`Y_j`$ |
| $H$ | Zero, since $J=0$ on $`X_i`$ |
| $`A\land u`$ | The replacement for $u$, since $A=1$ on $`Y_j`$ |
| All $`m_u`$ and every binary gate of the copy of $f$ | Zero if $`c_i=0`$, otherwise one |

To justify the second line, every selected exterior tuple on $`X_i`$ passes on $`Y_j`$. The sole address set to one outside $L$ is on $`e_i`$, whose table there is zero since $`i\ne j`$. The exterior charges are zero. Thus the fixed exterior input vector on $`X_i`$ lies below the fixed one on $`Y_j`$. With the NOT cut, all exterior-only gates are increasing, including the constituent gates of $`Q,q_i,r_i,h,s_i,A`$ and the OR of the $`d_i\land s_i`$. For the last line, $`c_i=0`$ forces all masks to zero on $`X_i`$. Otherwise $`c_j=1`$ forces all masks to one on $`Y_j`$. The entire constant-free copy has the same value in the indicated case.

Consequently the output in question separates all cubic raw rows from all cubic raw columns at the same new gate count. Monotonicity extends this to both closures on $L$. This proves the lower bound in (4). The upper bound follows because a common monotone separator on $G$ always works by the [two uniform continuations](two.md#first-test-and-general-bound).

### How much the uniform convention matters

Even adding **one arbitrary mixed setting** of every wire would preserve this lower bound. Order the two colliding uses so the added setting has $`c_i\le c_j`$. More generally, a group of uses served by one output for fewer than $`C_0(L)`$ gates must have pairwise incomparable bit vectors across the saved settings.

At the other extreme, suppose the library includes the output under **every** constant assignment to uses, with independent choices allowed. For any successful rewiring with $t$ signals, group the uses by signal. The output with each group set to a constant is then available at every leaf of a binary tree of depth $t$. At an internal node for signal $r$ with low and high children $l,h'$, compute $`l\lor(r\land h')`$. Since $`l\le h'`$ pointwise, this selects exactly the required branch. The root is the correctly rewired output, hence itself a common replacement. In this enlarged model,

```math
E_1\le E_t+2(2^t-1).
```

This comparison uses only monotonicity after the cut. It works for arbitrary supplied circuits of the stated type, including repeated uses within any group. For fixed $t$ it rules out the jump with that larger library.

## Pricing the two existing resources

For the displayed construction use one physical copy of each indicated gate, with sharing of $`s_i`$ and both controls. A literal count is as follows.

| Part | Gates |
|---|---:|
| All $`q_i,r_i,Q,h`$ | $16t+3$ |
| $J$, from $16(v-1)$ pairs | $32v-33$ |
| The NOT | $1$ |
| $`s_i`$, the inner ORs of $A$ and inner ANDs of $H$ | $3t$ |
| The two trees and final AND with $J$ | $2t-1$ |
| All masks and one copy of $f$ | $32v+s$ |

This gives at most $s+64v+21t-30$ gates, allowing unused masks to be trimmed. To materialize all saved functions together from the raw inputs on the full cube, let $`\Lambda`$ be the minimum number of monotone binary gates. Share the first two rows of the table, omit the NOT, and duplicate the final three rows. We have

```math
\frac{C_0(G)-1}{2}\le\Lambda\le 2s+96v+26t-32.
\qquad (5)
```

For the lower bound, the high uniform output accepts all positives and rejects every negative with $J=0$. Choose two disjoint checked pairs at one star, for example from a single matching edge. Make two copies of the high output, clearing the two ports of one pair in each copy by input substitution. These projections preserve the negative closure and force $J=0$. A raw row witnessing any positive uses only one port at that star, so at least one projection keeps it intact. OR the results. This gives a separator on $G$ for at most $`2\Lambda+1`$ gates. In particular for $`s=C_0(G)`$, both existing costs are $`\Theta(C_0(G))`$ on the hard family.

## An explicit sequence and its exponent

Use [the matched graphs from the entry construction](https://github.com/amcnamara/research-complexity/blob/d7ebf0285b6b69093e0469bcd0c667dcabd947bc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-entries/family.md#embedding-the-source-and-making-the-host-expand), with the following choices. All logarithms are binary.

1. Use the [cubic shear graph](https://github.com/amcnamara/research-complexity/blob/b17b22d8af279e640c0116c137e3d3ed8b77ec4f/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-width/width.md#the-explicit-cubic-graph) on $`N=8p^2`$ vertices with $m=3N/2$ edges and one charge. Its expansion calculation uses [Hoory, Linial and Wigderson, Construction 8.1 and Theorem 8.2](https://webusers.imj-prg.fr/~julien.marche/Ref_GL_GT/LinialHooryWigderson_expander_survey.pdf#page=65). The [middle-cut proof](https://github.com/amcnamara/research-complexity/blob/d7ebf0285b6b69093e0469bcd0c667dcabd947bc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-entries/family.md#explicit-source) gives Boolean subcube-DAG width $`N/90\le w_0\le m`$ for naming a vertex with incorrect incident parity.
2. Set $`M=N\lceil\log N\rceil^2`$. Use the [cubic graph carrying the addresses](https://github.com/amcnamara/research-complexity/blob/76e034c471ab67166c79a23d82874e61a1443002/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-regular/proof.md#a-cubic-graph-that-carries-the-addresses) of order $`u=N(4M^3-3M)+4M^2-2M-2`$. Pad it to the least $`n=8q^2\ge u+4`$ by a disjoint even cycle with opposite pairs matched. This is $L$. The unique charge is in the active component. The [separate address and table maps](https://github.com/amcnamara/research-complexity/blob/d7ebf0285b6b69093e0469bcd0c667dcabd947bc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-entries/family.md#embedding-the-source-and-making-the-host-expand) encode every source address by paths through tuple trees, and each data cell $b$ by tables $(0,b)$ along its wires. They leave defects only at selected source tuples, with a fixed vertex decoder. Use zero tables and addresses on the padding.
3. Take $B$ to be the cubic shear graph of order $n$ with no charge, and match in construction order. For a set with $a$ vertices in $L$ and $b$ in $B$ and $`a+b\le n`$, the boundary is at least $`|a-b|+\min(b,n-b)/40\ge(a+b)/80`$. Thus the host is a simple four-regular expander. Use the sorted breadth-first tree from vertex zero of $B$, its first leaf, the first $t$ edges of $B$ outside the tree and the first eligible endpoint of each.

Let $D$ count all physical nodes in a minimum rooted binary rectangle DAG for the full two-address vertex problem on $L$. Let $`D_M`$ be the corresponding minimum on the original cubic shear graph with $M$ addresses per edge. A monotone separator with $g$ binary gates gives at most $2g+1$ nodes, using the subgraph reachable from the output. For each gate take the rectangle of raw address and table pairs on which its answers are one and zero, respectively. At each pair in an internal rectangle, at least one child disagrees in this direction. Each input reached this way names a defective vertex. Merges and overlaps are allowed. The maps in step 2 pull each rectangle back once and preserve its covers and sink label after decoding. Thus, by [de Rezende and Vinyals, CCC 2025, Theorem 11, equation (5)](https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/LIPIcs.CCC.2025.36/LIPIcs.CCC.2025.36.pdf#page=6) with Boolean alphabet, full products and an absolute $`A_0`$,

```math
2C_0(L)+1\ge D\ge D_M\ge\left(\frac{M}{2A_0 w_0\log(Mm)}\right)^{w_0}.
```

The base is at least $`\log N/(12A_0)`$ eventually. This gives $`\log C_0(L)=\Omega(N\log\log N)`$. Since $`P=16v=32n=\Theta(N^4\log^6 N)`$, (4) proves (3). In particular $`C_0(G)\ge C_0(L)`$, so the same lower bound applies to the exact two-use example. The parameter $M$ appears only in the transfer to $L$. Both $L$ and $G$ have **two** addresses per edge.

**Optional stronger premise.** Set $`M=2^{32784}`$ instead. Under [McGuire's fixed-alphabet lifting and connected rational degree statements](https://github.com/shmcg/lifting/tree/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG), the [source calculation](https://github.com/amcnamara/research-complexity/blob/d7ebf0285b6b69093e0469bcd0c667dcabd947bc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-entries/family.md#optional-linear-number-of-entries) gives $`768\lceil\log(2D_M)\rceil\ge N/90`$. Hence $`\log D_M\gt N/69120-2`$ and $`P=\Theta(N)`$ with a large constant. This yields $`\log E_{t-1}=\Omega(P)`$ on that sequence for the entire range of $t$. See [the earlier audit of those inputs](https://github.com/amcnamara/research-complexity/blob/d665c663fbb7d70e0d6fa2c5ed9d319e316110c4/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-product/review.md#external-inputs-actually-used). I have not rebuilt the external formal project. The published-input sequence above suffices for the superpolynomial claim.

## Evidence and scope

[Many.lean](Many.lean) checks the square identity, the live and rewired controls under the stated port conditions, the two necessary bit values, saturation throughout the saved copy, duplicate output assignment and the resulting separation by the same shared program given the library comparisons. It also checks the single interpolation step. It uses [Network.lean](Network.lean) and the [earlier missing-index lemma](https://github.com/amcnamara/research-complexity/blob/d7ebf0285b6b69093e0469bcd0c667dcabd947bc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-entries/Dispatch.lean). [lean_check.py](lean_check.py) verifies the digest of that dependency and writes temporary module files. Lean 4.19.0 with trust zero reports at most `propext`, `Classical.choice` and `Quot.sound` for the 21 new declarations across the two modules. I also replayed the [earlier tree lemma](https://github.com/amcnamara/research-complexity/blob/d7ebf0285b6b69093e0469bcd0c667dcabd947bc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-entries/Guard.lean). The graph instantiation, complete list of saved signals, cost accounting, tree size in the enlarged model, external results and asymptotics remain hand arguments or cited inputs.

[many.py](many.py) evaluates two matched copies of the complete graph on four vertices, with three uses, two at the same designated endpoint. It checks all 192 tagged rows, 12,288 tagged table assignments (1,536 distinct column words), eight settings and six ordered collisions. It evaluates the physical 524,832-gate circuit and tests both versions of all gates and inputs, including the 524,287 binary gates inside the row DNF. It also checks the live nonconstancy witnesses, actual marker substitutions, the mixed-setting interpolation and the two projections in (5). The tagged sample leaves most words of the 128-bit cube untested. [two.py](two.py) separately covers the entire cube of a smaller degree-two example. The [prior family replay](https://github.com/amcnamara/research-complexity/blob/d7ebf0285b6b69093e0469bcd0c667dcabd947bc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-entries/family.py) checks the routing and padding on small graphs of orders 256, 1,024 and 576. These tests address concrete errors. The closure and asymptotic claims rely on the proofs.

```sh
d=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-rewire
for f in two many lean_check; do python3 -B -Werror "$d/$f.py"; done
python3 -B -Werror "$d/../l2-entries/family.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/../l2-entries/Guard.lean")
node graph/github_math.cjs "$d/two.md" "$d/many.md"
```

The [previous entry circuit](https://github.com/amcnamara/research-complexity/blob/d7ebf0285b6b69093e0469bcd0c667dcabd947bc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-entries/circuit.md#original-circuit-bill) exposes a complete increasing separator. The new use of the marker construction is to force values of actual replacement signals while hiding the untransformed inputs of the only separator copy. See [the comparison with logic synthesis](two.md#verification) for earlier work on node flexibility and resubstitution. I searched the program and historical collections, public texts, semantic paper records and academic references and citations for gate replacement, resubstitution, common substitutes, uniform cofactors and circuit rewiring. Probes included DOIs `10.1145/1508128.1508152`, `10.1145/2068716.2068720`, `10.1109/12.795224`, arXiv `2007.02579` and the CCC lifting result. Local vectors were stale. The offline S2AG CS snapshot was dated 2026-11-10, with citing years from 2020 and abstracts from 2018, Crossref links through July 2026 and arXiv updates through December 25. Some lists were empty and some titles required author copies. Neither priority nor independent review is settled.

The first missing implication for unrestricted redesign is a reason a minimum one-NOT circuit must exhibit comparable constraints on its saved wires. This construction starts with a full monotone computation and even has a free repair by separate inputs. Its lower bound rules out a universal cheap consolidation of replacements for fixed circuits under the stated library.
