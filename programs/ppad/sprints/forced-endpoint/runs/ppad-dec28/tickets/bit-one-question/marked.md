# An endpoint bit can resist even a certified default

[One-query conventions](pairs.md) · [Certificate lemma](Conflict.lean) · [Finite controls](conflict.py)

**Relativized obstruction.** There is a recursive Boolean oracle $O$ and a total tally language in $`E_1^O`$ outside the single-valued strong class $`S_1^O=R^{\mathrm{SN},O}_{1\text{-tt}}(\mathrm{NP}^O)`$. In particular it lies outside $`T^O`$, polynomial time with one ordinary $`\mathrm{NP}^O`$ query. The conclusion allows arbitrary redesign of the query and the decision rule. The graph can have both colours, and both must work. This is a relative statement. It does not separate the ordinary classes.

All deterministic and nondeterministic machines and the graph's explicitly wired circuits can call the **same** Boolean oracle. All calls, input pins, writes, guesses, repeated accesses, construction of the question and postprocessing count against polynomial clocks. In this model the [two XOR normal forms](pairs.md#conventions-and-comparisons) still hold. In particular any strong representation admits three polynomially clocked oracle verifiers $`D_0,D_1,J`$. Exactly one $`D_i`$ accepts, giving a default bit $d$. The correct bit must equal

```math
 d\oplus[J\text{ accepts}].
```

The two default verifiers may have many accepting paths each on different inputs, or many paths for the unique accepted value on one input. The argument does not select a canonical one.

## One finite block

On $`1^m`$, $`m\ge3`$, use $`V=2^m`$ vertices with arbitrary $m$-bit successor and predecessor proposals in each row, except $`S(0)=1`$ and $`P(0)=P(1)=0`$. These fixed proposals ensure a genuine source. With the fixed fields removed, the row space is a full product. There are two marker banks of $M$ Boolean cells each, numbered zero and one. Use only the following inputs in the proof.

* **Unmarked.** The graph is a single simple path starting $`0\to1`$, loops elsewhere, with both missing end proposals set to self. Return the first bit of its last vertex.
* **Marked.** Exactly one marker is set, in bank $z$. The entire row product is available, including inconsistent proposals. Return $z$.

One graph bit $b$ followed by the question whether bank $`1-b`$ contains a mark gives the answer by flipping on yes. On a marked input this works even when the graph mixes bits or has many components. On an unmarked input the path end is the sole eligible vertex. No test for being a path is made.

Suppose both default verifiers and the event verifier are correct on every one of these inputs. Let $`w_i`$ bound the reads on an accepting path for default $i$, and $q$ those for $J$. A single table-bit query costs at most one whole-row read. Count marker probes individually. Other parts of the oracle are fixed. We prove

```math
 M\gt\max\{w_0+w_1,w_0+q,w_1+q\}
 \quad\Longrightarrow\quad
 w_0 w_1\ge 2^{m-1}-2 .
 \qquad (1)
```

**Forcing the default.** On any unmarked path let the endpoint bit be $v$. If the default $d$ differs from $v$, there are accepting paths for both $`D_d`$ and $J$. Place a marker in bank $d$ at an index read by neither path. All their answers, including negative oracle replies, remain the same. Consequently both paths still accept. Correctness requires default $d$ and output $`1-d`$ on this marked table, whose specified answer is $d$. This contradiction forces $`d=v`$ on every unmarked path. Changes in a rejected computation play no role.

**Forcing actual disagreement.** For each unmarked path choose an accepting computation of its correct default verifier. Record the entire value of each row touched on that computation. Opposite-colour paths must prescribe conflicting values at a shared row. Otherwise combine their row prescriptions and fill the rest arbitrarily. The three fixed entries agree. Place one marker at an index inspected by neither computation. The two computations both replay successfully, now on a legal marked table. This contradicts exclusivity of the defaults, irrespective of $J$.

The second use of a marker is essential. Without it the combined row table need not be a path. The proof uses totality of the defaults only on the stated legal blocks. In particular it never assumes that either verifier accepts on a mixed, unmarked table.

## From conflicting certificates to reads

Here is the required certificate argument for a partial promise over row alphabets. For each promised input choose a set of at most $`w_i`$ row positions if its answer is $i$. Assume every pair of opposite answers has different values at some common selected position. Then there is a deterministic decision tree on the promise of depth at most $`w_0w_1`$ in row reads.

If there is no zero input return one. Otherwise inspect the selected rows of one zero input. In each resulting part of the promise, remove those rows from every selected set. Opposite pairs that remain still conflict on an unqueried row, since they agreed on the entire batch. Every remaining one input loses at least one row by its conflict with the original zero input. The width bound on zero inputs does not increase. Induct on $`w_1`$. At zero width, opposite inputs cannot coexist. Choosing the reference and the sets can cost arbitrary computation in this decision tree. This deduction uses neither a polynomial implementation nor a small number of witnesses.

Compare the total Boolean certificate bound in [Buhrman and de Wolf, Corollary 2](https://homepages.cwi.nl/~rdewolf/publ/other/tcs.pdf), and the unique-search bound in [Drucker, v3, Theorem 4](https://arxiv.org/pdf/0808.2662v3#page=9). The [archived first-read lemma](https://github.com/amcnamara/research-complexity/blob/4d1c3607bf86bf5f8f434a0b12447af2f5a9acb2/branches/first-read-colors-for-adaptive-verifier-witnesses.md) uses a bound on simultaneously verifiable **names** for a total relation. The [previous full-product proof](https://github.com/amcnamara/research-complexity/blob/7e28ea9cc699f5d9aa1b2ab24c943473dc2db950/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unique-attribution/total.md#which-old-bound) applies that method at multiplicity one. Counting the two default bits as names here would overlook missing coverage on unmarked arbitrary completions. The explicit disagreement condition is enough. Uniqueness of accepting **paths** on the product would be excessive.

## The path lower bound for the literal first bit

Even given the promise of a simple path and loops, fewer than $`V/2-2`$ distinct row reads cannot always suffice. Keep an unread tip, initially vertex one with predecessor zero. If queried there, extend the path by a fresh nonzero vertex, returning that vertex as successor and keeping the new tip unread. A fresh off-path request fixes a loop. Repeat requests replay. The row at zero is fixed. At each point all vertices other than zero, the tip and the queried vertices remain available. After $`r\lt V/2-2`$ reads, at most $`r+2\lt V/2`$ vertices are unavailable. Append one fresh vertex of either chosen first bit, stop at it and loop the rest. Both completions preserve every read. They give **opposite bits**, which is stronger than having different endpoint addresses. This is the colour version of the [earlier row adversary](https://github.com/amcnamara/research-complexity/blob/7e28ea9cc699f5d9aa1b2ab24c943473dc2db950/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unique-attribution/total.md#apply-the-count-to-a-full-reduction). Together with the certificate bound it proves (1).

## One oracle and one total language

Give these blocks tag 00. After the tag encode $m$ by $`1^m0`$. Use a type bit followed by the vertex, direction bit and $m$-bit output index for row bits, or by the bank bit and an $m$-bit index for markers. Thus $`M=2^m`$. Override the three fixed fields inside the graph. Unused positions are zero. Row names and individual outputs can be printed by polynomial-size circuits, charging $`O(m^2)`$ oracle input pins and polynomially many bits for their wiring. The one NP question guesses an index in the requested bank. Use a fixed valid graph and a constant answer on other inputs. Every width has an allowed block, with the unmarked one-edge path as the default choice.

Enumerate triples of nondeterministic oracle machines with explicit polynomial clocks. At a fresh width larger than all previously frozen string lengths, the clocks bound $`w_0,w_1,q`$ by polynomials in $m$. Choose $m$ so the premise of (1) holds and its conclusion fails. Outside the new block use earlier assignments and the default choices. Some allowed filling must make the two default predicates fail totality or exclusivity, or give an incorrect decision. Pick one by finite enumeration, then freeze all strings through a length covering the entire block and all queries on **all paths** of the three clocked computations at this input. Increase the bound at every stage. This is an effective definition of one oracle, since each stage terminates and every string is eventually fixed. It is not a polynomial-time construction of that oracle.

The language uses the final block at every unary length. Its $`E_1^O`$ computation is uniform, and every possible strong representation fails on its own frozen input. Every polynomial clock is eventually considered. This lifts a finite obstruction to one shared oracle with the [same order of quantifiers as the earlier construction](https://github.com/amcnamara/research-complexity/blob/7e28ea9cc699f5d9aa1b2ab24c943473dc2db950/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unique-attribution/total.md#one-boolean-oracle). Other disjoint tags may be included in the same enumeration with their own fixed default blocks. No random choice, nonuniform oracle advice or off-promise success is used.

## Coverage

[Conflict.lean](Conflict.lean) proves the row-tree product bound, compatibility of two sets of prescriptions, existence of an uninspected marker and the implication from marked replay to a row tree. In `forcedTree` the unmarked default and path supports are given, the two replay implications are hypotheses, and the table product is a function space. All four axiom reports use subsets of `propext`, `Classical.choice` and `Quot.sound`. Machine encoding, extraction of the supports, the adversary and diagonalization are hand arguments.

[conflict.py](conflict.py) tests all 3,136 pairs of assignments on three bits with selected supports of size at most two. There are 2,320 compatible pairs. It also tests marking, an incompatible promise extension, a mixed graph, and every ordered transcript of fresh nonzero rows below the adversary cutoff for widths three and four. The 8 and 396,076 transcripts respectively admit both terminal colours. Execute with Lean 4.19.0 under the [pinned setup](pairs.md#verification).

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-one-question
python3 -B -Werror "$d/conflict.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Conflict.lean")
```
