# Acceptance after a bounded number of nested tests

**Independent CHECK of `om-switch-outer` under [pin](../../../../../../OBLIGATIONS.md), 1 January 2027.** I checked the [shorter depth argument](https://github.com/amcnamara/research-complexity/blob/59c81672946b11d903fca46c8842c83dd92fe508/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/charges.md) at `59c81672946b11d903fca46c8842c83dd92fe508` and verified all 43 parent file hashes.

| Question | Verdict |
|---|---|
| Does the root accept for every allowed cap and every fixed predicate satisfying the stated leaf implication? | **Confirmed.** For $`k=3r`$, $`r\ge3`$ and $`1\le s\le k-2`$, $`B_h(\varnothing,[k])=1`$ at $`h=\lceil 7k/s\rceil`$. |
| Does this give the combined cost under the previous geometric implication? | **Confirmed under that premise.** The admissible choice $`s=\lceil\sqrt k\rceil`$ gives $`\exp(O(\sqrt r\log(r+2)))`$. |

The first claim needs only the probability law and the one-way condition on the predicate. For the second I take the [previously checked implication](https://github.com/amcnamara/research-complexity/blob/59c81672946b11d903fca46c8842c83dd92fe508/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-trace/review.md#assembly-and-all-costs) as given at an accepting depth. This keeps its known winner, comparison systems, contact and simultaneous witness hypotheses. I did not audit the external premise or evaluate any extension beyond this family.

**Exposure and challenge.** Before the pin I recorded seventeen earlier reviews, including the trace transfer and subset partition. I knew the quadratic hit loss, the pair readings, conditional geometry and related overlap arguments. My frozen tests targeted extra acceptances that delete siblings simultaneously, rare missed sets, zero or nearly exhausted mass, both cap endpoints and the distinction between a uniform depth statement and a choice of cap. A concrete predicate below loses acceptance as depth increases. The proof must allow this.

## A necessary inequality for a rejecting leaf

Fix one law $`w_A`$ on the $r$-subsets throughout. For a disjoint mandatory set $U$ and optional set $D$ let $`j_A=|A\cap U|`$, $`m_A=|A\cap D|`$, and put

```math
 \mathcal M=\{A:j_A=0,\ m_A\gt s\},\qquad T=\sum_{A\in\mathcal M}w_A m_A,\qquad G=\sum_{A:j_A\ge3}w_A .
```

The singleton demand for $`i\in D`$ is $`\sum_{A\ni i} w_A(1-j_A)`$. The pair capacity for distinct $`i,l\in D`$ is $`\sum_{A\supseteq\{i,l\}}w_A`$. Expanding the supplied marginals gives

```math
 F_U=\sum_A w_A\left(1-j_A+\binom{j_A}{2}\right)\ge \sum_{A:j_A=0}w_A+G .
```

The rule requires $`B(U,D)=1`$ whenever nonnegative weights on subsets of $D$ of size at most $s$ have total at most $`F_U`$, meet each singleton demand from below and respect each pair capacity from above. Other acceptances are unrestricted.

Here is a symmetric witness. Ignore sets hitting $U$. For each remaining $A$ put its weight on its trace $`P=A\cap D`$ if $`m_A\le s`$, allowing the empty set. For a larger trace give **each** $s$-subset of $P$ weight

```math
                 w_A\big/\binom{m_A-1}{s-1}.
```

Sum these contributions wherever a subset repeats. Every label of this trace receives exactly $`w_A`$, by counting subsets containing it. Pair mass is bounded by either singleton contribution and vanishes unless both labels are present. Ignoring the other sets discards only nonpositive singleton demands and nonnegative pair capacity. Total weight for a large trace is $`w_A m_A/s`$, by counting incidences. The overall cost is therefore at most $`\sum_{j_A=0}w_A+T/s`$. Whenever $`T\le sG`$, these weights satisfy every leaf constraint. In particular

```math
               B(U,D)=0\quad\Longrightarrow\quad T\gt sG . \qquad (1)
```

This includes equality on the sufficient side. If $`F_U=0`$, only one and two hits have positive probability and zero weights suffice. The source uses disjoint blocks instead. Its bound also holds because a positive trace needs $`1+\lfloor(m_A-1)/s\rfloor`$ blocks and no pair can occur in two of them.

## A deletion invariant for the exact recursion

Set $`B_0=B`$. At depth $`d\gt0`$ start with $`D^0=D`$ and use the fixed rule

```math
 D^{a+1}=\{i\in D^a:B_{d-1}(U\cup\{i\},D^a\setminus\{i\})=0\}
 \quad(0\le a\lt k),\qquad B_d(U,D)=B(U,D^k).
```

During the $k$ rounds of simultaneous removals the optional set can only shrink. If one round fixes it, every subsequent round fixes it because the predicate is fixed. If all $k$ rounds are strict, the result is empty. Thus at positive depth a rejecting node has a final set, now denoted by $D$, with a rejecting ordinary leaf, and **every** $`i\in D`$ has a rejecting child on $`(U\cup\{i\},D\setminus\{i\})`$ one level down. At depth zero just use the input set. A rejecting path may therefore be studied entirely on final sets, with arbitrary further deletions at each child. No monotonicity of $B$ is used.

Keep nonnegative numbers $`c_A`$, initially zero, vanishing while $`j_A=0`$. Call a charge active until the third hit. Write $`L_i=\sum_{A\ni i,\ j_A\lt3}c_A`$. Use the following bounds and score

```math
\begin{aligned}
 c_A T &\le k w_A \quad\text{for every } A,\qquad L_i\le2 \quad(i\in D),\\[0pt]
 \Delta &=\sum_{j_A\lt3} c_A\max(0,s-m_A)\le 2(k-|D|),\\[0pt]
 V &=\sum_A c_A\min(j_A,3).
\end{aligned}
```

The shortfall $`\Delta`$ avoids recording where every label departed. At the root $`V=0`$. I show that each rejecting step can raise $V$ by at least one while retaining all bounds.

**Deletion.** Replacing $D$ by any subset $R$ can only decrease $T$. Each active shortfall increases by at most the number of removed labels in that set, times its charge. The total increase is at most $`\sum_{i\in D\setminus R}L_i\le2|D\setminus R|`$. This is exactly the increase in the allowance. Scores and loads on surviving labels are unchanged.

**One more hit.** If some remaining label has load at least one, use its rejected child. Otherwise consider the incidences $`b_i=\sum_{A\in\mathcal M,\ i\in A} w_A`$. Their sum over $D$ is $`T\gt0`$ by (1), so some $i$ satisfies $`b_i\ge T/k`$. For each member of $`\mathcal M`$ containing that label put $`c_A=w_A/b_i`$. Those sets had zero charge. The added mass is one, all loads remain at most two, each new shortfall is zero, and the normalization holds.

In either case make $i$ mandatory. The score increases by its active load including the new charges. All new charges now have one hit. A third hit removes a charge from the active sums, which cannot increase load or shortfall. The total $T$ cannot increase. Apply the deletion bound to remove $i$ and any other labels dropped at the child. This argument uses only witnesses among the stipulated rejecting children.

**Endpoint.** Let $P$ and $R$ now denote the total active and inactive charges. Summing the active loads and adding the shortfall gives

```math
 sP\le \sum_{i\in D}L_i+\Delta\le 2k,\qquad RT\le kG,\qquad sR\lt k .
```

The last inequality uses $`T\gt sG\ge0`$, including the case $`G=0`$. A rejecting path of length $h$ would satisfy

```math
                 sh\le sV\le 2sP+3sR\lt 7k ,
```

which contradicts the stated ceiling. The argument also covers $`h\gt k`$. If $`s\ge r`$, every trace already fits at the ordinary leaf.

The pinned counting proof reaches the same contradiction. New charges total one per assignment step. A charge surviving to the end can contribute to at most one subsequent loaded hit, and a cleared charge to at most two. Counting the departing labels immediately after additions and before clearing includes every surviving charge on all its labels at assignment. This justifies its stronger $`(s+1)P\le2k`$. The weaker bound above suffices and is invariant after every deletion.

## Conditional cost

The [input to the cost calculation](https://github.com/amcnamara/research-complexity/blob/59c81672946b11d903fca46c8842c83dd92fe508/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/trace.md#5-one-lift-and-all-its-costs) matches the earlier reviewed file byte for byte. Its bound counts every child in every pass, with a uniform exponent constant. The law, witnesses in (1) and charges above are proof data. They add no choices to the common geometric description. The argument applies separately at every required live prefix with the same numerical depth. The earlier [trace review](https://github.com/amcnamara/research-complexity/blob/59c81672946b11d903fca46c8842c83dd92fe508/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-trace/review.md) used a support-count depth and gave $`\exp(O(\sqrt r\log^{3/2}(r+2)))`$.

Choose $`s=\lceil\sqrt k\rceil`$. Since $`k\ge9`$, $`(k-2)^2\ge k`$ and this choice is admissible. We have $`h\le7\sqrt k+1`$, hence $`s+h\le8\sqrt k+2\le18\sqrt r`$. Using $`k\le(r+2)^2`$, for any fixed nonnegative integer $C$ the arithmetic gives

```math
            k^{C(s+h)}\le\exp(36C\sqrt r\log(r+2)).
```

This proves the combined rate under the stated cost premise. Optimizing the choice of cap matters. For example, at $`s=1`$ the prescribed depth is $`7k`$, so the given cost expression alone at that cap would be too large. Polynomial cost remains open.

## Frozen tests and verification

- **Nonmonotonicity.** Use three disjoint blocks of twelve labels with probabilities proportional to $`1,10^{20},10^{85}`$, and $`s=11`$. Let $B$ accept when total positive singleton demand is at most $`sF_U`$, or when the input is the full root, or when $U$ is a singleton in the first block. This is legal since each weight can contribute to at most $s$ positive demands. The root accepts at depth zero. At depth one only the first block disappears. For a child in either surviving block, the other large block still has twelve full demands, exceeding its allowance even with the first block's mass. The final root leaf rejects. At the prescribed depth $`23`$ the root accepts. The test uses symmetry within each block and retains simultaneous updates.
- **Rare events.** With hits $`1,2,0`$ on the blocks and optional set containing the entire missed block, weights proportional to $`10^{100},10^{67},1`$ leave only the last weight available. Twelve demands exceed eleven times that weight. At zero last weight the available mass is zero and the zero certificate works. Separately, a missed block of weight eleven is covered exactly by the twelve size-eleven subsets of weight one each. Add a triple-hit block of weight twelve for equality in $`T=sG`$, or weight one for a feasible example with $`T\gt sG`$.
- **Exact controls.** [controls.py](controls.py) checks 78,732 combinations of disjoint sets and caps for an overlapping law on nine labels. These include 12,576 zero-loss cases, 478 cases of oversized traces covered by the sufficient bound and 23 further successes beyond it. The block checks cover six caps including both endpoints. There are 392,955 integer rounding checks through $`r=512`$. I also replayed the pinned [controls](https://github.com/amcnamara/research-complexity/blob/59c81672946b11d903fca46c8842c83dd92fe508/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/charges.py) on 39,366 budget cases and 525 paths.
- **Formal coverage.** [Leaf.lean](Leaf.lean) proves `accepted` from nonnegative weights summing to one and admission of the stated witnesses. Use the finite family of $r$-subsets for the mask index, with their given probabilities. Unordered pair mass is represented by half the ordered off-diagonal sum. Weights outside the allowed subsets are zero. [Depth.lean](Depth.lean) proves the exact iteration, stabilization, fresh charge existence, score increment, arbitrary deletion, endpoint and depth induction. [Rate.lean](Rate.lean) checks the explicit arithmetic. Fourteen axiom reports and all seven from the [pinned charge lemmas](https://github.com/amcnamara/research-complexity/blob/59c81672946b11d903fca46c8842c83dd92fe508/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/Charges.lean) used only `propext`, `Classical.choice` and `Quot.sound` or a subset. The geometric premise is outside these Lean statements.

## Comparison and limits

The active incidence bound resembles the static vertex capacities in [Kühn, Osthus and Townsend, v3, section 1.3](https://arxiv.org/pdf/1304.6901v3#page=3). Here the optional sets shrink, weights can become inactive at a third hit, and the shortfall must also be bounded. The cited definition supplies a comparison only. The proof above is direct.

The program search for weighted traces and third hits located the pinned argument. I also checked semantic historical and paper matches on weighted hypergraph incidence and fractional packing, academic title matches, and references and citations for the [preprint](https://arxiv.org/abs/1304.6901v3) and [journal DOI](https://doi.org/10.1016/j.ejc.2013.11.006). The historical search shard warned of staleness. S2AG CS covers the 10 November 2026 snapshot with citing years from 2020, arXiv metadata ran through 29 December 2026, and Crossref links through July 2026. Edition and citation coverage are incomplete. No priority conclusion follows.

## Replay

Run at the repository root with the shared Mathlib dependencies built. The Lean checks use version 4.19.0, trust zero and warnings as errors.

```sh
set -eo pipefail
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-depth
p=59c81672946b11d903fca46c8842c83dd92fe508:programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/
python3 -B "$d/controls.py"
git show "${p}charges.py" | python3 -B -
git show "${p}Charges.lean" | (
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin
)
(
  set -eo pipefail
  export REVIEW_DIR="$PWD/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-depth"
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  python3 - <<'PY'
import os, subprocess, tempfile
from pathlib import Path
lean = subprocess.check_output([Path.home() / ".elan/bin/elan", "which", "lean"], text=True).strip()
subprocess.run([lean, "--version"], check=True)
with tempfile.TemporaryDirectory() as tmp:
    env = dict(os.environ, LEAN_PATH=tmp + os.pathsep + os.environ["LEAN_PATH"])
    for name in ("Depth", "Leaf", "Rate"):
        cmd = [lean, "-j2", "--trust=0", "-DwarningAsError=true",
               "-o", tmp + "/" + name + ".olean", name + ".lean"]
        subprocess.run(cmd, cwd=os.environ["REVIEW_DIR"], env=env, check=True)
PY
)
node graph/github_math.cjs "$d/review.md"
```
