# A unique report and a unique endpoint are different promises

Consider the [unchanged cycle graphs](https://github.com/amcnamara/research-complexity/blob/8690a75663fcca6ba4c5e52926dfcb83aae8dd85/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-joint-answers/cycles.md#the-family). The blue source is specified. Every other genuine endpoint is red. There are $`2^{(n-1)r+1}-1`$ such endpoints on **each** input. The forced colour is unique while the endpoint is highly nonunique.

In the table $n=3$, $r=4$, and one ternary function of a vertex label may be queried. The deterministic decoder has no other instance access except candidate membership checks. The cost $`L=v+\ell`$ counts those checks and the final list, $`\ell\ge1`$. The row with a supplied valid name explicitly gives the decoder additional information.

| What is given or guaranteed | Minimum $L$ |
|---|---|
| A unanimous value is forced. On disagreement the report is free, even outside the image. | 8 |
| Each call must report a value at some endpoint of the input. | 5 |
| A hidden endpoint is fixed adversarially before all questions and every answer uses it. | 5 |
| A hidden endpoint is designated by a public selection policy chosen to help the decoder. | 3 |
| The name of a valid endpoint is supplied as input. | 1 |

Persistence makes no difference on just one call. The proofs below give their relation with **any** call budget. Every list in the table is checked against the original sets $E_z$. No assumption that the given graph has a unique additional endpoint enters the computations.

## What can be unanimous?

For an arbitrary public family of nonempty sets $E_i$ suppose a public function $f$ has a unique value $a_i$ on each $E_i$. Whenever two sets overlap their values agree, by evaluating $f$ on the shared member. Thus the values are constant on each connected component of the intersection graph. Conversely a component label can be assigned to each vertex in the union unambiguously, assuming enough symbols. With enough symbols to name components, some unanimous report permits recovery on the entire family exactly when each component has a vertex common to all its sets. On learning the component the decoder can return that vertex.

Here every pair overlaps, but the entire family has empty intersection. Even naming an equivalence class of witnesses unanimously cannot distinguish any inputs. This also applies inductively to any sequence of questions each required to be unanimous on every input reaching it.

If instead a question may be mixed and off-promise reports are free, any two forced reports still coincide. Choose that forced value if it exists anywhere, and otherwise an arbitrary value, once per question. This defines **one deterministic common completion**. It uses no supplied name and need not arise from any fixed endpoint. The list and rejected candidates must hit all $E_z$, costing $`C_n(r)`$ even with unlimited questions. This is the [earlier common-rule result](https://github.com/amcnamara/research-complexity/blob/8690a75663fcca6ba4c5e52926dfcb83aae8dd85/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-joint-answers/rule.md#which-promise-and-which-functions). A mixed **Boolean** function attains both bits. Even there, answering each question within its own image does not require a common witness across questions.

## A fixed but hidden witness

Require answers $f(x)$ with one fixed $`x\in E_z`$ chosen adversely. With $p$ arbitrary $n$-symbol questions, the exact condition is that at most $`n^p`$ lists $P_c$ of size at most $L$ cover the failure-word space by the [whole-box sets](capacity.md#a-necessary-covering-by-lists):

```math
D^r=\bigcup_c X(P_c).
```

Necessity is the same fixed-witness lower test as for changing witnesses. For sufficiency, map every possible endpoint to its first failure word $w$. Select once and for all a code $c$ such that $`w\in X(P_c)`$. The questions ask for the $p$ digits of this code. Their answers assemble to the code of the hidden endpoint, since it is fixed. Its index lies in $B_w$, so that list succeeds. The code is a function of the vertex label alone. Repeated questions have identical answers.

For the assigned game, where witnesses may change across calls, the same test is necessary. Sufficiency by this particular coding argument would require the digits to refer to one code. The [loss-set recurrence](adaptive.md#the-finite-game-at-any-length) tracks changing witnesses exactly. In every range here proved sharp by the fixed-witness count, **even adversarial persistence** gives no reduction of the optimum. For a single candidate the distinction is especially simple. A single candidate handles only its own failure word. Adversarial persistence and changing witnesses both require $r$ calls and the local strategy attains that bound.

## Choosing the designation

Suppose instead that a policy $`s(z)\in E_z`$ may be designed along with the decoder. The decoder knows the policy but is given no value of $s$ for free. Its questions now receive $`f(s(z))`$. The exact optimum over policies is

```math
n^p L\ \ge\ C_n(r).
```

On the negative continuations there are at most $`n^p`$ lists. Their union must hit all sets, giving the lower bound. Conversely take an ordinary optimal hitting set of canonical labels and partition it into lists of size at most $L$. The policy selects the first valid member for each $z$. Return the list code by functions of this member. The decoder can even include that particular member among the tested or returned candidates. The smallest possible range of a selector is exactly $`C_n(r)`$ since every range is a hitting set. Finding a valid member to designate is itself a selection operation, with no implementation cost justified here.

If a new problem has genuinely singleton sets $`E_i=\{s_i\}`$, the same proof gives $`n^p L\ge|\{s_i\}|`$. In that problem all reports on vertex functions are forced, including separate bits. This is a change to the eligible sets. The [coordinate-swap criterion](https://github.com/amcnamara/research-complexity/blob/239b40ae67e14d37b9503d9173393baed1771451/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-selection/selection.md#two-different-quantifiers) explains the loss when attempting to reconstruct a vertex from separately forced or freely completed bits on the original sets.

## Names and resource accounting

* A supplied **valid** endpoint name can simply be returned. A supplied certified failure word also suffices since it gives a canonical valid label. Either input provides the missing selection.
* More generally, if an external name $a$ leaves a known subfamily $I_a$ possible and reports on disagreement are free, the exact cost is the maximum over possible $a$ of the minimum number of vertices hitting that subfamily. Pairwise overlap persists after conditioning on $a$, so the common-completion lower bound applies within each subfamily. Choose a hitting list separately for each supplied name for the upper bound. If instead the decoder selects a query name, there is no such restriction on the subfamily.
* A candidate named by the decoder carries no such certificate. Testing it uses one membership check. The distinguished source name is public and is excluded from the acceptable answers.
* The input names of the local truth tables and their wiring belong to the printed graph. The restricted model charges access to that description separately. With the full description visible, $`S(S(s))`$ from the distinguished source $s$ is already a valid answer on these graphs.
* A chosen total completion on mixed questions has no obligation to convey any independently supplied name or to implement a helpful selection policy. All the sharp lower bounds allow a fixed deterministic answer on each repeated question.

Thus a transfer using uniqueness must explain how the permitted transformation makes the target witness unique or enforces a useful coherent designation, and account for every newly supplied name. These observations give no lower bound on a separator reading a full printed graph.

## Checks

Run `python3 -B names.py` in this directory. The [script](names.py) checks the canonical examples including the designated buckets. The [raw bound](capacity.md#three-symbols) gives $`U(7)\lt81`$ and $`3U(4)\lt81`$. The eight-row cover and the five-row residual cover are checked directly. Hence the costs are respectively eight, five, five, $`\lceil8/3\rceil=3`$, and one.

A failed variant counted covered indices in place of whole witness boxes. In five ternary positions the seven rows with zero-based base-three ranks $`18,188,40,91,110,62,156`$ cover 174 indices, exceeding two thirds of 243. They handle only seven entire boxes, far below the required 81 for one question. The script verifies both numbers. This list therefore supplies no improvement.

[Names.lean](Names.lean) verifies the persistent-code equivalence, the designation argument for fixed lists and agreement on overlaps. The reductions to the finite tree and the counts are hand deductions. Lean 4.19.0 with `--trust=0` reports `Classical.choice` for `persistent`, `propext`, `Classical.choice` and `Quot.sound` for `designated`, and no axioms for `unanimous`. From the root run

```sh
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true ../programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-global-symbols/Names.lean)
```
