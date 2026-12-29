# Which gate costs follow from the printed tests?

[Problem](../../../../../../CONTROL.md) · [Compared family](https://github.com/amcnamara/research-complexity/blob/a88b85e1895c63454c88bb560c146370e79d0ade/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings/decision.md) · [Source comparisons](sources.md) · [Additional tests](switched.md) · [Candidate count](price.md)

**Finding for circuit and sharing.** The projection argument of Paul already costs almost twice the entire print length. For the [earlier family of settings](https://github.com/amcnamara/research-complexity/blob/a88b85e1895c63454c88bb560c146370e79d0ade/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings/sections.md#printed-variables), adapting the local steps of Paul and Blum gives the leading coefficient $`5/2`$. One can lose just **one** row of successor bits in that count. A separate construction on the full promise lets one successor bit change the signs of **both** operands of a conjunction, including predecessor operands. With this extra test the [candidate cost](price.md) rises to $`11/4`$ times the print length to leading order. It still grows linearly.

The comparison assumes the earlier printed tests as stated. The stronger count uses the specified first elimination step and hand arguments about paths. This is an attribution analysis and a proposed extension. It gives no independent review verdict or priority claim.

## Circuit and promise

One exact deterministic nonuniform circuit per vertex width sees the whole description at once. There is no randomness. Each physical binary gate costs one, whatever its truth table or how often it is used. Constants, negations and fan-out are free. Gates have no prescribed owners. Every completion of the promise may choose all its mixed and invalid values freely.

Each map $`S,P`$ has $m$ output records of locality at most two. Coordinates are one-based with sorted names. The length $`N=2m(6+2\ell)`$ includes both name slots of width $`\ell=\lceil\log_2(m+1)\rceil`$, the two arity bits and four table bits with all prescribed padding. Use the source $`s=0^m`$ with $`P(s)=P(S(s))=s\ne S(s)`$. The edges are $`v\to S(v)`$ with $`P(S(v))=v`$. A non-source endpoint has exactly one incident direction. Its first bit gives the colour. The tests use one source path of at most five edges and isolated vertices. Thus every one is required both with a unique other endpoint and under the more general common-colour promise.

## Keep the same pins throughout

In the [earlier construction](https://github.com/amcnamara/research-complexity/blob/a88b85e1895c63454c88bb560c146370e79d0ade/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings/sections.md), take $`D=2^r`$, and $`n=2r(m-30-11D)`$ on **each** side. Write $x$ for those $n$ successor data pins and $y$ for the $n$ predecessor pins. Each test fixes the remaining $`q=N-2n`$ control bits once. All $2n$ data pins then vary freely and simultaneously.

| Available settings of this circuit | Gate lower bound | Source of the implication |
| --- | --- | --- |
| Each of $2n$ pins is essential | $`2n-1`$ | Connectivity alone |
| Each can be selected on the whole cube | $`4n-2`$ | Paul, Theorem 1 induction |
| Also all successor AND and XOR pairs | $`9n/2-2`$ | Charge the predecessor inputs first, then use the proof of Paul, Theorem 3 |
| Also $`x_j\land(x_i\oplus x_l)`$ when $l$ avoids both rows | $`5n-2r-2`$ | Paul and Blum with the one-row count below |
| Extra signed and switched conjunctions on the union | $`11n/2-4r-2`$ | [Additional hypothesis](switched.md) and [new count](price.md) |

The last line uses more descriptions. It holds as a candidate on the original layout and also with the alternative $`n=2r(m-24-8D)`$ of [the smaller layout](switched.md#print-and-available-pins). The earlier displayed [gate claim](https://github.com/amcnamara/research-complexity/blob/a88b85e1895c63454c88bb560c146370e79d0ade/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings/size.md) is $`5n-4r-2`$. On its own layout the one-row refinement gains $2r$, and the switched candidate gains $`n/2`$ over that earlier display. Neither gain uses communication.

**Essential versus programmable.** A binary tree of ANDs needs only $`2n-1`$ gates although every pin matters. Even joint freedom of all its inputs does not supply the different projection settings. In the [matched family](https://github.com/amcnamara/research-complexity/blob/a88b85e1895c63454c88bb560c146370e79d0ade/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings/pins.md#exact-minimum-size), with its own count $`n_0`$ per map, the OR of matched ANDs costs exactly $`2n_0-1`$ gates on that domain. There the required changes of individual bits can occur in different pairs of legal inputs. One cannot use those changes as a joint selector. Nor can one add a private crossing cost to the total for another restriction. A gate can serve both purposes. The [earlier ordered-input result](https://github.com/amcnamara/research-complexity/blob/19540bf22b62739b79a662feea7b8b984505c299/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-observable/stronger.md) gave coefficients $`3/2`$ for general gates and $2$ for AND/OR with free signs at locality two on a subsequence, with shorter paths and another name convention.

## What transfers directly

[Paul, Theorem 1](sources.md#paul-and-blum) is about a binary address. Its induction only needs a separate fixed control word for each projection. If a surviving data bit has two or more uses, fix it and save at least two gates. With one use, force its AND-type gate constant or substitute the other operand of its XOR-type gate for the bit. The operand is independent of the bit by acyclicity. This makes the gate constant up to a sign and removes a successor as well. While a second projection survives, the forced gate cannot be the output. All settings whose answers omit this data bit survive the substitution, even if it depends on a control. This proves the projection line by leaving one data bit. It also permits removing all $n$ predecessor variables at cost $2n$ **before** counting a remaining successor circuit. This sequencing is essential to the sum.

Theorem 2 of Paul applies literally on successor pairs after fixing all remaining pins appropriately. It yields $`2n-2`$ there. For the larger pair bound, the proof of his Theorem 3 uses the projection and both pair settings on the surviving pins. The earlier construction supplies them with no dependence on deleted pins. Thus its elimination and subsequent path count give $`5n/2-2`$ on that residual circuit. The statement for two binary addresses and a mode bit alone would require showing how these addresses reach the printed pins. Synthesizing control words from an address can cost gates. An encoder of size $c$ would give only the composed lower bound minus $c$. No encoder or rounding down to a power of two is needed in the induction.

Blum's [Theorem 3.1](sources.md#paul-and-blum) uses a three-address function. Even an arbitrary setting for each ordered triple of distinct successor pins would go beyond the hypotheses here. Also, charging the two maps symmetrically would require tests that are impossible on separated predecessor rows. Fix the successor and vary two independent predecessor rows in a promised rectangle. On the fixed successor orbit, the earliest failed reciprocal edge anywhere in the rectangle gives a constant row or column. Its failure persists on varying the other row, and no earlier failure can intervene. This excludes XOR and its complement by the [fixed-successor argument](https://github.com/amcnamara/research-complexity/blob/19540bf22b62739b79a662feea7b8b984505c299/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-observable/slice.md). The obstruction applies even with individually essential bits in both records. A conjunction with both signs switched by a **successor** is consistent with it.

## A one-row refinement from the local lemmas

Assume the [initial elimination step](price.md#the-imported-part) of Paul and Blum on the remaining successor circuit. It charges at least three gates per deleted successor input until $s$ single AND-type entries remain, or $`s\le1`$. The latter case already suffices. Cut the incoming edges to these entries. Retain their paths to the output as in [Blum, Lemmas 3.3 and 3.4](sources.md#paul-and-blum). A surviving projection guarantees at least one path per entry, by killing all other entries.

Assign each entry to its first split among the retained paths, or to the output if there is no split. Two entries assigned to the same vertex have a first meeting with no earlier split on either branch. The local assertion from Lemma 3.4 and the proof of Lemma 3.7 is the following. After ordering the pair as in Lemma 3.7, if the setting $`x_j\land(x_i\oplus x_l)`$ is available, the entry of $l$ must reach one of the entries of $`i,j`$ in the original circuit. This application needs only that particular third index. The AND and XOR tests used by Lemma 3.4 are available in either order.

Take the topologically last surviving entry for $l$. Ignore the entries in **its row** when counting distinct assigned vertices. There are at most $2r$ such entries. Any pair left in the count admits the requisite triple with this same $l$, in either order, yet the last entry cannot reach either earlier one. Thus at least $`s-2r-1`$ distinct splits are necessary. With $h$ nonentry gates retained, their $2h$ input slots receive at least $`s+h-1`$ wires plus one more per split. Consequently

```math
h\ge s-1+(s-2r-1),\qquad
G\ge 2n+3(n-s)+s+h\ge 5n-2r-2 .
```

This is a deduction using the indicated local proof steps. It does not require the global split count in the earlier argument. To get the separate increase in the leading coefficient, [the new construction](switched.md) puts two observations into the final reciprocal-edge test. [The new argument](price.md) then counts the paths that can change both accepted values and separately charges components feeding entries outside the retained paths. It allows a branch to collapse at one switch value.

## Width and padding test

For the earlier layout the exact loss is

```math
q=4\bigl[m(\ell-r+3)+r(30+11D)\bigr],
\qquad
5n-2r-2=\tfrac52(N-q)-2r-2 .
```

Only one map, or only one name in each of the two maps, supplies $n$ pins in place of $2n$. The loss there is of leading order. In contrast, the control, auxiliary and padding costs above are $`o(N)`$ with the earlier choice $`r=\ell-2\lceil\log_2\ell\rceil`$ for all sufficiently large $m$. This includes powers of two and both neighbours.

For an explicit choice at every $`m\ge64`$ in the earlier layout take $`r=\max(1,\ell-\lceil\log_2\ell\rceil-4)`$ and start at $`B=D\lceil31/D\rceil`$. For $`r=1`$ the last block ends at 53. Otherwise $`D\le m/(8\ell)`$ and $`B\lt31+D`$, so all eleven blocks fit and at least three data rows remain. Thus $`q=O(m\log\ell)`$ with these choices too. For smaller widths use the trivial $`G\ge0`$ where the layouts do not fit. No finite bound is inferred from a negative number of data rows.

At $`m=2^j+1`$ with $`j\ge3`$, only two legal names have the top bit set. In a fixed arity-two row with the rest pinned, **at most** $`2j-3`$ bits of the two names can be independently free. A name with $k$ free bits must have a fixed one to exclude zero. Its maximum is at least $`2^{k+1}-1`$. Hence each field has at most $`j-1`$ free bits. If the first has $`j-1`$, the second has at most one by strict order. Otherwise their sum is at most $`(j-2)+(j-1)`$. The blocks $`[2^{j-2},2^{j-1}-1]`$ and $`[2^{j-1},2^j-1]`$ attain $`2j-3`$. This is a row capacity check, separate from arranging selectable observations.

Run `python3 -B -Werror widths.py` here. [The audit](widths.py) exhausts the free and fixed bit patterns per field for $`3\le j\le11`$, combines compatible extrema, and checks the two layouts at 752 widths around powers through $`2^{256}`$. It also checks 734 widths with the original asymptotic choice. For example $`m=65537`$ gives $`\ell=17`$, $`r=7`$, $`n=897386`$, $`N=5242960`$ and $`q=3448188`$ with that original choice. The limiting coefficient is a poor finite estimate there.

## Decision and coverage

Retain the classical proof steps as prior work. Treat the one-row deduction and the switched construction and count as proposed extensions. [Sources and limits](sources.md) records the comparison with later results and the initial prediction. The checks for [printed instances](switched.md#verification-scope) and [gate counts](price.md#checks-and-remaining-dependencies) distinguish the Lean lemmas and finite controls from the remaining hand proofs.

### Supplement to the gate count

[Trees.lean](Trees.lean) checks the induction in [the tree argument](price.md#counting-several-leaves-in-one-region) and the charge across a forest. Give the disjoint interiors their physical vertex numbers. Use fresh numbers for incoming ports. In the static comparison allow all omitted components. In the switched comparison allow the components with a live boundary producer other than their last producer. Mark for accounting the set of **last** producers of those eligible components. These accounting marks do not introduce new stops.

* `Valid` assumes disjoint sibling sites. When both children have data and one has no live port, `Supply` requires a subtree of the opposite child containing all its counted leaves and strictly fewer ports. If that subtree has no live port its root must belong to the accounting marks.
* `subtree` gives at most one leaf without ports. Otherwise it bounds the leaves by the ports plus the number of accounting marks present. `forest` bounds the sum for the live regions by their port count plus the number of eligible components. No component can give credit in two disjoint subtrees. Even two components with the same last producer yield just one accounting mark.
* `allowance` bounds the number of extra dead stops plus the eligible component count by the number of omitted gates, given the individual component quotas in [the switched argument](price.md#paying-for-the-exceptions). Dead marks shared between components count only once. These implications supply the corresponding numerical premises of [the budget lemma](Budget.lean).

The three declarations use only `propext`, `Classical.choice` and `Quot.sound` in the axiom report. Replay by including `Trees` in the Lean loop in [the check instructions](price.md#checks-and-remaining-dependencies). The graph-to-tree reduction and the common producer required by `Supply` remain hand arguments.

The next discriminating test is to derive `Supply` directly from the cut circuit when a collapsed branch and a path to another entry use the same component. This would check the first physical step beyond the local Boolean lemmas. Even a successful count leaves open a superlinear gate bound and the relation between polynomial gate size and short communication after redesign.
