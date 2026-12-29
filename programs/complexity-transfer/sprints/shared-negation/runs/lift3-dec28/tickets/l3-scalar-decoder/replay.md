# Read every symbol by blanking all centers once

**Stronger positive decoder on the original stable tests.** All $m$ addresses can be recovered exactly by positive ORs of mixed outputs from two evaluations. The second evaluation blanks **all** centers and fixes NOT outputs to the common complemented digits. Its gates cost at most $s-k$ additional binary gates, shared across all $4m$ edge incidences. The readout costs at most $16s$ more and no new NOT. It neither reads a pure row value directly nor assumes that the circuit performs the second evaluation as part of its decision.

## Fixed inputs

Use the [same full model](erasure.md) and [terminal restriction](../l3-mixed-cuts/triple.md#one-common-transcript) at `103d98289526025c64503e3c08c8eca7f0e64a71`. For clarity, start at all ones and pin both ends of the edges incident to at most $r$ vertices at a time whenever this strictly lowers the actual word $T$. Respect prior pins. Stop at a saturated word $W$ with $T(W)=a$. There are at most $2^k-1$ drops and at most $5r(2^k-1)$ vertices incident to pins.

Fix $m\le r$ independent centers with no incident pins. The match $X$ for any of $16^m$ symbol choices additionally pins their incident edges consistently at both ends. All matches are positive and have $T(X)=a$ by monotonicity and termination. A clean neighbor is unnecessary. Several centers can share a neighbor. Write $E(X)$ for the same word with just the center rows made empty. In the **cut** DAG fix each NOT output to the complement of the corresponding digit of $a$. Every cut wire is monotone and every cut value at $X$ is genuine.

Below $W$ the cut answer AND the cut producers of all guessed ones computes $[T=a]\land C$ for the original answer $C$. At the first mismatch a guessed one must have a genuine zero input because the word cannot exceed $a$. All earlier digits are correct. This is a proof comparison. No copies of it are required in the decoder.

## One indicator

For a center $i$, neighbor $j$ and bit $b$, form the fixed word $Y$ from $W$ by restricting only row $i$ to bit $b$ on their edge and row $j$ to $1-b$. It is negative by the [edge witness](erasure.md#the-two-comparisons). The following lists are chosen **offline** from this word and the circuit, independently of the unknown match. Purity always means the original syntactic classification.

* Take every mixed AND with a pure input from $j$ whose **input value** is zero at $Y$ in the cut. Read its output on $X$.
* Take every mixed OR with a pure input from $j$ whose **gate output** is zero at $Y$ in the cut. Read its output on the cut evaluation of $E(X)$.

OR all these bits, using zero for an empty list. The result is exactly the indicator that the center symbol uses bit $b$ on this edge.

**Opposite bit.** At $j$ the row of $X$ is contained in that of $Y$. Each specified AND has a zero pure input by cut monotonicity. Also $E(X)\le Y$ since $i$ is blank and $j$ keeps the opposite bit. All specified OR outputs are zero.

**Requested bit.** Only row $j$ can lose tuples in going from $X$ to $Y$. Some required cut wire, either the answer or a guessed-one producer, drops from one to zero by the comparison above. A pure wire outside $j$ cannot drop. No required pure wire at $j$ can drop either. Take a match with the opposite bit at $i$. Its row at $j$ is contained in that of $Y$ and every required wire there is one.

Consequently there is a first mixed gate that drops. A low input responsible for the drop must be pure from $j$, because no mixed predecessor has dropped and cut NOT outputs are constant. At an AND this gives a listed gate high on $X$. At an OR there is a pure input from $j$ high on $X$ and the output is low on $Y$. This pure input remains high on $E(X)$ in the cut since $j$ is not a center. Hence that listed OR is high in the second evaluation. This proves the formula even if one OR has a deep mixed predecessor.

## Physical price and distinction from an actual second run

Make one positive copy of the binary gates with constants for the NOT outputs and the blanked ports. The first evaluation is the original DAG. Each original binary gate has at most two pure incidences. Each incidence from row $j$ can be listed for at most four adjacent centers and two bits, in just one of the two lists according to gate type. Thus there are at most $16s$ entries across **all** the ORs. The decoder and decision fit $18s-k$ gates with the original $k$ NOTs. If only the indicators on matches are wanted, both evaluations can be positive cuts. To get all sixteen symbol indicators per center costs at most $48m$ further ANDs. Physical prices beyond $P^8$ are not licensed at saturation.

When $T(E(X))=a$ the second evaluation also uses the genuine blanked values. When the word drops, a local complement can protect a blank, as in [the gate test](erasure.md#a-decoder-that-sees-a-mixed-vector-and-one-scalar). The decoder therefore uses the fixed cut. The [two selector designs](selector.md) illustrate the distinction between a stable context and an open word with a charged comparison. Recovering the full symbol in this experiment is compatible with losing one bit on the original single execution.

For example, in any set of matches with both the same first mixed record and the same **actual** fully blanked mixed record, at most one match can have $T(E(X))=a$. Otherwise the two-run decoder would give identical answers for distinct symbol vectors. The other blanked words have smaller transcripts by monotonicity. This drop on a negative below a positive has the opposite orientation to the paid sign fall in [the single-query test](erasure.md#count-paid-comparisons). Many such drops could share one threshold.

[Blank.lean](Blank.lean) verifies both local gate implications under the first-drop hypotheses and the readout equivalence from the drop and containment conditions. [blank.py](blank.py) tests 32,768 indicator decisions on a local model with four two-bit rows and one shared sixteen-port neighbor. It varies direct products, clauses, pure masking and a mixed predecessor. All frozen readings passed. Substituting actual blank values made 4,096 errors in cases with a pure mask. The toy model tests the readout, with the full host covered by the hand proof.
