# A quadratic exact report at a fixed fraction of fractional weight

**Candidate answer to the cover question — yes.** For finite alphabets and nonempty legality exactly $`P(x,z)\land Q(y,z)`$, suppose the legal Boolean answer satisfies $`D_1(y,z)=D_2(\beta(x,y),z)`$ for a label of at most $b$ bits, $`b\ge1`$. Let $w$ be the minimum total weight of nonnegative complete rectangles inside $P$ covering each incidence to weight at least one. For each fixed $`0\lt\delta\lt1`$ there is an exact deterministic chain

```math
D(B(A(x),y),z),\qquad |A|\le\lfloor\delta w\rfloor,\qquad |B|=O_\delta(b^2).
```

These are maximum binary lengths including control. One choice of the three maps works for all legal inputs. The reader has only its question and the report. Local work and public descriptions are free. If incidence is counted only for questions with some permitted observer value, drop the other questions first and extend the decoder arbitrarily there.

**Sharp form.** Over tasks of weight at most $`W\ge1`$ the worst optimum is $`\Theta_\delta(b\min\{b,W\})`$. This holds both at the individual first budget above and when every task may use $`\lfloor\delta W\rfloor`$. See the [cap proof](envelope.md).

## How the common reader works

1. [Distributions and the first partition](proof.md#2-global-records-and-one-list-of-supplier-classes). Charge the weight of rectangles meeting the current supplier and question sets. A bounded number of public records handle large sets admitting a distribution with exponentially small simultaneous misses. On the remaining questions, finite minimax and sampling give a covering list of supplier classes that fits the first message. The observer sends a single majority list for the named class. No class identifier travels to the reader.
2. [Voting](proof.md#3-short-vote-lists). In each public record the observer sends $`O_\delta(b)`$ labels. The votes either certify the answer or require repair. All questions needing repair together use rectangle weight $`O_\delta(b)`$, and each uses $`O_\delta(1)`$. A [public coloring](proof.md#4-a-public-coloring-for-each-record) gives overlap of constant probability within each color.
3. [Weighted repair](repair.md). In each color take a short tuple of suppliers. A mask records the positions meeting a rectangle or a whole question support. Bounding the product weight of missed intersections forces all full masks to meet one another. A second bound at a single rectangle limits the number of distinct full masks it can miss. Choose enough rectangle masks that each required full mask contains one. Transmit their bits, the tuple's labels and the full masks they miss. Test whole supports for constancy first. A wrong constant on a rectangle mask would be disjoint from the true support mask, so the correct full mask would already have answered.
4. With $`L=O_\delta(b)`$ bounding union weight, each repair costs $`O_\delta(b\log(2L)+L(\log(2L))^{d+2})`$ bits for a constant $`d=d(\delta)`$. This fits within the quadratic bound. The question locates the record and color, and the votes determine when to read the repair. All lists are padded to public lengths. The construction samples to prove existence and fixes the selections deterministically.

## What the comparisons separate

* In the [product incidence](forced.md), every optimum after merging repetitions uses $`(t+1)^{t-1}`$ different rectangles on a single undecided question, each of weight $`t^{1-t}`$. Their total is below three. This defeats a count based only on live weight. In this and the [balanced cut test](examples.md#why-tiny-weights-need-a-different-argument) one may include an extra observer value permitting every question, with label and output always zero and the identity predicate throughout. Then every incidence has a legal triple. The balanced vote for the original observer value is unchanged.
* The [exclusion comparison](examples.md) has unbounded ratio of integer cover count to fractional weight. With $`b=24d`$ the hard task requires exactly $`8d(d+1)`$ report bits against every first map within budget. The control requires exactly $b$. Both have the same legal triples and separate optima $`0,b`$. The product test can be included as a disjoint component without changing these costs.
* The [source comparison](comparison.md) pins the earlier integer conversion, weighted maximum-cost estimate, exclusion example and external results. The new step uses a fractional cover twice to handle arbitrarily small positive weights. It leaves open the uniform quadratic estimate when the first budget is based only on triangular length, which can be much smaller. No unrestricted class consequence follows.

## A weaker sufficient hypothesis for repair

The [repair lemma](repair.md) also gives a local test for future comparisons. Keep its overlap, simultaneous miss, containment and weight bounds, but permit a small coverage deficit for each question separately. Write $`g_z(x)=\sum_{i\in T_z}w_i\mathbf1[x\in U_i]`$. In place of the last inequality in (2) it suffices to have

```math
\int(\mathbf1_{A_z}-g_z)_+\,d\mu\le\lambda,\qquad
\lambda\le\min\{\rho/8,c/8,\varepsilon/4\},
```

where $`\varepsilon`$ is fixed in [step 1](repair.md#1-one-tuple-that-detects-all-required-intersections). Tighten $`D\tau\le\varepsilon/4`$. Truncate $`g_z`$ at one. This loses at most $`\lambda`$ from the support integral. Products of two truncated functions lose at most $`2\lambda`$ from the intersection integral, since both factors are in the unit interval. The untruncated sums still dominate the truncated ones. The contradiction for disjoint full masks now has upper bound $`D^2\tau+\kappa+2\lambda\le3c/4`$. The row estimate becomes $`D\tau+e_i+\lambda\le\varepsilon`$. Kept weight per question is at least $`\rho/2-\lambda\ge3\rho/8`$. Replace the factor $`2L/\rho`$ in the number of draws by $`8L/(3\rho)`$. The rest of the proof applies verbatim. In particular the masks still use the actual supports, and the answer remains exact.

A distinct next test is whether the parent's triangular vote records admit such covers on just the permitted undecided questions of each color, with $`D=O_\delta(1)`$ and $`L=O_\delta(b^{3/2})`$. Even this larger $L$ fits (3) of the repair lemma because $`(\log(2b))^{d+2}=O_\delta(\sqrt b)`$ for fixed $d$. The missing step is existence of these local covers without a global fractional weight budget. Failure would limit this sufficient condition alone.

## Verification and next decision

[Finite checks](checks.py) tested 31,322 required answers. The full masks corrected 4,608 errors of the rule using the first constant rectangle mask alone. The weighted estimates were tested on 7,680 cases, of which 1,560 had disjoint sample masks and required the inequalities. At $`w=21/4`$, integer cover count seven, $`b=6`$ and first budget one, all 128 first maps gave the lower bound of nine, attained by sending the table index. The control cost was six. [Product checks](forced.py) covered 10,612 incident pairs and 1,437 simultaneous miss patterns with at most one exclusion per coordinate for $`t=2,3,4`$.

Lean checked the [pair and row bounds](Charge.lean), [vote averaging](Union.lean), [trace certificate and count](Trace.lean) and [decoder under the mask hypotheses](Masks.lean). The six printed theorems use only `propext`, `Classical.choice` and `Quot.sound`. The distribution construction, existence of the sampled objects, protocol assembly and lower bounds are hand proofs. The finite checks do not establish the general theorem.

**Recommendation.** Seek independent review of the two weight bounds for missed pairs, the switch from index membership to containment on sampled positions, and the lower bound after optimizing the first partition. The candidate settles the assigned fractional comparison subject to that review. Priority remains open.

## Replay

Run from the repository root. The Lean replay used Lean 4.19.0 and the sibling project's built mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -e
d=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-weighted-votes
python3 -B "$d/checks.py"
python3 -B "$d/forced.py"
node graph/github_math.cjs "$d/"*.md
f="$PWD/$d"
(
  cd ../math
  export LEAN_PATH=$(printf "%s:" .lake/packages/*/.lake/build/lib/lean)
  for file in Charge Union Masks Trace
  do
    "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true "$f/$file.lean"
  done
)
node --test graph/test_markdown_math.cjs
```
