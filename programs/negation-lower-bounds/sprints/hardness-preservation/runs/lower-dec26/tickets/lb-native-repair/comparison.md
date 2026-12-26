# A size separation sufficient to rule out universal repair

The [conditional obstruction](criterion.md) admits a sufficient premise entirely about **ordinary** circuit size. This is also an exact comparison on a particular class of encodings. No deterministic circuit lower bound for that class is claimed.

Use binary AND, binary OR, unary NOT, free constants and fan-out, arbitrary depth and sharing. For an $s$-bit predicate $F$ let $`C(F)`$ be the minimum ordinary size and let $`V(F)`$ be the minimum size of a Boolean circuit $`A(u,w)`$ for which
```math
F(u)=1\quad\Longleftrightarrow\quad \exists w\ A(u,w)=1 .
```
Circuit descriptions and witnesses are nonuniform, with the circuit fixed before all inputs and the witness chosen for an input. Unused witness bits can be dropped. In particular $`V(F)=O(s)`$ allows only linearly many used guesses.

**Sufficient premise.** Suppose for each sufficiently large power of four $s$ there is an $s$-bit predicate with $`V(F)=O(s)`$ and $`C(F)\ge2^{\epsilon s}`$, for one fixed $`\epsilon\gt0`$. Then the class of repeated-label projections in the question contains a family preventing **every** joint repair. No address inputs or mandatory flags need to be added to this family. Multiplicity two suffices.

## A comparison with polynomial additive cost

Use the incidence code of [the controls](controls.md) at length $`m=2s`$ with positions labelled by two flags each, giving $`d=4s`$ flags. Its dimension is at least $s$. Choose $s$ positions on which the code projects surjectively to the message cube. Indeed, $s$ independent columns of a generator matrix give such positions. Write $`\pi`$ for that projection. Keep as words exactly those codewords $z$ satisfying $`F(\pi z)=1`$, represented by their one-flag-per-position supports. Let $`f_F`$ be the resulting (2) with the same easy threshold $E$ as in the controls. It meets the separation condition (1) there, and when $`V(F)=O(s)`$ has linear verification cost since we can verify all parity checks, the flag format and the acceptance of the selected coordinates.

For an absolute polynomial $p$ we have
```math
C(F)-p(s)\ \le\ M_{\rm mon}(f_F)\ \le\ 2C(F)+p(s). \qquad (3)
```

For the lower inequality, the surjective linear projection has a linear right inverse into the code, fixed in advance. Each code bit of its image is a parity of at most $s$ input bits, so forming all bits and their complements costs $`O(s^2)`$ ordinary gates. Feed these as the two flags per position to a monotone circuit for $`f_F`$. Exactly $m$ flags are present, strictly below the threshold. The only possible word is the specified codeword, and the output equals $F$ on the message. No negative label is placed in the clique graph. This substitution is solely a comparison of circuit sizes.

For the upper inequality use the polynomial monotone flag elimination in [the controls](controls.md), checking code constraints alone. If $E$ fails, either some position loses both flags, or the surviving flags specify exactly one codeword. Require at least one surviving flag per position and use the two flags of each projected position as the true and false indicators of a message bit. Evaluate an ordinary circuit for $F$ in both polarities. Each AND uses AND on the true indicators and OR on the false indicators, each OR uses the reverse pair, and NOT swaps the wires. On a complete unique word these indicators are correct. Take the conjunction of successful survival with the true output, then OR with $E$. If any contained word was admissible, it survived the elimination. Thus the circuit is exact on the whole flag cube. This charges at most two gates per ordinary binary gate.

With the stated premise, (3) supplies the exponential lower bound required by [the conditional obstruction](criterion.md). The construction there then rules out arbitrary additional pins even with independently chosen new output groups and covering sets. Conversely, within this encoded class, exponential monotone hardness already forces exponential ordinary size for the message predicate. A large number of separated words alone cannot give the separation.

## Lengths and limits of this conclusion

An infinite sequence of lengths with the size gap gives an infinite sequence of obstructions. If necessary pad each message to the next power of four by ignoring the extra inputs and keep a strictly increasing subsequence. This multiplies the length by less than four and preserves the exponential scale. The proof of the obstruction is uniform in the proposed fixed positive density and exponent. Thus if a family is required at every native length, under the [sparse matching premise](https://github.com/amcnamara/research-complexity/blob/4843c98aff0e557a4c2ce10afea5cb360da6ee4e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-density/stars.md) one can use the single-occurrence star family at the other lengths. These easy-to-repair lengths cannot supply a repair working eventually on the whole family.

In particular a universal affirmative repair theorem would exclude an exponential deterministic size gap for linear existential size. This is a nonuniform implication. No converse for unrestricted projections follows from (3). The earlier hard sparse matching theorem is about monotone size and does not give this ordinary size premise.
