# The optimal number of other rows per output is linear

**Candidate for [circuit](../../../../../../OBLIGATIONS.md).** The quadratic cost from [the common-set argument](https://github.com/amcnamara/research-complexity/blob/166f70161083fa02389c381a32c7529a979a3090/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-intrinsic-errors/support.md) disappears when addresses can vary with the requested print. With $`m=2^w`$ coordinates and $`N=2w+1+2m(2w+6)`$ printed bits, the optimal maximum is $`\Theta(m)=\Theta(N/\log N)`$. The union of possible nonlocal addresses still needs quadratic size in $m$.

Use the full ordered locality-two [forced-colour promise](../../../../../../CONTROL.md). One law acts on Boolean columns, with exact terminals and NOT, and commutes with simultaneous coordinate renamings fixing colour. Each $`B_x`$ is fixed from the requested row $x$ independently of the operand values. Count other rows, allowing both operand bits at a read. A hit is a local error of a generated binary gate on the approximate values of its parents. For the lower bound require that for a common $`L=o(N)`$ every row admits a hit in at most $L$ gates but any circuit of at most $L$ gates hits only $`2^{o(N)}`$ rows.

| Result | What it assumes or preserves |
|---|---|
| [Construction](local.md) and [exact price](sharp.md) | The previous law can be reproduced at every gate of every circuit using exactly $`18m+1`$ other addresses in the worst case. The constant is for exact reproduction. One positive name cell per slot suffices. The rule is uniform with polynomial work per bit. |
| [Matching lower bound](matching.md) | Any law satisfying the hit conditions needs at least $`(m-2)/2`$ other addresses on each of exponentially many outputs. Their witnesses can have arbitrary sharing. Even unbounded access at globally fixed outputs cannot avoid the bound. |
| [Adaptive version](adaptive.md) | The order of growth remains linear for worst-case deterministic adaptive reads if the operation must work on **arbitrary** column pairs. This separate result uses disjoint certificates under the matching group. |
| [Easy padding](padding.md) | One gate may hit exponentially many easy prints while retaining both separator comparisons, once the sparsity requirement is dropped. The guard is computable with $`O(m)`$ ordinary gates. |
| [Logarithmic variant](groups.md) | Dropping sparsity also allows $`w+1`$ other rows with the smaller-length transfer and a polynomial overhead in the reverse direction. The same-length constant comparison is left open for that variant. |

## Cost of the answer

For the main construction every individual row can be hit with $`18m+1`$ gates. The identical numerical bound on probes has a different proof. Every DAG of size $s$ hits at most $`4m^2+18m+3+\lfloor s/(m+1)\rfloor`$ rows. The physical circuit costs satisfy

```math
C_{N_0}\le H_N\le C_N\le(10+o(1))H_N,
\qquad H_N\ge(2-o(1))N.
```

The smaller size uses $`m=8m_0`$ for sufficiently large powers of two. The directed test charges one rooted DAG of AND, OR and NOT gates with free fan-out in every topological order. The ordinary cost minimizes over all completions. Both leave mixed answers free. These costs transfer unchanged because every generated gate agrees with the earlier model. On malformed columns the operations can differ. The large-probe lower bound also holds when the example family has a constant answer. It gives no superpolynomial bound on either answer cost. The first missing implication for the unrestricted circuit obligation is a superpolynomial estimate for the actual forced labels.

## Where a lower bound on ordinary separators first fails

The failed step is to turn a lower bound for **covering** rows by local errors into a requirement that separators generate such a cover. In the main law almost all of this error generation can be eliminated syntactically on the **entire explicit domain**, without choosing a new completion.

**Redesign lemma.** Take any ordinary DAG with $b$ physical binary gates and any number of NOTs. Insert at most $`\lfloor b/(18m-1)\rfloor`$ binary gates. The resulting DAG has the identical ordinary output on **every bit string**, agrees at all ordinary uses of the original signals, and has no local errors outside $T$ under the [main rule](sharp.md). Thus if $`C_N^{\rm clean}`$ is the minimum ordinary separator cost with this last additional requirement, then

```math
C_N\le C_N^{\rm clean}\le C_N+\left\lfloor\frac{C_N}{18m-1}\right\rfloor.
```

To see this, call a wire positive when it carries the recognized state. Every binary gate outputs a positive state. Raw terminals and their complements are never positive. When following a parent through consecutive NOTs back to a binary gate, the parent is positive exactly for even parity. Thus the designation follows from syntax on generated wires, independently of the data. At an original binary gate with exactly one positive operand give it the binary gate behind that operand as predecessor. Otherwise make it a root. This is a forest on the $b$ physical indices, with depth zero at roots. Its outdegrees are unrestricted.

An empty state has rank zero. Starting and writing a coordinate consume seventeen steps in total, and marking it takes one further step. Explicitly, the rank is the sum of all numerical statuses. A productive gate increases its predecessor rank by one, and any reset returns rank zero. A gate can err outside $T$ only if its rank reaches $`18m`$.

Set $`h=18m-1`$. Pick a least populated depth residue modulo $h$. After each original binary gate in that residue insert **one** OR taking two copies of its output. Redirect every old use, including the designated output if applicable, to this one new wire. In ordinary evaluation this preserves the signal identically. In the law the inserted gate combines two positives, so it outputs the empty positive state and introduces no outside error. All positivity designations at old input ports therefore remain unchanged.

At an original gate the rank **before** its possible outgoing reset is at most $h$. The initial segment of a forest path starts at rank zero. Every $h$ consecutive depth levels contain a selected level, and the next gate after a reset has rank at most one. This controls the selected gates themselves as well as their consumers. Hence no outside error occurs. The count follows by averaging residues. A shared prefix feeding exponentially many paths is changed once at each selected physical index, and never once per path. [TemplateReplay.lean](TemplateReplay.lean) also checks the averaging and rank bound from these forest hypotheses. With the command in [the matching note](matching.md#verification), `SparseReset.cheap` uses `propext`, `Classical.choice` and `Quot.sound`, and `SparseReset.safe` uses `propext` and `Quot.sound`. Extracting the forest from the actual operation is the hand argument above.

For a concrete discrepancy, take [the matching family](matching.md#the-fixed-rows-of-a-matching) and allow either colour $b$ by setting the first two successor constants to $`b,1-b`$. All other successor outputs copy their partners and all predecessors are zero. Both families avoid $T$ since a moving coordinate reads a different noncolour name. The single raw colour truth bit answers their union. Forcing local errors on the union would require at least $`2(m+1)(2k-1)!!`$ physical gates by the mark count. Even on the full promise the redesign lemma makes outside error production optional with vanishing relative overhead.

This redesign starts with an **ordinary** circuit. If a directed witness relies on an outside error to excuse a wrong ordinary answer, resetting can destroy its witness property. Nor does a cheap reset make a cheap ordinary separator exist. To get an unrestricted lower bound from this model one must force high cost for correct answers on the clean rows under arbitrary sharing, without charging for error production that the circuit can discard.

## Exposure, comparisons and priority

I authored [the preceding model and count](https://github.com/amcnamara/research-complexity/blob/166f70161083fa02389c381a32c7529a979a3090/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-intrinsic-errors/result.md) and the earlier directed replay and sensitivity proofs. Prior exposure included the extra-pair and dense controls. Before fresh comparison I predicted that projecting to selected relation cells could give linear access, with full validation as the competing cost. The proof uses validity only on generated states. The subsequent matching prediction was tested against the possibility of unbounded reads on common templates. The [BARRIER comparison](padding.md#comparison-to-barrier) distinguishes easy regions from projections of the full smaller promise, including the [free-name extension](https://github.com/amcnamara/research-complexity/blob/88a47fda3ae5ff96bc0cbdfdeb6c65e1e5aced39/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-free-names/padding.md). This is an author derivation. There is no independent review claim.

* [Pich, 2024, Definitions 2.1–2.4 and Proposition 2.5](https://d-nb.info/1348971096/34#page=11) and [the discussion following Problem 3.8](https://d-nb.info/1348971096/34#page=23) describe gate approximation, structured generation and the comparator issue. Here the answer is paid and the direction of changes is tested. The per-print address budget is a separate restriction. Compare [the publisher record](https://doi.org/10.1007/s00037-024-00257-0) and [preprint v1](https://arxiv.org/pdf/2212.09285v1#page=17). The library PDF's header differs from the publisher DOI. The page references use the displayed PDF.
* [Anderson and Dawar, v1, Definitions 6–7](https://arxiv.org/pdf/1401.1125v1#page=5) and [Theorem 21](https://arxiv.org/pdf/1401.1125v1#page=10), and [Dawar and Wilsenach, v3, Section 4](https://arxiv.org/pdf/2107.10986v3#page=12) relate symmetry, gate orbits and supports. Compare [the local gate-orbit argument](https://github.com/amcnamara/research-complexity/blob/fca5f51960657cf08b15b6cd592e9fe6fe719030/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry/orbits.md). Here the orbits are of possible probe **prints**, and the witness DAG can be asymmetric. [Kulkarni and Tal, 2016, Section 4](https://cjtcs.cs.uchicago.edu/articles/2016/8/cj16-08.pdf#page=9) use transitivity for fractional block sensitivity. The adaptive argument here moves two short certificates in an action with many orbits.

Local semantic and lexical searches covered generated errors, row-specific access, support, matching and orbit arguments. The earlier local index reported staleness. The academic snapshot lists S2AG CS v2 on 2026-11-10 with incoming years from 2020, arXiv 316 with changes through 2026-12-25 and Crossref links through 2026-07. Title, reference and citation checks included the arXiv and journal identifiers for Pich, Anderson–Dawar and Dawar–Wilsenach. The last comparison uses the preprint theorem numbering. The Kulkarni–Tal journal DOI did not resolve locally. A title match from 2013 had incoming citations but no indexed references. I used the 2016 journal PDF for the actual theorem. Some other reference lists were also empty. These are comparisons, with no external conjecture as a premise. Priority is open.

## Checks and next test

* [LastWrite.lean](LastWrite.lean) proves the status and projected relation test under the phase and uniqueness hypotheses. [TemplateReplay.lean](TemplateReplay.lean) proves earlier agreement, the first-error transfer on moving templates and its class bound. The [local](local.md#formal-check) and [matching](matching.md#verification) notes give replay commands and axiom reports. Both files passed Lean 4.19.0 with trust level zero and warnings as errors. The orbit, adaptive, sharp constant and asymptotic arguments are hand proofs.
* [inspect_rows.py](inspect_rows.py) checks the sharper rule on $`m=4`$ with $183$ rows. It includes two completely symmetric prints and all six translates of a print with trivial stabilizer. The $44$ chains give $`3{,}212`$ matching transitions. Additional checks cover $480$ gate and permutation tests, $68$ disjoint contrasts, $20$ collisions with one address too few and a deliberate off-generation discrepancy. In a DAG of $121$ physical gates the error-generating chain feeds $16$ reconvergent diamonds. One shared reset removes the outside error and preserves every original ordinary signal on the tested rows.
* [controls.py](controls.py) checks all $15$ matchings on six moving coordinates with all $48$ pair symmetries each, orbit examples of sizes three, six and $24$, two intact and two mixed padded controls, and $`3{,}600`$ ordered component words per colour. There are $360$ possible keys per colour for the $720$ orders after forgetting the first pair's orientation. The component check uses a smaller ratio at $`m=8`$ and tests masks and permutations, without testing the asymptotic factorial bound.

```sh
here=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-local-probes
python3 -B "$here/inspect_rows.py"
python3 -B "$here/controls.py"
```

A next decision is whether adaptive evaluation **promised only generated operand pairs** can beat the linear worst-case bound. Opposite partial assignments on disjoint sets may fail to extend to a common generated pair. The adaptive proof needs that extension. A result on that weaker guarantee should still price all probes used to recognize and exploit reachability.
