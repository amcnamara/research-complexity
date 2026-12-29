# When can one query dispense with the graph?

[Earlier one-bit computation](https://github.com/amcnamara/research-complexity/blob/d3706f5b97d468da6daa3ad73a1f2155d7fafec3/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unsupplied-vote/levels.md#model) · [Pointwise identities](Pairs.lean) · [Finite controls](pairs.py)

**Ordinary criterion.** Use a partition of all binary strings into four sets

```math
 F_0,\ F_1\in\mathrm{coNP},\qquad C_0,\ C_1\in\mathrm{NP}.
```

All four sets are pairwise disjoint, empty parts allowed. The required bit is $i$ on $`F_i\cup C_i`$. The first pair must reduce to the **canonical disjoint coNP pair of End of Line**. This means a uniform polynomial-time map to a source-valid circuit graph on every input, with every answer having bit $i$ on $`F_i`$. The map is unconstrained as to colours on $`C_0\cup C_1`$.

These partitions describe exactly the total languages of $`E_1`$. For **any fixed such partition** its bit can be decided by polynomial time with only one NP query exactly when there exist two NP sets $`X_0,X_1`$ satisfying

```math
 X_i\cap C_{1-i}=\varnothing\quad(i=0,1),\qquad
 (F_0\setminus X_0,\ F_1\setminus X_1)\ \text{is P-separable}.
 \qquad (1)
```

The separator outputs $i$ on the remaining side $i$, with arbitrary answers elsewhere. The sets $`X_i`$ may overlap each other. In particular to obstruct **all** redesigns one must rule out every such pair of additional certificates. The failure of one proposed orientation does not suffice.

## Conventions and comparisons

Take total binary languages throughout. For $`E_1`$ the graph consists of arbitrary explicit Boolean circuits $S,P$ on $m$ bits with $`P(0)=P(S(0))=0\ne S(0)`$. Count only mutual edges, with loops counting twice. Any first bit of a nonzero degree-one vertex can be returned. Isolates are ineligible. The machine may then ask one ordinary NP question depending on the input and this bit. There is one polynomial bound on the entire computation including graph width, indices, queries, postprocessing and all possible histories. All obtainable bits must lead to the correct result. An arbitrary circuit label can be made literal by encoding $u$ as $`(L(u),u)`$ with $`L(0)=0`$. Encode each neighbour, loop invalid names and retain all mutual incidences. This costs a constant number of circuit copies plus linear width.

This is [Pudlák's canonical pair, v2, Definition 8 and (7)](https://arxiv.org/pdf/1601.01487v2#page=26) with the circuit on answers built into the graph. The [earlier convention comparison](https://github.com/amcnamara/research-complexity/blob/790b23967a1880989666a6c128dd671d731a0c2f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-source-scope/agreement.md) handles totalization, padding and other endpoint conventions. Ill-typed reduction outputs off the two sides can be replaced by a fixed valid graph after direct syntax and source checks. In [Lemmas 5.4–5.5](https://arxiv.org/pdf/1601.01487v2#page=27) an arbitrary disjoint coNP pair has a canonical representation for **some** total polynomial search relation, and a search reduction preserving every decoded witness transports its pair. The former does not promise End of Line. For separators compare [Glaßer, Selman, Sengupta and Zhang, 17 February 2003, Section 2.1, Definition 2.1](https://cse.buffalo.edu/documents/selman/NPpairs.pdf#page=5). Their disjoint NP pairs require nonempty sides. Here constant cases are useful, and the two pairs have different complexity bounds.

Use $T$ for deterministic polynomial time with at most one NP question. Write $S_1$ for the **single-valued** strong one-truth-table reduction class $`R^{\mathrm{SN}}_{1\text{-tt}}(\mathrm{NP})`$ of [Hemaspaandra, Hemaspaandra and Hempel, Definitions 2.1–2.2](https://arxiv.org/pdf/cs/9910003v1#page=4). The name $S_1$ here is local to this comparison. Every input must have an accepting transducer path, and every accepting path must give the same question and Boolean table. No restriction is placed on the number of those paths. The following elementary normal forms include constants, negative orientation and skipped queries. Here $d$ denotes a bit-valued decision, identified with its acceptance language.

```math
\begin{aligned}
 T&=\{d\oplus J:d\in\mathrm P,\ J\in\mathrm{NP}\},\\[0pt]
 S_1&=\{d\oplus J:d\in\mathrm{NP}\cap\mathrm{coNP},\ J\in\mathrm{NP}\}.
\end{aligned}
```

Simulate the postprocessor with each possible reply. Take $d$ to be the result on no. The event $J$ is that the question is positive **and** the two results differ. It has an NP witness. For a strong reduction one can also guess an accepting transducer path to obtain its output. Its default has NP certificates for both values by totality and single-valuedness. Conversely guess and certify the default, then output the question $x$ to $J$ with the prescribed XOR table. In $T$ just compute the default. This accounts for arbitrary polynomial postprocessing, even when it inspects the input again.

For reference, [Corollaries 3.5–3.6 and Theorem 3.8](https://arxiv.org/pdf/cs/9910003v1#page=9) identify the strong class with one $`\mathrm{NP}\cap\mathrm{coNP}`$ question and one NP question in either order, place it between $T$ and $`\mathrm{DP}\cap\mathrm{coDP}`$, and give a guarded upper simulation of the latter. A guarded pair of verifiers need be complementary only where the machine actually calls them. A graph can have **two different legitimate replies**. Such a call does not meet the single-valued premise just by having a polynomial-time verifier.

## Four descriptions using the same partition

Each row means that **some** four-set partition as above describes the language, with the indicated additional property. Different rows can use different partitions.

| Class | Requirement on the forced pair $`(F_0,F_1)`$ |
| --- | --- |
| $T$ | Has a P separator |
| $`S_1`$ | Has an $`\mathrm{NP}\cap\mathrm{coNP}`$ separator |
| $`E_1`$ | Maps to the canonical End of Line pair |
| $`\mathrm{DP}\cap\mathrm{coDP}`$ | None |

For the first two rows take $`F_i=[d=i]\cap\overline J`$ and $`C_i=[d=1-i]\cap J`$. Both values of the default have NP and coNP tests. Conversely, given the separator $d$, use $`J=[d=0]\cap C_1\ \cup\ [d=1]\cap C_0`$. This is an NP test. Its answer flips the default exactly where needed.

For the graph row, given a partition use its graph. On receiving bit $z$ ask $`C_{1-z}`$ and flip $z$ if positive. On a forced side the query is negative. On either correction side even a mixed graph gives the right final bit.

Conversely simulate the one-question decoder for each possible original bit $z$. Relabel each endpoint by the corresponding no-reply default $`d_z`$. Let $`R_i`$ express the existence of such an endpoint now labelled $i$. These two NP sets cover the universe by the known source. Define $`C_i`$ by guessing a genuine endpoint, verifying that its branch has a positive query that changes the output, and requiring the changed bit to be $i$. This is an NP predicate charging the same endpoint for all the branch checks and a separate query witness. Two different changed bits cannot occur on one input. Outside the two $C$ sets every possible default is correct. Hence

```math
 F_i=\overline{R_{1-i}\cup C_0\cup C_1}
```

are disjoint coNP sets partitioning the remainder. The relabelled graph witnesses the desired reduction. This is the one-level specialization of [the earlier peak formulation](https://github.com/amcnamara/research-complexity/blob/d3706f5b97d468da6daa3ad73a1f2155d7fafec3/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unsupplied-vote/levels.md#equivalent-description-by-levels), with the additional separation of the forced pair from the correction pair.

For the last row, $`F_i\cup C_i=\overline{F_{1-i}}\setminus C_{1-i}`$ is a difference of NP sets for each $i$. Conversely suppose for each $i$ the strings of value $i$ are $`M_i\setminus N_i`$ for NP sets $`M_i,N_i`$. Set

```math
 F_i=\overline{M_{1-i}},\qquad C_i=M_0\cap M_1\cap N_{1-i}.
```

Every string lies in at least one $`M_i`$. On their intersection precisely one $`N_i`$ holds, giving the partition. This is the complementary-differences calculation of [Theorem 3.8, proof on p. 10](https://arxiv.org/pdf/cs/9910003v1#page=10), written with a separate condition on the remaining pair. Replacing End of Line by a freely chosen TFNP relation gives exactly this last row via Pudlák's Lemma 5.4. This explains the cost of silently replacing the graph by arbitrary total verification.

## Proof of the fixed-partition test

Suppose a completely new computation gives $`v=d\oplus J`$ as in the first normal form. Use $`X_i=J\cap[d=1-i]`$. On $`X_i`$ the result is $i$, so $`C_{1-i}`$ is excluded. At each member of $`F_i`$ where $d$ disagrees, $J$ must be true, hence that input belongs to $`X_i`$. Thus $d$ separates the residual pair.

Conversely choose the separator $d$ in (1). Ask just one NP question. With $`i=1-d(x)`$, its yes condition is

```math
 x\in C_i\ \ \lor\ \ (x\in X_i\ \land\ x\notin F_{1-i}).
```

The last test is in NP by the coNP hypothesis. The question is sound because the guard excludes the opposite forced side and safety excludes the opposite correction. It is complete for a required flip since any missed $`F_i`$ point had to be in $`X_i`$. Flip the default on yes. These arguments also work for $`S_1`$ on replacing P separation by $`\mathrm{NP}\cap\mathrm{coNP}`$ separation, guarding the NP query by the appropriate certificate for $d$.

Consequently $`E_1=T`$ exactly if (1) holds for every partition whose forced pair reduces to the canonical graph pair. The criterion only asks for NP extensions avoiding the *opposite correction*, followed by P separation of the residue. Demanding P separation of the initial forced pair can lose the entire freedom of redesign. For example with both corrections empty the bit is in $`\mathrm{NP}\cap\mathrm{coNP}`$ and a single query suffices, even without any known polynomial-time orientation. Both $`X_i`$ may then be universal. At the other extreme a polynomial-time common-bit separator suffices by taking both $`X_i`$ empty. If $`\mathrm{NP}=\mathrm{coNP}`$ the difference upper bound itself suffices. None of these implications requires deciding whether a given graph is mixed.

## Verification

[Pairs.lean](Pairs.lean) checks the pointwise partition and reply laws, both difference identities and both directions of (1). Its reports use only `propext`, `Classical.choice` and `Quot.sound` or subsets. The complexity bounds and transducer translations are hand arguments. [pairs.py](pairs.py) checks all 192 profiles of two Boolean decoders with their query answers and a nonempty set of graph bits. Of the 160 valid profiles 32 are mixed and 12 have unequal reachable defaults. It checks 32 safe extension and default choices on complementary differences. Replay with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and Lean 4.19.0.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-one-question
python3 -B -Werror "$d/pairs.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Pairs.lean")
```
