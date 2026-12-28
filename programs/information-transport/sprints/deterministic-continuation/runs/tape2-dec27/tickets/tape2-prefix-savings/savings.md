# A necessary price for each saving and for simultaneous sharing

Use [the model and notation](rigidity.md). The parent [two-core test](../tape2-prefix-intact/slices.md#a-simultaneous-test-on-the-unmasked-core) requires **different** cores $H_1,H_2$ at the same unmasked setting with
```math
 C(H_i)\le c-t,\qquad
 \mathrm{dist}(H_1,G)+\mathrm{dist}(H_2,G)\le16bB .
 \qquad (1)
```
Both preserve the nonfield data and literal observations. Each is hidden on its assigned columns at $J=2$. The following price tests make no assumption of randomness unless indicated. They apply before asking whether the cores can be used inside complete YES words.

## Choices of scratch values

For a core $H$ and each live address $v=(x,D)$ of [the field](rigidity.md), define
```math
 A_H(v)=\{s'\in\{0,1\}^2:H(v,s')=G(v,s')\} .
```
Here the suppressed field bits are $Z_1=y=0$. Let $a_H$ be the minimum number of actual gates in a two-output circuit computing any choice $`\sigma(v)\in A_H(v)`$ everywhere, with free constants. Put $`a_H=\infty`$ if some set is empty. Only **live** errors enter this definition. Let $p_H$ be the minimum number of gates in an implementation of $G$ allowed one call to $H$, in the [one-copy model](rigidity.md#one-copy-theorem).

For every allowed $H$,
```math
 c-C(H)\le p_H\le a_H+10 .
 \qquad (2)
```

The left side follows by inlining an optimal implementation. On the right, use $`\sigma`$ when $Z_1=0$ and forward the original two scratch bits when $Z_1=1$. This costs two multiplexers sharing a negation, seven gates. Conjoin the output with $`Z_1\lor\neg y`$ for three more gates, clearing **any** changes in the inactive field. With no such changes the final three gates can be omitted. Constants at unit price can be simplified after inlining, since the result is nonconstant.

Conversely on the typical seeds of the one-copy theorem with $T=2t$,
```math
 \min\{2t,a_H\}\le p_H .
 \qquad (3)
```

If $p_H\lt2t$, fix the live bits and the two external scratch inputs to zero, leaving the field data and argument free. On this subcube the only possible use of $H$ is to return a correct copy at that very address. The two query scratch wires therefore give a choice circuit. They precede the call and require at most $p_H$ gates. The bound holds simultaneously for both cores, also for pairs chosen after the seed.

Thus **each** core in (1) must satisfy $`a_H\ge t-10`$. The threshold for this particular recovery method is tight within ten gates for every pair. High price of that method is only a necessary condition for an actual saving.

### Small and scattered errors

If every live address has an available scratch setting and there are $m'$ live addresses with any change, then $`a_H\le 7\max(0,m'-1)`$. Separate the listed addresses by a binary decision tree. On each nontrivial node some address bit varies. Split on it into two nonempty groups and recurse. Each leaf outputs a chosen clean pair for its listed address. Every unlisted address accepts every choice. Each internal node uses at most seven gates for two three-gate multiplexers and their shared negation. If only one scratch output needs to vary, four gates per internal node suffice.

Consequently, unless an address is corrupted on all four copies, each saving requires $`m'\ge1+(t-10)/7`$ for $t\gt10$. At a nonzero column point every nonempty hidden unit in a given scratch copy must also change at least two coefficients. The conditions are different. A unit may change many coefficients yet permit a single clean setting throughout. A fixed clean setting on all live inputs makes a saving of $t$ impossible for large $n$.

## Sharing between the two cores

Consider any **joint** circuit for $H_1,H_2$, not necessarily two minimum realizations. A selector of cost $k'$ on the raw inputs may choose which of their answers to use. Suppose it chooses a correct answer everywhere. A single output multiplexer costs four gates, including the negation. If the joint circuit has size $g$, then
```math
 g\ge c-k'-4 .
 \qquad (4)
```
If the selector is correct just on the live field, both cores agree off the field and the three-gate mask from (2) suffices on the inactive field. In that case use $c-k'-7$ instead.

In particular suppose the errors of the two cores are separated by a single input bit, with opposite fixed values on the two error supports. The selector is free. When both circuits cost at most $c-t$, realizing both outputs in a common graph requires at least $t-4$ gates **outside each output cone** if both cones have size at most $c-t$. The union size is at least $c-4$ regardless of cone sizes. Given two such implementations, sharing compatible common subgraphs is limited to at most $c-2t+4$ gates. This addresses actual ordinary gate costs, including internal sharing. Under a stronger implementation hypothesis where one circuit generates either answer depending on a control input, wire the separating raw bit directly to this control, choosing its polarity for at most one gate. Such a circuit must already cost at least $c-1$ gates.

There is no premise in (1) granting cheap joint computation. Two independent realizations might have little in common. The [hidden pair](patterns.md) attains the hard side of the one-copy test with separated supports, so (4) remains an independent necessary condition on how much of the circuits could be shared.

## Testing the actual wires of a proposed saved circuit

There is also a test that allows access to **all internal wires**, unlike (3). Fix any circuit $\Gamma$ of size $g$ for $H$. Let $p$ be the fewest **additional** gates with those wires available that produce the original seed prediction on every live address. Other outputs of this added calculation are immaterial. Then

```math
 c\le g+p+6 .
 \qquad (6)
```

Indeed compute the AND of $Z_1$ and the existing output, the negations of $Z_1$ and $y$, the AND of those two negations, the AND of that signal with the new prediction, and the OR of the results.

A sharper bound for sparse discrepancies uses the same wires. Suppose $p'$ added gates compute a bit on all core inputs indicating exactly where $H$ and $G$ differ. XOR with the original output takes four gates by intersecting the OR with the negation of the AND. If $e$ old gates can be discarded after implementing that correction, then

```math
 c\le g+p'+4-e .
 \qquad (7)
```

The indicator must include any inactive changes too. Both tests also work with constants of unit cost after propagation. In particular a circuit of size at most $c-t$ cannot expose the correct live prediction on an internal wire. It cannot even expose it using fewer than $t-6$ further gates. Recovering the actual discrepancy with net cost below $t-4$ is impossible. This excludes keeping an accessible original prediction and applying any subsequent patch, however complicated that patch is. It does not show that an arbitrary implementation of the hidden function has to expose this signal.

For completeness, a core with **only** inactive edits cannot save $t$ by (2). With even one live edit, the reverse transformation from $G$ to $H$ by a single use of $G$ costs at least $2t$ on the good seeds, since changing the scratch alone never alters the true live answer. This reverse price and the repair price measure restricted constructions, distinct from $C(H)$.
