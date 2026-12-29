# Two descriptions can use the same graph reply

[Pointwise proof](Joint.lean) · [Small graphs](joint.py) · [Earlier query conventions](https://github.com/amcnamara/research-complexity/blob/2c2109cf533ae98d069c7ea9eeb9fb34b4ddf1fb/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-one-question/pairs.md#conventions-and-comparisons)

**Ordinary result.** A total language is in $`E_1\cap S_1`$ if and only if it has an adaptive graph description with a selector in $`\mathrm{NP}\cap\mathrm{coNP}`$ for its **actual set of replies**. The selector only has to specify one attainable bit on each input. The adaptive description must work for every attainable bit. It can be chosen so that disagreement of the graph replies occurs exactly where a positive correction is available. The same decoder works with the certified selection or with a completely free reply.

Replacing $`\mathrm{NP}\cap\mathrm{coNP}`$ selection in this statement by selection in $U$, the total languages given by **unanimous** graphs, gives exactly $`E_{\parallel}`$. Thus the remaining issue is the class of the selector, even after allowing a change of graph. All statements in this note hold relative to any one shared Boolean oracle $O$ as well. Superscripts are omitted here.

## Conventions

Take a positive width $m$ and two explicit Boolean circuits $S,P$ on $m$ bits with $`P(0)=P(S(0))=0\ne S(0)`$. Retain only edges $`u\to v`$ satisfying both proposals. A loop contributes two to degree. Eligible vertices are the **nonzero** degree-one vertices. Degree parity gives at least one. Replies are their literal first bits.

* In $`E_1`$ one deterministic polynomial-time constructor prints such a graph on **every** input. It gets any one of the replies and then may ask one NP question depending on that reply. The deterministic decoder must be correct for every possible reply.
* In $`E_{\parallel}`$ the question is fixed before the graph reply. Both replies may enter the final decoder.
* In $`S_1`$ the decision is $`d\oplus J`$ for $`d\in\mathrm{NP}\cap\mathrm{coNP}`$ and $`J\in\mathrm{NP}`$. This is the single-valued strong one-truth-table class of [Hemaspaandra, Hemaspaandra and Hempel, Definitions 2.1–2.2](https://arxiv.org/pdf/cs/9910003v1#page=4), by the [earlier default calculation](https://github.com/amcnamara/research-complexity/blob/2c2109cf533ae98d069c7ea9eeb9fb34b4ddf1fb/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-one-question/pairs.md#conventions-and-comparisons). The certified bit may have many witnesses of its one correct value.
* In $U$ all replies on an input must agree on its decision, on every input. Each value has an NP certificate by guessing an eligible vertex. Thus $`U\subseteq\mathrm{NP}\cap\mathrm{coNP}`$.

Use uniform polynomial clocks including all possible histories, graph width, every gate, index, query, witness and decoder. In the relative version the constructor, verifier, postprocessor and printed circuits all have access to $O$. Oracle gate arities and all ordered input pins count. No advice or error is allowed.

## Combining the partitions

By the [four-set representation](https://github.com/amcnamara/research-complexity/blob/2c2109cf533ae98d069c7ea9eeb9fb34b4ddf1fb/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-one-question/pairs.md#four-descriptions-using-the-same-partition), an adaptive description gives a graph and two NP corrections $`C_0,C_1`$. On $`C_i`$ the decision is $i$. Elsewhere every graph reply equals the decision. Recall the construction. Relabel an endpoint by its branch's output on a negative NP answer. Witness a correction by the **same** eligible endpoint and a positive witness for its branch question which changes that output to $i$. Actual correctness gives disjointness. Relabelling uses the leading-bit encoding $`u\mapsto (L(u),u)`$, with the source label reset to zero. Encode each proposed neighbour as well and loop all invalid names. This preserves the incidence tests and costs a constant number of copies. If $`R_i`$ denotes availability after relabelling, the coNP forced sides are $`F_i=\overline{R_{1-i}\cup C_0\cup C_1}`$.

Suppose independently that $`d\oplus J`$ gives the **same** decision. Enlarge the corrections and shrink the forced sides by

```math
 A_i=C_i\cup(J\cap[d=1-i]),\qquad B_i=F_i\cap\overline J .
```

The new corrections are NP, since one can certify the required value of $d$ along with $J$. All positives have the stated decision, so the two sets stay disjoint. The four parts again partition all inputs. On $`B_i`$ every graph reply is $i$ **and** $`d=i`$. Hence a single forced pair now admits both a map to the [canonical pair of End of Line](https://arxiv.org/pdf/1601.01487v2#page=26) and a separator in $`\mathrm{NP}\cap\mathrm{coNP}`$. This deduction allows the two original descriptions to have entirely different forced domains.

The bit $d$ might still be unavailable on a correction. Enlarge the graph as follows.

1. Give names a literal leading colour, a type and a payload wide enough for the old remaining digits or a side and a padded correction witness. Use type zero for the old graph, retaining its leading digit and padding the payload with zeros. Use the same encoding on proposed neighbours. The old source is still zero.
2. For type one and each pair $`(i,w)`$ with $w$ an accepting witness of $`A_i`$, put a detached edge from its colour-zero name to its colour-one name, using self proposals for the two missing ports. All unused names loop.

The new endpoints for every accepting witness occur in opposite colours. No old port connects to a new one. The new graph mixes exactly on $`A_0\cup A_1`$, and $d$ is now always available. Given any reply $z$, ask $`A_{1-z}`$ and flip on yes. For $`z=d`$ this query is positive exactly on $J$. The construction never has to find $d$ or decide that the graph is mixed.

One local proposal checks **its own** payload by unrolling the polynomial-time verifier on that witness. This includes an endpoint and its two incidence tests in the original correction branch. For variable oracle question lengths, unroll the clock, wire one Boolean gate for every possible length at each query step, and select by the actual length. All arities, pin counts and index lengths remain polynomial. This does not print a separate circuit for each witness.

## From an attainable selector to a default

Conversely let an arbitrary correct adaptive description have an attainable selector $s$. On the selected branch simulate the decoder with a negative answer for a default $d'$. The flip event has a witness consisting of a certificate for $s$, a positive witness for that branch question, and the deterministic check that the two decoder outputs differ. This is in NP. Correctness on the selected reply gives the decision by XOR. When $`s\in\mathrm{NP}\cap\mathrm{coNP}`$, certifying $s$ and computing the negative-answer output certifies either value of $`d'`$. This gives $`S_1`$.

When $`s\in U`$, relabel its unanimous graph by the negative-answer output for each bit. The result is still unanimous and computes $`d'`$. One can use the flip event as the independent question. Conversely [the decoder column identity](https://github.com/amcnamara/research-complexity/blob/2c2109cf533ae98d069c7ea9eeb9fb34b4ddf1fb/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-one-question/order.md#an-ordinary-equality) gives $`E_{\parallel}=U\triangle\mathrm{NP}`$, where $`\triangle`$ is symmetric difference. In particular every parallel computation has a description using a unanimous graph, whose bit is itself a selector. The identity allows a mixed original graph and arbitrary polynomial postprocessing.

## A test allowing complete redesign

For a fixed joint partition $`B_0,B_1,A_0,A_1`$ above, membership in $`E_{\parallel}`$ is equivalent to the existence of NP sets $`X_0,X_1`$ such that

```math
 X_i\cap A_{1-i}=\varnothing\quad(i=0,1),\qquad
 (B_0\setminus X_0,B_1\setminus X_1)\ \text{has a separator in }U.
 \qquad (1)
```

Indeed, a unanimous default $u$ and NP event $V$ give $`X_i=V\cap[u=1-i]`$. Conversely, for a separating $u$ use the NP event that for some $i$ one has $`u=1-i`$ and $`A_i\lor (X_i\land\neg B_{1-i})`$. Certify the value of $u$ by an endpoint. The event is independent of the graph reply. It excludes both opposite parts and covers each required flip by (1). This applies the [earlier pointwise test](https://github.com/amcnamara/research-complexity/blob/2c2109cf533ae98d069c7ea9eeb9fb34b4ddf1fb/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-one-question/pairs.md#proof-of-the-fixed-partition-test) with a different separator class. Failure of a particular selected bit to belong to $U$ would leave the possibility of another choice under (1).

## Scope of the checks

[Joint.lean](Joint.lean) checks the combined correction and reply laws, including the original hit event on the selected branch, and the arbitrary selected decoder. The first result uses no axioms and the second uses `propext`. [joint.py](joint.py) checks all 3,072 source-valid graphs on four vertices, including 336 mixed graphs. It tests 42,336 joint cases, including 19,152 in which the selector was initially unavailable. These tests cover the added components and literal encodings on small inputs. Complexity bounds and the general graph construction are hand arguments. Replay with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-descriptions
python3 -B -Werror "$d/joint.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Joint.lean")
```
