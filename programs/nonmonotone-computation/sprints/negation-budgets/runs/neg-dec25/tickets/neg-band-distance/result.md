# When a nearby guard suffices to remove one NOT

**BAND · reuse · candidate.** Polynomial $`P(G)`$ suffices for polynomial elimination when $s$ counts the entire source, including the positive guard. For every total increasing output on $n$ independent bits the minimum positive binary DAG size satisfies

```math
M(F)\le 3sR(G)\le 3sP(G),\qquad P(G)\le (R(G)+1)^2/4.
```

The construction is exact on the whole cube. It allows arbitrary depth, fan-out and reuse of the same complemented signal, and gives a bound on unrestricted positive size. It needs no hardness assumptions. Counting just the two frozen branches would change the answer. A [height-one example](transfer.md#if-only-the-two-branches-have-a-size-cap) has linear branches and polynomial $P$ while some resulting outputs require exponential size, since an uncharged guard can encode an arbitrary subset of an antichain.

## Why the price is additive

For an increasing representative $H$, let $t$ be the greatest number of words on a strict chain of disagreements with $G$. The two possible directions of error cannot occur on one chain. Write $`S_j(n)=\sum_{i=0}^{\min(j,n)}\binom n i`$. The proposed $P$ minimizes $`(1+m)S_t(n)`$ over representatives, where $m$ is the smaller of the two boundary counts of $H$.

[The direct composition](transfer.md#the-direct-composition) prices the earlier height transfer and both mask identities at their actual directed depths. A sharper construction uses only **one** deletion recursion, shared across all masks. A list of $v$ high words need cover only the high inputs that remain high after some $q$ deletions. Cover means containing at least one listed word. For $R$ minimize $`S_q(n)+v`$ over these covers and the two orientations, allowing duality on the entire circuit.

[Equations (4)–(8)](transfer.md#high-words-that-must-be-covered) show how to get the list from any representative. A false input surviving the recursion would have a high subset after $q$ deletions and must therefore fail a mask. The final circuit uses no gates for $H$. This is an existence bound with the representative or covering data supplied nonuniformly. Padding can increase the height of a fixed witness even when its gates ignore the new bits.

## What the test adds

Take $`n=2m`$ independent bits in pairs. The first pair chooses between two tests. Any collision is high. With the first port present, at most $`e-1`$ empty pairs suffice for high. With the other port present require a complete orientation of even parity on the remaining pairs. Fix $`e\ge2`$ and take large $m$. This guard has linear size and **both** boundary counts are exponential.

* [The family calculation](family.md) minimizes over every increasing replacement and gives $`P=(m+1)S_e(2m)`$ and $`R=m+S_e(2m)`$. The direct positive circuit costs at most $`s(S_e+S_{e-1}+m+1)`$, hence $`O_e(s n^e)`$. A separate family on triples attains equality in the quadratic certificate comparison.
* [The earlier mixed tests](mixed.md) distinguish the examples. Simply accepting almost complete choices would already follow from the repeated-label row cover. The parity variation defeats polynomial explicit row lists in either orientation. Direct use of singleton deletions and arbitrary positive extensions fails exponentially, as does its dual. The earlier general height theorem combined with masks already implies polynomiality. The new family separates that composition from the direct tests.
* [The sharp comparison](price.md) applies to **all** guards above pair collisions at disagreement height at most $e$. A positive circuit colors pairs to isolate a logarithmic number of holes, fills them by parity and tests the dual guard on swapped ports. More holes are handled by erasures. This gives the following prices for common wiring at the two ordered branches. The same explicit parity guard attains both lower bounds.

| Common branch access | Minimum sites on the example | Binary gates sufficient throughout the class |
|---|---|---|
| Exact | $`\Theta_e(m^e/(\log m)^{e-1})`$ | $`O_e(s m^e/(\log m)^{e-1})`$ |
| Fixed pointwise error $`0\lt\epsilon\lt1/2`$ | $`\Theta_{e,\epsilon}((m/\log m)^e)`$ | $`O_{e,\epsilon}(s(m/\log m)^e)`$ per draw |

Both lower bounds allow arbitrary positive adaptive queries and free processing but require one wiring or law for every compatible branch pair at the specified guard. They compare different targets. They do not constrain all rewrites of one supplied DAG. **Necessity of polynomial $P$ for cheap unrestricted elimination is outside this sufficiency test.** The reuse obligation remains open for arbitrary guards. A distinct next upper-bound test is to replace disjoint pairs by overlapping conflict edges. The missing step is a positive way to fill or certify the few remaining choices when one vertex affects several edges.

## Verification

[Prior work and scope](comparison.md) records the sources, limitations of the searches and which implications already follow from prior results. Priority and independent review remain open.

* [Cover.lean](Cover.lean) proves `build`, `survives`, `correct`, `eliminate` and `charge`. It derives a cover from the directed path exclusions, proves the circuit identity for the deletion states and checks the final arithmetic on supplied counts.
* [Completion.lean](Completion.lean) proves `change`, `fill`, `fixed`, `complete` and `sound`, using parity on actual lists. These check the two implications for a single coloring in (18). The orientation chosen for the soundness proof is a witness to a failing conjunct. The circuit enumerates the parity guesses.
* Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound`, with choice absent from `charge`. Neither file formalizes the whole DAG model. The finite counts, costs of the gate implementations, coloring existence, sampling and site lower bounds are hand arguments.
* [check.py](check.py) checked all increasing guards through four inputs, including 28,224 ordered pairs on four bits. At three inputs 2,288 legal guard and branch triples yielded 527,040 evaluations over admissible lists and budgets. Dropping all masks gave 2,684 discrepancies. Shortening positive depths by one gave 1,039. The two minima agree through four inputs. Five-bit majority gives $`P=11,R=9`$ over 7,581 possible representatives. Here three triples suffice to cover all four-sets and two triples cannot.
* [gates.py](gates.py) builds positive binary DAGs for both constructions and checks all words at $`(m,e,k)=(4,2,2),(5,2,3),(6,3,4)`$ with three targets each. It independently checks (9), its dual and both counts in (10). All 18 output tables matched. Shortening the deletion depth broke the collision target on 8, 16 and 32 words respectively. Omitting the dual disjunct broke the complete-occupancy target on 4, 8 and 16 words. Small tests use explicit colorings per $k$-set and direct omitted-group parity. They check semantics without claiming the asymptotic list savings at these lengths.

Replay from the repository root with

```sh
T=programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-distance
python3 -B "$T/check.py"
python3 -B "$T/gates.py"
(cd lean && ~/.elan/bin/lean "../$T/Cover.lean" && ~/.elan/bin/lean "../$T/Completion.lean")
python3 -B -m unittest discover -s research -t .
node graph/github_math.cjs "$T"/*.md
node --test graph/test_markdown_math.cjs
```
