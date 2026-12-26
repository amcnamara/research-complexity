# A first feasible weight can be expensive even where the answer is fixed

**RANK · reuse · candidate.** Retire the positive live tests for the lower-median name on native HALF-CLIQUE and fixed K3. On an entire subcube the correct answer is zero, one constant weight is always legal, and a comparison that really is reached contains perfect matching. This settles the assigned method test early. A growing scalar saving under the ordinary size hypothesis remains open.

## What changes

Use exact nonuniform DAGs on the original inputs with free constants, wires and sharing, binary AND and OR, and charged unary NOTs including at inputs. A positive circuit uses no NOT. For native HC count $`n=\binom v2`$ edge inputs with threshold $`\lceil v/2\rceil`$. For K3 count the full length $n$, including ignored coordinates, with the fixed seed choices at $`\varepsilon=1`$ in [Kardeş v1, (6)](https://arxiv.org/pdf/2612.00464v1#page=7) and root HC order $`v=\lfloor\sqrt{n/8}\rfloor`$. Claims are eventual on every length of each convention. Logarithms are binary.

A no may name the weight of any no superset. A yes may name the weight of any yes subset. The prescribed rule names the unique minimum-depth weight in this interval under recursive lower-median splitting. At depth $d$ a no-side failure test need only work on no inputs where all earlier depths fail.

| Claim | Scope and external input |
|---|---|
| [A single live failure](live.md) needs superpolynomial positive size, even if aggregated over its depth. | Exact matching on a subcube. Razborov suffices. Rao gives $`\exp(\Omega(n^{1/4}))`$. No ordinary hypothesis. |
| [A fixed pivot](names.md#one-fixed-live-dyadic-pivot) at depth two on HC or six on K3 needs $`2^{\Omega(\sqrt n)}`$ positive gates. | One sparse matching host suffices. The graph containing its flags has a bounded clique number for every setting. |
| The prescribed one-hot **name alone**, even only on no inputs, requires $`q\ge\log n-\log\log n-O_B(1)`$ NOTs at size $`n^B`$. So does the single fixed live failure. | Sparse matching and Sheshadri's packing with its clique cap. Applies to arbitrary circuit redesign for the specified output, including different internal ranks. The answer is constant throughout the restriction. |
| [Other orders](names.md#any-order-with-a-unique-shallowest-weight-on-intervals) obey $`p\,2^q=\Omega_B(n/\log n)`$. | Unique minimum on every interval, with $p$ the number of distinct depths in a specified window of linear length. Same two inputs. Polynomial positive tests alone force $`p=\Omega_B(n/\log n)`$ using only sparse hardness. |
| [An arbitrary legal one-hot name suffices for the scalar output](pricing.md#a-weight-is-enough) at the same NOT budget. | Here assume ordinary size $`s\le n^A`$ eventually at a fixed $A$. Add $`2(n+1)s+O(n^3)`$ positive gates. At equal weight use the layer circuit. Off that layer the direction determines the answer. |
| [A common rank](pricing.md#the-common-rank) for a legal name supplies the scalar cuts without increasing the rank. | Price all rank, name and answer cuts together and pay separately to select them. One fixed polynomial and $`K=o(n)`$ ranks suffice for a growing saving. |

The [parent](https://github.com/amcnamara/research-complexity/blob/ea88c0f99b4eb29086633f14f9ff1f1ad665d014/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-cuts/result.md) had a hard extremal query that earlier feasible weights could hide. Here a tunable ceiling puts the query first. The stronger proof uses a different graph in which the proposed extension can add many edges exactly when an internal clique is absent. The readout resolves the parent's outstanding issue of evaluating the answer without seeing a completed word. No rule for supplying an arbitrary legal name cheaply on the whole cube follows from the ordinary assumption here. The [conditional upper budget](https://github.com/amcnamara/research-complexity/blob/6ec40bc5318da9a2bb4a256cb87947ac10c93540/programs/negation-bounds.md) is unchanged.

**Next decision.** Independently check the fixed-pivot transfer, in particular the uniform clique cap in the packing proof, the two deficit inequalities and the direction of the failure bit. For a distinct upper approach, test whether a common rank can supply the two directional cover conditions in (4) on the entire cube using input-dependent sets of enabled weights. The fixed-priority obstruction does not apply to such covers. No successor or review has been started here.

## Evidence and attribution

* [Even and Smorodinsky v1, Definition 4 and Proposition 5](https://arxiv.org/pdf/1207.2598v1#page=6) give the path ranking. [Andrades v1, Lemma 5.1](https://arxiv.org/pdf/2611.41792v1#page=9) dualizes a clique versus Turán separator to a matching separator. [Rao, 3 September 2026, Theorem 1](https://homes.cs.washington.edu/~anuprao/pubs/matchinglowerbound.pdf#page=1) supplies the stated dense exponent. The author's paper was available while the ECCC download returned a maintenance page. The [Cavalar et al. v2 introduction](https://arxiv.org/pdf/2507.16105v2#page=1) states the older bound and matrix convention. These comparisons concern the predicate on the face. Here the outer graph never changes its answer.
* [Sheshadri v2, Theorem 17 and Lemma 18](https://arxiv.org/pdf/2608.07611v2#page=30), posted 16 December 2026, give the transcript charge and packing comparison. [Artsemyeu's Cslib Frontier transfer](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/HalfCliqueMatching.lean#L183-L234) already obtains the near-logarithmic scale on the **scalar** clique task. The [native audit](https://github.com/amcnamara/research-complexity/blob/b9299179d5636a5f938fc013517374bfea4be87d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native/verification.md) records the related deterministic OR argument. [LIMIT](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/caps.md) tests whole weight layers by this sparse host. Here the restriction concerns one name or one failure on no inputs. No improvement to the known scalar lower scale is claimed.
* The [sparse theorem](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L92-L107) and definitions were inspected in the source archive at that pin. The local copy matched the archive, including SHA-256 `c9a95a2601d527cc186d7db35ef1f866b489d84fa5c9910f9e45ee1619d54cc6` for `LowerBound.lean`. The [prior build receipt](https://github.com/amcnamara/research-complexity/blob/e93b986580eac9cc8016c5acef6bf0d7d4d42fa0/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/build.md) covers the external toolchain. No new build of that library is claimed.
* Compared the shared programs and semantic index for dyadic ranking, layer names, completion, matching, clique and packing. Older local vectors were stale. Academic lookup on 26 December used the S2AG CS snapshot of 10 November, July Crossref links and arXiv metadata through 25 December, including preprint and DOI citation trails for matching and path ranking. Local coverage of the newest preprints was partial. The Sheshadri locator here uses the primary v2 PDF. The searches do not establish priority. No independent verdict is claimed.

## Reproduction

Run from the checkout root.

```sh
d=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-live
for file in check probe cuts
do
    python3 -B "$d/$file.py" || exit 1
done
(cd lean && ~/.elan/bin/lean -t0 -DwarningAsError=true "../$d/Block.lean" &&
 ~/.elan/bin/lean -t0 -DwarningAsError=true "../$d/Cuts.lean")
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

* [check.py](check.py) covers 525,330 deletion patterns and 531 matrices through side three, 569,106 filler counts, 23,043 rightmost pivots and 92,466 priority or induced depth arrays. [probe.py](probe.py) covers 5,208 triangle deletions, 851,968 small joined extensions, 193,539 dyadic inequalities and 66,300 long-gap placements. These test arithmetic and local graph identities, without testing the asymptotic hardness premises.
* [cuts.py](cuts.py) checks 7,168 directional codes, 12,255 odd cuts and 272,544 joint decodings. It permits arbitrary inactive test values pointwise. Positive implementation on the whole cube remains an explicit condition in the upper argument.
* [Block.lean](Block.lean) checks `lower`, `tight_iff` and `dummy` for the variable block by independent lists. [Cuts.lean](Cuts.lean) checks `readout`, `lift_readout`, `prefix_failure`, `pivot`, `join_prefix` and `charge`. The latter two take the graph implications and the rank-rise premise respectively. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound` in union. The asymptotic placements, DAG counts and connections to external results are hand proofs.

Intermediate deliveries were `2b74baeafcdee3c707acd3b3c2cc09d998eeaf0f` for the live matching face, `b3149fc169995f4270984857fbfc31d40014cd44` for its Lean block, `b28ad2378e10257e2eaad1361bf2a6bab569c1c8` for the stronger name obstruction and `4cc077712a8740dba1bc0419fbd55ff3e79a9484` for the scalar readout.
