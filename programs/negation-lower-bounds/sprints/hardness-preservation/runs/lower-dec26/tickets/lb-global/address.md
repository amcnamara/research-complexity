# One positive circuit for every transcript comparison

**GLOBAL · lower-dec26 · shared circuit obligation.** A rank and every restriction of it can be compared at a variable binary address by one monotone circuit nearly the size of the given circuit. The converse needs at most one copy per bit, plus one for the answer. Both statements refer to exact size and allow arbitrary redesign. For leading zero padding the majority with first input zero is a single AND, absorbed by the bound for unused positions.

## A comparison with no address promise

Fix $n$ raw inputs, one Boolean answer $F$ and $q$ unary NOTs including input negations. Count binary AND and OR, with free constants, wires and fan-out. A *positive* circuit uses only these binary gates. Read the inputs of the NOTs in any topological order as a binary number $R$, most significant first. Keep the gaps. Fewer than $q$ NOTs can be padded on the left by constant zeros.

For any rank $`0\le R\lt 2^q`$ define one function on the **whole** cube of data $x$, address $`z\in\{0,1\}^q`$ and bit $e$. Write $a$ for the integer with bits complementary to $z$.

```math
D_R(x,z,e)=[2R(x)+F(x)\ge 2a+1-e].
\qquad (1)
```

1. From a circuit with $B$ binary gates and $q$ NOTs we get a positive circuit for (1) of size at most $B+4q+1$ for its own $R$.
2. From **any** positive circuit of size $A$ for (1) we get an exact circuit for $F$ with $q$ NOTs, precisely the binary transcript $R$ and at most $(q+1)A$ binary gates.
3. The reverse implication even allows the comparison circuit to read both $a$ and $z$ on the complementary-pairs promise. In (1) alone the input $a$ is absent. One may supply both polarities of $e$ in this promised version.

**Forward.** Replace each NOT output by the corresponding $`z_i`$ at *every* use, including any later NOT input. Retain each original binary gate once. Write $`p_i`$ for the wires into the removed gates and $p$ for the frozen answer. Start with $`y=p\lor e`$. In reverse order replace $y$ by

```math
(p_i\land z_i)\lor\big((p_i\lor z_i)\land y\big).
```

While guesses agree in forward order, the true input to the next NOT equals its frozen input. The first disagreement has $`p_i=z_i`$, so its majority overwrites any later result by the correct comparison bit. Each earlier agreement passes this bit unchanged. With all guesses correct the initial $y$ is right. This uses four gates per position, including positions whose values affect many consumers. Unattained addresses need no special treatment. Fixing any raw inputs or projecting them positively preserves this identity for **the same** comparator and restricted rank. Charge any extra preprocessing separately.

**Reverse.** To read the next rank bit, ask the even cut with the previously learned prefix, next bit one and suffix zeros. This returns that bit. Invert it once, retaining both signs for all later copies. The last query uses the recovered rank and $e=0$. The threshold is now $2R+1$, so the answer equals $F$. This also works for $q=0$. Each query is a separate copy with wires and constants in its address slots. There is no branching cost or hidden negative literal. Each recovered bit is the input to the corresponding NOT.

Let $`C_q(F)`$ minimize total gates over all circuits with at most $q$ NOTs, and $`A_q(F)`$ minimize the positive size of (1) over all whole-cube ranks in range. Thus

```math
A_q(F)\le C_q(F)+3q+1,\qquad
C_q(F)\le(q+1)A_q(F)+q .
\qquad (2)
```

The rank is nondecreasing since fixing an even cut gives a positive circuit. Necessity in (2) does not prescribe a rank, a continuation, a gate order across different designs or even a source circuit. A lower bound must handle **every** choice of $R$.

## What was already available

[Nunley v0.1.0, §11, p. 18](https://hexagonmath.org/pdf/2612.04373v1#page=18) follows a fixed path and sweeps backwards. [Fathi v1, Lemma 7, Proposition 11 and §23](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8) compares at fixed transcripts, decodes by bisection and explicitly permits uncompressed binary ranks. The [exposure comparison](https://github.com/amcnamara/research-complexity/blob/2f5d4b1f1599d7f6e02602ea31b8f6bed7ba940a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-overlap/mixed.md#what-changes-with-a-global-commitment) already proves the equivalence with satisfying all mixed requests for one rank. Each threshold there has its **own** circuit budget. Here $z$ is wired into the removed NOT sites and the same majority sweep. The resulting size comparison is quantitative. When $`2^q`$ is polynomial, enumerating all the separate circuits would also preserve polynomial size. For example one can OR over all constant addresses, requiring the supplied address bits to dominate the chosen ones. Monotonicity of (1) makes that valid. An improvement in polynomial versus superpolynomial thresholds for K3 cannot follow from the change of encoding alone.

These are derivations from the indicated comparisons. Priority is open. The deposits dated 19 and 23 December 2026 match the [digest ledger](https://github.com/amcnamara/research-complexity/blob/12d06029a8b742afed3039fd75b90b930d2a3ca0/metrics/2026-12-25-circuits/documents.tsv). No proof status for either manuscript is assumed.

## Verification

From the repository root run

```sh
d=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global
python3 -B "$d/sweep.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/Sweep.lean")
```

[Sweep.lean](Sweep.lean) checks the majority sweep for arbitrary responses conditional on earlier guesses and the scalar recovery induction. The tree there records possible evaluations of a fixed raw input. It is never a gate count. Both printed declarations use `propext` and `Quot.sound` on Lean 4.19.0. The DAG correspondence and sizes are hand proofs. [sweep.py](sweep.py) charges actual gates, checks every address and recovers the exact transcript. It covers 40,320 three-gate lists over two inputs and constants with unordered binary operands, repetitions allowed and last gate as output, totaling 483,840 address checks. A separate shared example passes 64 checks with total sizes 8, 15 and 47 for source, comparison and reconstruction. No independent review is claimed.
