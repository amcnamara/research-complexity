# Keeping the size saved by restriction

Use the [family notation and total gate count](family.md). For a monotone nonconstant seed $h$ with all $m$ bits essential, write $`e(R)`$ for the number of essential inputs of the independent monotone root $R$. Put

```math
b=m(2^j-1),\qquad a_R=2b+e(R),\qquad j\ge1.
```

Both children are nonconstant, so every root coordinate essential for $R$ stays essential for $`F_R`$. All $2b$ child coordinates remain essential even for a constant root. Padding is free to ignore. **For every integer $`q\ge0`$**,

```math
\begin{aligned}
S_q(F_R)&\ge b+e(R)+ S_{\max(q-1,0)}(T_{j-1})\\[0pt]
        &\ge a_R-m + S_{\max(q-j,0)}(h).
\end{aligned}
\qquad (7)
```

If $R$ is nonconstant, we also have

```math
S_q(F_R)\ge 2b+S_q(R). \qquad (8)
```

For actual K3, $`e(R)=Q`$. At depth $j$, the seed contribution is at least $`S_0(h)`$ **plus** all essential bits outside one seed. Equations (7) and (8) are simultaneous lower bounds on the same size. They cannot be summed. For example take $`j=1`$, let $R$ be a single bit and let $h$ be the OR of $`m\ge2`$ bits. Each bound gives $2m$, yet two OR trees and four more gates for majority cost only $`2m+2\lt4m`$. A tight control for (7) takes $`j=1`$, $`R\equiv1`$ and $h$ the OR of $m$ bits. The target is OR on $2m$ bits, with minimum size $`2m-1`$ at every budget. The same holds dually for AND with $`R\equiv0`$.

## One step in a shared DAG

Consider any circuit for $`F_R`$, with $s$ total gates and $v$ NOTs. Retain only ancestors of the output. Fix $Z$ and the padding, choosing any root value. The two surviving child functions are combined by OR for value one and AND for zero. Keep the original directed acyclic graph including the newly fixed inputs until the cost calculation. If a NOT remains, use the first one in a topological order and call its input $g$.

Use $`e=0`$ for OR and $`e=1`$ for AND, so $e$ is the neutral bit and $`t=e^b`$ has $`T_{j-1}(t)=e`$. Write $`f=T_{j-1}`$.

* If some $x$ has $`f(x)=e`$ and $`g(x,t)\ne e`$, then $`g(x,y)\ne e`$ for every $y$ by monotonicity in the second block. Keep all of $Y$ and replace the NOT by $e$.
* Otherwise keep all of $X$ and set $`Y=t`$. On the set $D$ where $`g(x,t)=e`$, the NOT can be replaced by $`1-e`$. Outside $D$ the desired answer is necessarily $`1-e`$. Retain the exact positive wire $`g(x,t)`$ and combine it with the modified continuation using the same binary connective. It passes the continuation on $D$ and forces $`1-e`$ outside. No cost is paid twice for a shared gate.
* If $`v=0`$, use the neutral restriction alone.

This is the [Cruz step](https://eccc.weizmann.ac.il/report/2026/361/download/), also [Thompson, Lemma 5](https://zenodo.org/records/25165298), in the two dual forms. We additionally credit the removed binary gates while retaining the first wire for correction.

**Count by live wires.** Write the trimmed circuit as a list of live wires, with steps permuting wires, copying one for fan-out, adding a constant, consuming two for a binary gate or consuming one for a NOT. Start with one live wire per used input and end with just the output. A topological traversal does this by copying before reuse and consuming at the last use. No wire dies unused because of trimming. Wires can carry equal values and occupy distinct slots.

Mark a live wire when its **original** value is constant throughout the chosen full branch restriction. Initially at least $`b+e(R)`$ wires are marked. At the end none are marked, since the output on that restriction is the nonconstant $f$. Copies and free constants cannot decrease the number of marks. A NOT preserves it. A binary gate receiving two marked wires produces a marked wire, so it loses at most one mark. A binary gate receiving one marked wire also loses at most one. All gates losing a mark can be bypassed or constant-folded. This saves at least $`b+e(R)`$ binary gates.

For this ledger, simulate exactly up to the first NOT. After its removal the simulation need agree only on $D$ in the correction case, and everywhere in the forcing case. Every original marked value can still be replaced by its constant on this domain. When it is read, bypassing a binary gate thus preserves the required agreement. Retain the exact pre-cut value of $g$ everywhere. The final binary correction costs at most the one gate saved by removing the NOT. The child circuit has size at most $`s-b-e(R)`$ and at most $`\max(v-1,0)`$ NOTs.

In fact one may take a separate initial wire per direct input use, duplicating inputs before counting. If $`d_X,d_Y,d_Z`$ count arcs from these input groups into charged gates of the trimmed circuit, the first step saves at least $`d_Z+\min(d_X,d_Y)`$ total gates. This is a circuit-dependent strengthening. In a redesigned circuit only the essential-input guarantee was assumed.

Apply this same inequality to the new child circuit, trimming again. Each subsequent auxiliary root is $h$. The essential input counts telescope to $`a_R-m`$, giving (7). To prove (8) fix the two children oppositely and propagate constants, using the same count with no cut or correction. The output is again nonconstant. A constant root alone would not justify that last assertion.

## Verification

[Charge.lean](Charge.lean) implements live lists (`Tape`) and reusable output wires (`Stock`). The latter is a pool of Boolean functions built from the surviving inputs and constants by appending binary and unary gates. Equal functions may share one wire. `prune` checks the decrease of the number of marks against binary cost. It preserves the entire first positive signal and checks agreement on the chosen domain for every live value. `halve` and `two_blocks` verify the two cases and the final size and NOT inequalities given the mark count, the source projections, the forcing property of the input wires, the neutral point and a nonconstant output. For the two cubes those premises follow from input wires or constants and the indicated endpoint evaluations. The second declaration includes zero NOTs. From the repository root run

```sh
ticket=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host
(cd lean && lean --trust=0 "../$ticket/Charge.lean")
```

Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound` for all three declarations. Compilation from a trimmed DAG to live lists, reading back a circuit from the stock, applying the concrete K3 counts, iteration and the asymptotic conclusions are hand arguments. The extra size credit leaves the witnessed asymptotic NOT budget unchanged.
