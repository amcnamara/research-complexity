# What a uniform canonical-pair argument would have to prove

This note concerns the [uniform obligation](../../../../../../OBLIGATIONS.md). It identifies where the [large-rank tradeoff](tradeoff.md) applies to canonical pairs and a precise remaining test for **one machine**. It claims no unrestricted lower bound.

## A fixed readout with every explicit description available

Use [Pudlák, Definition 8 and Lemma 5.5, pp. 26–27](https://arxiv.org/pdf/1601.01487v2#page=26). For the total End-of-Line relation $R$ with padded witnesses, the two sides are

```math
A_b=\{(I,C):\ \forall w,\ R(I,w)\Rightarrow C(w)=b\}.
```

Use well-typed pairs and the End-of-Line convention of [the published agreement reduction](https://github.com/amcnamara/research-complexity/blob/790b23967a1880989666a6c128dd671d731a0c2f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-source-scope/agreement.md), including its handling of malformed instances. The readout $C$ is supplied. Both sides use agreement over **all** valid answers. A separator is a single deterministic machine polynomially clocked on all strings, correct on both sides. It need never recognize either side or return a witness.

Take the [explicit locality-two format](https://github.com/amcnamara/research-complexity/blob/ee3cc7d45d283b7540a2b898c227d09072a387fd/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-mixed-menus/mixed.md#the-shared-print) with fixed width $m$ per vertex, fixed two-name rows and total description length $N$. Padding unused arguments or expanding smaller truth tables costs polynomial time. The lengths are strictly increasing for $`m\ge2`$. Write $X$ for the entire description. There is a polynomial-time template $`T_m(X)=(I_X,C_m)`$ with the following properties.

* All its bits are constants for this width except one literal copy of each bit of $X$, in a designated field. Its length is polynomial in $N$ and can be made strictly increasing.
* On syntactically legal, valid-source descriptions, the set of possible answers to $`C_m`$ on witnesses for $`I_X`$ equals the set of first bits of non-source endpoints of $X$, including the mixed case.
* The topology is generated uniformly from the width. The bit readout is always the first vertex coordinate. In particular the machine still receives the entire variable part $X$.

Here is a direct implementation as a representation argument. Use a fixed circuit layout evaluating the supplied table rows of $S,P$ on any proposed vertex by multiplexing the named coordinates and then selecting a truth-table bit. Syntactic bounds on names, the distinctness convention and the [three source conditions](../../../../../../CONTROL.md) are fixed Boolean tests on the fields. On valid descriptions, at a vertex where both mutuality equalities fail replace both proposals by the vertex itself. Else keep the proposals. The replacement makes a loop at each isolated vertex. It deletes no mutual edge and creates no cross edge. Thus a permissive forward or nonzero reverse failure in the new circuits is precisely a non-source endpoint, since the source's forward edge is reciprocal. On invalid descriptions one may select a fixed valid one-edge instance. Only promised inputs enter the inference.

Use a circuit description with a shared list of constant gates for the fields of $X$ in the two outputs, with one value bit per gate. If the two maps are required as separate circuit strings, there is a simple way to keep the single-copy property. Use a **joint** multi-output encoding as the template, with a polynomial-time expansion to the two separate circuits for the ordinary canonical pair. In the separate encoding one can also duplicate the field in both circuits. Copies of a literal preserve the gate count after substitution and cannot raise affine rank. All other names, delimiters, readout and padding are fixed for the width. Fixed slots with polynomial padding give strictly increasing lengths. If padding witnesses, the readout ignores the padding. All operations here, including conversion between formats, are polynomial in the full explicit length. The literal-substitution assertion concerns these specified layouts.

The restricted [wiring cube](https://github.com/amcnamara/research-complexity/blob/ee3cc7d45d283b7540a2b898c227d09072a387fd/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-mixed-menus/mixed.md#the-shared-print) inside this template therefore inherits (6) with the very same $n$, rank, gate budget and reply count by substitution. The two promise sides and uniform law on the selected parameters are preserved. A bound in the longer length must first be converted to a bound in $N$ or $n$. Even fixed extra polynomial expansion can change the gate exponent in (6).

In contrast, a machine separating the template for **every** promised $X$ at all widths would separate the full explicit problem by composition. The [opposite direction from ordinary canonical pairs](https://github.com/amcnamara/research-complexity/blob/790b23967a1880989666a6c128dd671d731a0c2f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-source-scope/agreement.md#removing-the-supplied-circuit) uses the published projection to locality two. Thus a uniform separator on this entire template family, a uniform explicit separator and a uniform canonical End-of-Line pair separator are equivalent subject to that reduction. For any fixed other PPAD relation whose reduction decodes every solution, compose the supplied bit circuit with that decoder as in Pudlák's Lemma 5.5. No single time bound is inferred for arbitrary unclocked reduction descriptions.

## A same-width test for one bit machine

There is a stronger location constraint one can put on a uniform lower bound. **Delete the whole quadratic cube** at each sufficiently large width. This is a uniformly recognizable set. Generate the fixed layout of that face and compare all constant positions. Its free bits determine the colour by the displayed dot product. Consequently any uniform separator of the remaining promised descriptions extends in polynomial time to all promised descriptions. For the template the same test is applied to the recovered fields. Small widths can always be patched by a finite table.

There are public examples of both colours outside the deleted face at each sufficiently large width. Give $P$ constant value zero, and $S$ the constant $`0^{m-1}1`$ for blue or $`10^{m-1}`$ for red. Use fixed dummy names. Each graph has just one mutual edge out of zero. On the quadratic face the predecessor is nonconstant because of the progress-controlled retention of a cell. This distinguishes the examples even at the level of the maps.

Let $`D_b(m)`$ be the remaining promised descriptions of colour $b$ at width $m$. The following criterion is equivalent to **nonexistence** of one uniform separator. For every program $p$ and positive clock exponent $d$, and every lower width bound, there is a larger width $m$ and a pair

```math
X_0\in D_0(m),\qquad X_1\in D_1(m),\qquad\space
A_{p,d}(T_m(X_0))=A_{p,d}(T_m(X_1)).
```

Here $`A_{p,d}`$ is a single bit machine with timeout and malformed outputs defaulting to zero after $`(L+2)^d`$ steps on strings of length $L$. **One of the pair can be required to be the public example of its colour.** The criterion also works directly on $X$ with the identity in place of $`T_m`$.

Indeed, suppose there is no such collision with an example beyond some width. The two examples have different output bits. Every remaining promised input must give the same bit as its own example, since otherwise it agrees with the opposite example. XOR the test's output with its value on the blue example at the input width. This is a uniform polynomial-time decoder, using two clocked evaluations, polynomial-time framing, the deleted-face rule and finitely many patches. Conversely a uniform separator rules out these collisions. This argument permits even a freely chosen orientation of **one** fixed bit per width. It does not permit a fresh test program per width.

## Finite menus have different quantifiers

Take a fixed finite vector of $q$ uniformly clocked bit machines on the template. Clocks and programs may be unrelated. They can include any fixed polynomial-time changes of representation, charging the new lengths. A sufficiently large fixed common clock and finite code budget include them.

1. **Collisions across widths.** Uniform nonseparation is equivalent to requiring for every such menu one profile occurring at arbitrarily large widths on **both** remaining sides. This is the [finite profile criterion](https://github.com/amcnamara/research-complexity/blob/639125b80b039893ca59c33ab1ceb731bb489116/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-one-machine/pairs.md#the-missing-lower-bound) applied after deleting the easy face and composing with the template. Otherwise each of the finitely many profiles eventually has at most one colour and a single hardwired decoder with finite patches suffices. There is no requirement that the two widths coincide.
2. **Collisions at the same width.** The existence of some finite menu with no opposite profile collision within any sufficiently large width is equivalent to a uniform polynomial-time separator on the explicit problem **with constant advice per length**. In one direction supply the width-dependent profile table of at most $`2^q`$ label bits, use the menu on the generated template and handle the deleted face and small exceptions as above. Conversely, with $a$ advice bits use the $`2^a`$ uniform programs obtained by hardwiring all possible advice strings. Each extracts the explicit fields and runs the clocked computation. One coordinate separates that whole width. The same statement holds for the specified templates alone since their lengths identify widths. We do not transfer constant advice through a general variable-length reduction.

This exposes the extra requirement for a simultaneous same-width collision proof. It would have to rule out even constant length advice. The single-bit calibration does not pay for an unknown table on many profiles. Nor does arbitrary circuit choice per length imply such a uniform finite menu.

## First missing implication

The high-rank estimates give collisions of a particular restricted kind on a set which the uniform criterion can discard entirely. In fact, at any width with both colours, a transcript with no opposite-colour collision on the cube would admit an exact free decoder, contradicting (6) in its range. But a fixed polynomial-time bit machine can read the visible address fields and evaluate the quadratic on that set. Uniformity places no bound of the kind in (6) on every possible implementation of the machine. A route through the criterion needs a same-width collision against **each** fixed clocked machine on the remaining descriptions, or cross-width profile collisions for all fixed finite menus there. Both must allow all explicit fields, all clock exponents and unbounded widths. Neither follows from a restricted lower bound even with arbitrary length-dependent choice of the restricted tests.
