# Removing a shared NOT by keeping one table per gate

**VALUE · cr-common-wire · candidate · 26 December 2026 UTC.** [Transfer](../../../../../../OBLIGATIONS.md) to [reuse in the circuit program](../../../../../../../nonmonotone-computation/OBLIGATIONS.md).

**Receiving-model verdict from this test.** Compatibility gives a quantitative deletion theorem and a sharp worst-case price for failure of its local product rule. Separate matrix descriptions can agree at **every** gate, up to separate reorderings, while the best positive circuits for the two total answers have polynomial versus exponential size in table width. The expensive example already pays that order for the original guard. A polynomial in total source size for general deletion remains open. The receiving team's own decision and independent review of this candidate are pending.

## The bound

Take a total deterministic Boolean DAG with $B$ binary AND/OR gates, $`h\ge1`$ paid unary NOTs, free inputs and constants, arbitrary fan-out and a single output $f$. Retain the first $`h-1`$ NOTs in any topological order. Require $f$ to be increasing between comparable inputs with the same retained history. This includes every increasing $f$. All estimates are exact and nonuniform. $`B_j(f)`$ minimizes the binary count over **every** redesign with at most $j$ NOTs.

Fixing the last NOT to one at all consumers gives a positive proof DAG on raw and retained wires. Add two gates per retained inversion so a proof must certify its history. For each physical gate make a matrix matching its proofs with all the ways to complete them to a proof that passes the guard on its own support. A small table can store generators for unions of rows, or answer a generating list of context queries. Fix one choice per gate across all uses. Let $`w\ge1`$ bound the chosen sizes. Row parents require row children. Two column children at AND must jointly answer each requested column by unions of products of their stored columns. Count one failure for each parent column that cannot be answered this way, $t$ in total.

[The conversion (2)](transfer.md) and [the repair bound (14)](price.md) give

```math
B_{h-1}(f)\le
\min(B,a+1)+b(w^2+w^3)+O\left(t\binom{w}{\lfloor w/2\rfloor}\right).
```

Here $a$ pays the retained prefix and the common zero cofactor. The proof producer costs $`b\le B+2h-2`$ by default. With no failures the last term vanishes. One new wire can supply every old consumer. The other construction discards the continuation and ORs the new proof test with the zero cofactor. Neither unrolls shared subcircuits in the delivered DAG. [One forward scan](redesign.md) minimizes $t$ from the matrix data at fixed cap. Computing those data can be expensive.

* [Majority family](family.md). On $`8m+4`$ essential bits the same producer needs $`2^m`$ entries with either uniform choice of table and exactly $2m$ with the mixed rule. The legal proof language is forced. The best unrestricted positive size is between $`8m+3`$ and $`18m+5`$. A distributed version needs exactly $`\lceil 2m/w\rceil`$ whole copies of a shared subcircuit at row cap $`1\le w\le m`$ under the stated allocation rule. The additive proof control needs exactly $`2^m`$ price vectors.
* [Sharp failure cost](price.md). For even $w$ large and $`1\le t\le w`$, one product can require the entire last term above under unrestricted redesign, with $`a,b=O(w^2)`$. The matched polynomial family even has the same failure counts. The proof charges the guard in $B$ and uses counting for the hard choice.
* [Every small rewrite on an imported hard family](redesign.md). Assuming the reviewed deterministic neighboring-budget comparison, a source cap $`S^{1+o(1)}`$ on those increasing answers forces $`w\ge S^{1/3-o(1)}`$ if no query fails. This quantifies over redesign of the source, order and sound proof language. Only this consequence imports the external sparse matching premise.

## Prediction and credit

The [challenge](../../../../../../../README.md#cross-program-challenge) was read at `0e2df15306039ccddae10ce904bdbea0bc5721cf`. The starting prediction was recorded at 07:38:26 UTC before opening the designated control. I had written [cr-joint, tree equation (2)](../cr-joint/tree.md) and its [handback](../cr-joint/result.md), pinned at `6117d1f56dd92d1ae39cd8a99e84b1581eab271c`. That test takes fixed finite tree supports and one phase per local entry for every positive weighting. Simultaneous constraints on connected same-input disagreements give two real outputs and joint ranks at most $2r$ for bond bound $r$, with $`O(nr^6)`$ explicit edges for Boolean leaves on the given $n$-leaf tree. It supplies the consistency question. No phase value or amplitude rank is assumed to equal Boolean gate cost.

I predicted $`B+O(k2^k)`$ for deletion when $k$ available wires separate all directed pivotal pairs. [Equation (3)](transfer.md) gives the exact separation criterion and overhead at most $`\max(0,2^k-2)`$. After the control I recorded the row-union refinement at 07:42:20 and the history and mixed-table prediction at 07:46:21. The sharp missing-column statement was developed subsequently. The common requirement is to reuse one assignment of local information in every live context before gluing. The Boolean proof uses substitutions of actual partial proofs, with the cost of combining them charged at their gate.

* The prescribed [first-NOT control](../../../../../../../nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-repair/interface.md) at `4a70c256a84d8588b8c95538b141699f5a1ba60d` supplies a disagreement test and a fixed-data converse. [Our comparison](redesign.md) gives two live consumers where supplying a pivotal literal costs zero and the raw interval test costs $m$. [Dunne's characterization as stated by Jukna, Lemma 1](https://web.vu.lt/mif/s.jukna/boolean/ceilings.html) covers input pseudo-complements. [Jukna, Theorem 2](https://arxiv.org/pdf/2012.10976#page=7) treats when erasing negatives gives upward closure.
* Prime bottom-up residuals are prior work of [Carme et al., Theorem 2](https://arxiv.org/pdf/cs/0609015#page=7). Theorems 3–4 discuss the top-down restriction. The union-free estimate and ordinary circuit counting are background. The candidate additions are the retained-history proof test, the mixed construction with its Boolean gate prices, and the sharp common-product obstruction with matched local matrices. The related proof-occurrence and budget comparisons are pinned in the linked arguments.
* Discovery included the published program index, historical and semantic searches, paper and Lean indexes, academic titles and citations, and source checks for residual tree automata, monotone simulation, witness overlap and union-free families. Some vector indexes were stale. The academic snapshots include partial S2AG coverage from November 2026 and arXiv metadata through December 25. A search miss does not settle priority.

## Reproduction and status

Run from this directory for the Python tests.

```sh
python3 -B cases.py
python3 -B stress.py
python3 -B joins.py
python3 -B choice.py
```

[Compiler](compiler.py) constructs a binary DAG for support-dependent languages. [Cases](cases.py) checked all words at $`m=1,2`$, larger selected words through $`m=5`$, a failed grid and every support language on three labels at a repeated child. [Stress](stress.py) checked the allocation count through six positions, exhaustive partitions through four and all words on 1,202 eligible small circuits with up to five NOTs. Omitting the history factors produced 694 wrong input answers. [Joins](joins.py) checked separate relabelings and actual outputs at widths four, six and eight, with the whole cube at width four and proof supports plus samples above. [Choice](choice.py) checked 309 caps by enumeration and three forced products. These are finite checks.

For [Contexts.lean](Contexts.lean), run from the repository root.

```sh
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/Contexts.lean)
```

Lean 4.19.0 checked history recovery and conditional replacement using `propext`, `Classical.choice` and `Quot.sound`. The six query, product, change-of-representation and private-coordinate lemmas print no axioms. The mapping from DAGs to the premises, gate prices, extremal counts and asymptotics are hand arguments. No CHECK verdict is claimed. The remaining decision is whether cheap **total** sources force inexpensive compatible descriptions after changing the producer or whether the charge can exceed every polynomial in $`B+h`$ on a single increasing family.
