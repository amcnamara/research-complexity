# Redesigning the map to a weight split

**SEPARATION · candidate for extraction.** The unrestricted polynomial question remains open. On a single family, using the reviewed sparse matching premise, positive maps have nearly linear price while **every raw projection costs at least a nearly quadratic amount**. Every cheaper redesign faces a restriction on its preprocessing, even when the clips and the threshold have unrestricted depth. The structural reductions giving this test are unconditional.

## The optimization

One binary AND, binary OR or unary NOT costs one. Constants, inputs, wires, fan-out and depth are free. Use exact nonuniform DAGs. For one total increasing $f$ on $n$ inputs minimize

```math
t=N+\text{joint positive gate count of }P,K,L,U
```

over all lengths, positive maps $P$, splits $`K(y)=[|y|\ge p]`$ and increasing bits $g$ on $N$ independent inputs with

```math
f=g(P),\qquad L=g\lor K,\qquad U=g\land K .
```

Both latter identities hold everywhere. The function $g$ needs no separate supplied circuit since $`U\lor(L\land\neg K)`$ costs three more gates. Count physical gates once. All upper estimates below may buy whole copies and then charge each copy. A raw projection uses only original coordinates, repetitions and constants for the map. Every part of either representation may vary with the instance.

For a one-NOT source of size $s$, the question about one polynomial in $`n+s`$ is the [previous total majority question](https://github.com/amcnamara/research-complexity/blob/66995a67ec90014b9763ae37f09b6998597a6203/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-code/statement.md#the-two-representations) by [the decoder comparison](evidence.md#what-is-being-reused). It is counted once. Denote minimum positive gate count by $`S_0`$.

## A reduction surviving changes of map

Write the source $`f=A\lor(B\land\neg G)`$ with positive $`A\le B`$. Expand each input to an OR of $r$ row ANDs of $r$ independent majorities on $M$ bits each. Here $M$ is odd. With decoder $D$, the expanded source $`F=f\circ D`$ has length $`l=nr^2 M`$ and price $`s+O(l\log^2(2M))`$. Use the live winners $Y$ and losers $Z$ where $`A(D)=0,B(D)=1`$.

For a representation of $F$, at label $j$ compare live winners with $`P_j=1`$ to live losers with $`P_j=0`$. A true witness is a set of ones of a winner contained in no such loser. Dually choose zeros of a loser that are never all zero at any such winner. A width is the worst minimum on that side. The witnesses may be different at every word.

**Even one short side per label suffices.** If at every label either width is at most $`M/32`$, then

```math
S_0(f)\le2s+16(t+1)
\quad\text{when }8^h\ge4N,\quad r\ge16h,\quad h\ge1 .
```

This is [equation (5)](pullback.md#finite-estimate) with one cell. [The pivotal restriction (1)](pivots.md) simplifies all short-sided labels under the **same** substitution, irrespective of the number of terms describing a witness family. New independent words may be above the encoded winner or below the encoded loser. This is where off-image monotonicity and the global clip identities pay for a positive computation. The restriction leaves an array problem, solved by a second common choice of rows and columns. It yields an exact deterministic circuit for $f$.

[Equation (9)](cuts.md#filtering-by-shared-signals) permits cutting arbitrary internal signals and paying per **attained** live pattern, with the width test applied separately in each row. [The universal consequence](cuts.md#universal-implications) is that polynomial price with a polynomial number of such patterns and either width per label at most $`C(l+1)^{1-\delta}`$, for fixed $`C\ge1,0\lt\delta\le1`$, is equivalent to polynomial last-NOT deletion. This includes raw projections and answers the separate per-port product question in [the earlier global test](https://github.com/amcnamara/research-complexity/blob/ab90b056fcf6bedc13bbb690bac801c51a3add12/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-cells/ports.md#statement). No such width condition follows from positive gate count alone.

## A price separation and a test of every cheap code

Use the [reviewed sparse matching premise and two-child comparison](cuts.md#a-quantitative-distinction-on-the-same-functions). Along an unbounded sequence of lengths $l$, one expanded family has a one-NOT source and a genuine positive encoding of cost $`l^{1+o(1)}`$. Simply take $`P=D`$ and the original independent parent with its two weight clips. Every representation with the one-sided width bound above, even allowing new branches and a new guard, costs at least $`l^{2-o(1)}`$.

For **any** representation costing at most $`l^{\alpha+o(1)}`$, fixed $`1\le\alpha\lt2`$, the following necessary conditions hold.

* [Equations (11)–(12)](cuts.md#a-quantitative-distinction-on-the-same-functions) force at least $`(2-\alpha-o(1))\log_2 l`$ distinct label functions on the live set whose **two** widths each exceed $`M/32=l^{1-o(1)}`$. Their joint values on winners realize at least $`l^{2-\alpha-o(1)}`$ patterns. Even one such label needs more than $`M/32`$ raw inputs in its cone, since the ones or zeros on all its read inputs suffice as a witness by monotonicity. Connecting them costs at least $`M/32-1`$ gates, giving a matching exponent one for the unrestricted minimum. The costs of different cones cannot simply be summed.
* [Equations (16)–(19)](measures.md) give fixed uniform sets of winners and losers before seeing any circuit. Except on a fraction at most $`l^{\alpha-2+o(1)}`$ of either set, every certificate of the independent bit touches such a label requiring a large witness at the sampled word itself. The exceptions can depend on the circuit.
* [Equations (13)–(15)](layers.md) and [the signed extension (23)–(25)](signed.md) show that even polynomial-size descriptions of the label vector with unbounded fan-in AND and OR and arbitrary NOTs require AND/OR depth at least $`(1-o(1))\log_2 l/\log_2\log_2 l`$. The bound concerns preprocessing alone. It survives an internal cut with few patterns as specified in (15).

## A guard can agree without providing a usable crossing

[Equations (20)–(22)](swing.md) first test the independent weight boundary. They then allow changing any uses of encoder wires originally one on every live loser to one and any uses of wires originally zero on every live winner to zero. This includes repeated old guards. If these changes can reach a high word on every winner, or a low word on every loser, the two extreme settings already give a positive rewrite at linear cost in the supplied sizes. For partial coverage (21) isolates the exact pair left to separate.

On the family above, the cheap encoding matches the old guard exactly. Yet **all** such changes together can move the threshold on at most $`l^{\alpha-2+o(1)}`$ of each test set for each cheap redesign. An example of an off-image fall alone would not give this conclusion.

**Remaining decision.** The current tests permit a bank of deep positive signals with many attained patterns and long witnesses at live inputs. The displayed cheap decoder realizes this possibility. A positive resolution still needs a construction for every one-NOT source. A negative resolution must overcome even these encoders and exclude every fixed polynomial, far beyond the exhibited power gap. A concrete next test on this family is whether $`O(\log l)`$ distinct exceptional labels suffice at price $`l^{1+o(1)}`$. Equation (19) then forces every certificate on almost all tested inputs to use a positive fraction of them. The decoder construction uses up to $`n=l^{o(1)}`$ distinct labels and does not give this logarithmic upper bound.

[Sources and replay](evidence.md) separate prior statements, assumptions, finite tests and the scope of the two Lean files. Independent review and priority remain open.
