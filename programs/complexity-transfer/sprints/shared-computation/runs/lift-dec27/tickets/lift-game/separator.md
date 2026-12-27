# Separating the clause and address words

[Verification and prior work](evidence.md) · [Terminal rules](terminals.md) · [Refinement cost](refinement.md) · [Reversed outputs](reverse.md) · [Parity graphs](tseitin.md) · [Image counts](images.md)

**Decision for circuit.** For the full Index lift there is an exact binary gate characterization of **unrefined** clause search if each local address set can be named. At the shorter canonical input length the lower bound still transfers with no refinement loss. Even a single NOT, however, permits a cheap separator on that promise. [A two-copy construction](reverse.md) shows how much search remains even when the reversed coordinate is known. The [Tseitin comparison](tseitin.md) gives a particular total monotone extension and separates the two-address premise from the large constant and growing alphabets.

## The named problem

Use the [directed maps](terminals.md) on an unsatisfiable CNF with $n$ variables and $p$ non-tautological clause occurrences, preserving occurrence labels. Let $`d_C=|S_C|\le k`$. Alice has $`n\lceil\log_2 m\rceil`$ bits with invalid address codes excluded, Bob has $nm$ bits, and all pairs are possible. There is no randomness or error. Fix a partition of $`[m]`$ into blocks of size $`\ell`$ except possibly a shorter last block, with $`1\le\ell\le m`$. Each local set $`P_i`$ in a port $`(C,P)`$ may be any nonempty subset of a single block. Different variables can use different blocks. Write

```math
b_\ell=\sum_{\text{blocks }B}(2^{|B|}-1),\qquad N_\ell=\sum_C b_\ell^{d_C},\qquad U_\ell=\{x(a):a\in[m]^n\},\qquad V_\ell=\{y(b):b\in\{0,1\}^{n\times m}\}.
```

The **clause separator** must accept $`U_\ell`$ and reject $`V_\ell`$. The main choice $`\ell=1`$ uses exactly $`N_1=\sum_C m^{d_C}`$ inputs. For a tuple $t$ of addresses on the clause, its port is

```math
x(a)_{C,t}=[a|_{S_C}=t],\qquad y(b)_{C,t}=\bigvee_{i\in S_C}[b_i(t_i)\ne s_{Ci}].
```

For the empty clause the tuple is empty, the row bit is one and the column bit zero. Thus every forward difference is a valid clause, and every valid clause is witnessed, including when several are violated. The monotone Karchmer–Wigderson relation $`K_\ell`$ asks for **any** such forward difference on $`U_\ell\times V_\ell`$. Denote the original clause relation by $R$. The port count is the circuit input length. Selecting a port from a public enumeration takes $`\lceil\log_2 N_\ell\rceil`$ bits. Selecting a clause costs $`\lceil\log_2 p\rceil`$ bits. Forgetting the extra data is local. To append the canonical tuple to a given clause as a common answer on the original inputs, Alice can send $`d_C\lceil\log_2 m\rceil`$ further bits. A binary DAG prices the physical nodes implementing the refinement.

The local maps are free in the reduction. Even if built as separate binary circuits, with $`h=\lceil\log_2 m\rceil`$ and $`A=\sum_C (d_C-1)_+m^{d_C}`$, the singleton row needs at most $`nh+nm(h-1)_++A`$ gates by precomputing address tests, the column at most $`nm+A`$ by sharing complements. Here $`u_+=\max(u,0)`$. A larger port equals the OR of its singleton subports on **both** images. On the column side this uses nonempty sets, since any satisfying cell extends to a tuple. Split one nonsingleton side into two nonempty parts. The two resulting ports occur earlier in increasing volume order. Hence at most $`N_\ell-N_1`$ additional OR gates suffice on either side. Constants and wires are free.

[SYNTH’s restriction on the sampling claim](images.md) in Cavalar et al., CCC 2026, Definition 2.3 and Theorem 2.4 concerns this same support at common clause width. No probability law or distinct-image sampler is used here.

## What size means

A rectangle DAG has a full root, two children covering each internal rectangle, and one fixed valid answer everywhere on a sink rectangle. Children may overlap and extend outside the parent. Let $D$ and $I$ denote the minimum total and internal node counts respectively, minimizing separately. Prune unreachable nodes and empty rectangles, bypassing any redundant one-child steps. The number of remaining sinks is at most the number of internal nodes plus one, by counting edges.

Use binary AND and OR gates, free inputs, constants and unbounded fan-out, no depth restriction, nonuniform and exact. Let $`M_\ell`$ be the minimum number of internal gates of a monotone separator. After pruning disconnected gates and propagating constants, a rooted circuit of $g$ such gates uses at most $`g+1`$ distinct inputs, and has $2g$ operand references. An explicit topological gate list needs $`O((g+1)\log(2+N_\ell+g))`$ bits. The DAG measure does not charge for the potentially large descriptions of its rectangles. An AND or OR of fan-in $`r\ge2`$ costs $r-1$ binary gates. For unbounded fan-in the conclusions below concern this expanded cost, hence also give a wire bound. They do not assert the same number of unbounded gates.

**Circuit to search.** Put the true rows and false columns of each gate in its rectangle. Every OR admits a true child on the row and both children are false on the column. Every AND has the dual property. Use each gate once, irrespective of its fan-out. Input sinks name their port. Preimages under the two local maps preserve all covers and the full root. Decode each sink by forgetting its extra fields. Hence

```math
I(R)\le I(K_\ell)=M_\ell,\qquad D(R)\le D(K_\ell)\le M_\ell+\min\{N_\ell,M_\ell+1\}.\qquad (1)
```

In particular a physical-node bound $`D(R)\ge H`$ gives $`M_\ell\ge\max\{H-N_\ell,(H-1)/2\}`$ under arbitrary circuit redesign. If used input nodes are charged as well, the total count is at least $H$.

**Search to circuit.** To see the equality in (1), work up any DAG for $`K_\ell`$. A sink already has its input gate. At an internal rectangle, let the two child signals be $f,g$. On every parent pair at least one signal separates. If both are true throughout the row side, take AND. If both miss some row, possibly different rows, then both are false throughout the column side, so take OR. If just one misses a row, the other is true throughout the rows and false throughout the columns. Use that wire. This argument costs at most one gate per physical internal node. It is the binary cover criterion in [the earlier circuit comparison](https://github.com/amcnamara/research-complexity/blob/e6cdacf44cc920e48bc3516375ea41f61ba6613d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-tribes/proof.md) and is checked in [Covers.lean](Covers.lean).

Now start with **any** DAG for $R$ having $i$ internal nodes and $t$ sinks. For a sink $s$ labelled $C$, project its rows onto the clause variables. Split each projection by the blocks and take the nonempty products of pieces. All these directed ports work on the entire column side. Their row sides cover the sink. Write $`r_s\le\lceil m/\ell\rceil^{d_C}`$ for their number. For singletons one can reduce $`r_s`$ to the number of actually attained joint clause tuples. Attach the binary Alice split once per sink, before taking images. Images under the separate local maps preserve rectangularity and covers, even with duplicate words. Each image sink is valid by its directed bits. This gives

```math
M_\ell\le i+\sum_s(r_s-1),\qquad D(K_\ell)\le i+\sum_s(r_s-1)+\min\{N_\ell,\sum_s r_s\}.\qquad (2)
```

For the last bound merge equal terminal labels into the full directed rectangle of that port. Leaving repeated labels separate would use up to one sink per piece. In particular at $`\ell=m`$ one port handles each original sink. Then $`M_m=I(R)`$ and $`D(K_m)=D(R)`$ exactly, at length $`N_m=\sum_C(2^m-1)^{d_C}`$. At $`\ell=1`$, $`M_1\le m^k(I(R)+1)-1`$ since $`t\le i+1`$. A shared binary computation of all block ports from singleton inputs also gives $`M_1\le M_\ell+N_\ell-N_1`$. [The refinement estimate](refinement.md) quantifies the best worst-sink price, allowing maps beyond these block choices.

## Total functions and ordinary differences

A monotone separator computes some total monotone extension of the promise. For example the upward closure of $`U_\ell`$ is the total function

```math
T_\ell(z)=\bigvee_{a\in[m]^n}\ \bigwedge_{j:x(a)_j=1}z_j .
```

It rejects every negative word because every pair has a forward difference. This displayed construction may be exponential. Inequality (1) applies to **every** monotone extension. Inequality (2) constructs one separator, with no prescribed values elsewhere. Thus it bounds the minimum over extensions. It gives no upper bound on the cost of a specified extension such as $`T_\ell`$ without additional work.

The ordinary game allows either sign. With signed input literals, its rectangle DAGs obey the same binary gate argument. On a nonempty ordinary sink rectangle the sign of the named coordinate is constant by fixing first a column and then a row. A DAG with $i$ internal nodes therefore gives a separator with at most $i$ binary gates and $`\min\{N_\ell,i+1\}`$ shared input NOTs. Conversely a circuit with $g$ binary gates and any number of unary NOTs gives at most $2g$ binary gates on signed literals by computing both polarities once per binary gate. NOTs exchange the two signals. Thus its ordinary DAG has at most $`2g+\min\{2N_\ell,2g+1\}`$ nodes. [No fixed decoder](terminals.md) converts every ordinary answer at $`m\ge2`$ with nonempty clauses.

There is a direct cheap ordinary separator for these very images. For $`m\ge2`$ choose **any one** clause of width $`d\ge2`$. Its $`u=m^d`$ singleton ports have weight one on positives. On any negative word the weight is zero or at least $`m^{d-1}`$, since one satisfying cell supplies a full slice. Test exact weight one on this block alone. Maintain bits for at least one and at least two, initially the first bit and zero. For each next bit $z$ update the pair $`(a,b)`$ to $`(a\lor z,b\lor(a\land z))`$ and return $`a\land\neg b`$ at the end. This costs at most $`3(u-1)+2`$ gates with one NOT.

If all clauses are units, opposite units occur. At one common address their bits agree on each positive and disagree on each negative. Equality is $`(a\land b)\lor\neg(a\lor b)`$. An empty clause gives a single separating wire. At $m=1$ the AND of the clause ports suffices. These are promise upper bounds. In the wide-clause test, adding a second one to a positive block changes acceptance to rejection, so the cheap test itself is not a monotone extension.
