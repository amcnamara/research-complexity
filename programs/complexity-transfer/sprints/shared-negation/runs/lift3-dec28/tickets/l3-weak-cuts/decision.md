# What a weak residual test must communicate

**REDESIGN · compare · candidate handback.** The restricted relative game meets both requested thresholds. At any fixed positive balance fraction there is one pair of laws on the actual disagreement, fixed before the two circuits and their independent cuts, giving exponentially small payoff at sublinear information on positive hits. The unrestricted game remains open. Indeed a positive cubic circuit beats these particular laws outright.

Use the [fixed family and full closures](host.md#experiment-and-premises) in [the brief](../../../../SPRINT.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`. Let $P=16v$, $\ell=\log_2 P$, $L=\log_2\ell$. Preserve the labelled ordered split graph, requests, matching, singleton first-core charge, exact answers, and binary AND, OR and unary NOT costs including input complements and each shared producer once. Use the reviewed disagreement $Z$, $X=U\cap Z$ and $Y=V\cap Z$, with no supplied flags. The three inherited inputs are induced packing, fixed full-alphabet Index lifting and connected rational Tseitin degree. The last two are needed for the omitted filters. No further hardness assumption is used for the main result.

## Result

For $B\le A$ everywhere, call $A=1,B=0$ a hit. Score it by $u-2v$, with $u,v$ its probabilities under the positive and negative laws. For each physical test use any cut with a fixed positive fraction of the designated raw ports on each side. Count records of distinct crossing sources in **both** directions, including all raw bypasses and actual feedback. For each receiver condition on its own raw inputs. Let $I$ sum these four conditional entropies under the positive law restricted to hits. Let $I_0$ sum them under the unconditioned positive law.

* At $I=o(P)$ the score is at most $2^{-\Omega(P)}$, even for $I$ at most a sufficiently small fixed fraction of $P$. At $I_0\le h$ it is at most $O(h/P)+2^{-\Omega(P)}$. Thus $h=o(\sqrt\ell)$ beats the midpoint margin and $h=O(1)$ gives $O(1/P)$. The same estimates hold after averaging, weighting conditional costs by hit mass.
* [The tail estimate](margin.md#proof) allows arbitrary local predictions of incoming values. It also allows adaptive raw probes with the specified records and final replies of exponentially many individually small monotone tests sound on **either** sign. Intermediate uses still count. The [comparison extension](comparisons.md) allows ordinary predictable records together with exact comparisons of unbounded private scores, charging a constant per comparison in expectation or by a tail.
* [The original placement](host.md) proves the estimate for fractions above $2/7$. The [stronger placement](balance.md) uses one raw port per data socket and works at **all** fixed positive fractions with the same laws. For smaller fractions one replaces $P$ in the information test by $Pz^2/\log_2^2(2/z)$ when this is at least a large constant times $\ell$. Here $z$ is the largest product of opposite cell fractions of the two cuts.
* The [signed extraction and literal costs](margin.md#which-conversions-this-excludes) apply to the sole decision bit, with no preservation of auxiliary outputs. At $P^8$ a $k=O(\ell)$ signed decision forces average $\Omega(P)$ conditional information on the accepting indices after independent redesign. Bounding $I_0$ by $1\le h\le P$ per derived pair would force $k\ge\ell-\log_2 h-O(1)$. At $P^6$ the corresponding weak-trial classes cannot supply the [relative conversion](../../reports/2026-12-29-014629-two-laws.md#from-a-relative-margin-to-the-literal-cap) at $\ell-L/2+O(1)$ or $\ell-L+O(1)$ under the indicated smaller costs. Constant unconditional cost blocks every growing saving. These are restrictions at fixed degrees independent of the saving, on all orders and subsequences.

**First failed premise.** One cannot infer low communication from small inversion count. The [reviewed full decisions](../l3-review-windows/review.md) already have logarithmic count, meet the physical cap and force linear information. On the new laws the common weight permits positive simulation of both rails at $O(P^3)$ gates and **zero NOTs**. Rare transmission attains the unconditional order $h/P$. A fixed matching tested only by equality loses even to four predictable rails. See [the three controls](escapes.md). No unrestricted bound on $K_8$ improves, including at other fixed degrees or on a subsequence.

## Relationship to the other evidence

The [previous test](../l3-boundary-queries/game.md) at `8d8a750226817b69b0b768512032ad8463870270` used equality, a single positive distribution and no false hits. The [supervisor experiment](../../reports/2026-12-29-014629-two-laws.md) at `286ea4a5045cc5bb4b229b3f4002f02ecc89fc5b` specifies two laws and the physical conversion. The present proof uses a parity of jointly demanded bits and controls the amount of positive hit mass with each predictive cost.

The [parallel GUARD result](../l3-weak-guards/result.md) also uses a parity on independently chosen cuts. Its different layout combines a sweep with parity, and gives an unrestricted $O_a(\ell/P)$ score on those laws and a bound for comparison counts. I encountered that overlap after publishing the placement, information proof and varying balance bound. [The subsequent transfer](comparisons.md#transfer-to-a-law-with-an-unrestricted-bound) uses GUARD's median argument and, conditional on its exposure and sweep, bounds the score on its mixed law by $O_a(\ell h/P^2)+2^{-\Omega(P)}$ at small on-hit information plus comparison cost $h$. This conditional application does not enter the main theorem.

**Next decision.** Test whether the accepting fixed-word comparisons of a circuit with a growing saving can be partitioned into a low-information part and an exceptional part whose *total positive hit mass* is small. The tail bound permits such exceptions. A claim for every individual transcript must first survive the rare-transmission control and the fixed-width full circuit. A negative test would be a family with a growing saving and a substantial mass of high-information comparisons. This is a proposed question only.

## Literature and scope

[Braverman and Weinstein, Theorem 1](https://arxiv.org/pdf/1112.2000#page=3) lower bound information cost at bounded error by log inverse discrepancy, including inner product. [Chakrabarti, Kondapally and Wang, Lemmas 3.3 and 3.6](https://arxiv.org/pdf/1205.0968#page=7) connect corruption and transcript information for rectangular input laws. [Roughgarden, Theorem 3.1](https://arxiv.org/pdf/1509.06257#page=44) gives the two public parity checks for equality. [Rao and Regev, v3, Theorem 1.1](https://arxiv.org/pdf/1703.10205v3#page=2) give the expander sampler moment comparison. The elementary estimates used here are included in the proofs. The application concerns a rare event under two laws on the fixed graph, two placements and predicted incoming records. It uses no new general discrepancy or walk theorem.

I checked the program and shared history, semantic search and offline scholarly graph. I sampled available references and citations for `1112.2000`, `1205.0968` and `1509.06257` and their DOI records, and for `1703.10205` and its arXiv DOI. I inspected the indicated primary statements. The local history reported staleness. S2AG CS v2 is dated November 10, 2026 with citing years from 2020, Crossref matches from July 2026 and arXiv metadata through December 25. Some reference lists were empty. I have not reconciled all print versions or established priority. No outside result beyond the indicated graph and lifting premises is needed for the structural claim.

## Verification and replay

[Margin.lean](Margin.lean) checks opposite cells, the terminal count, the sign-matrix estimate from row orthogonality, skew area, the two weighted counting steps and the sweep interpolation. It uses the arithmetic mean bound after the inner Cauchy estimates with the same constant. The printed axioms are subsets of `propext`, `Classical.choice` and `Quot.sound`. The host, sign realization, communication induction, probabilistic estimates, asymptotics and cost implications are hand deductions. This is candidate evidence, without independent review.

[tests.py](tests.py) checks 14,112 terminal settings, 1,427,660 joint cell counts, 131,616 oriented rectangles, 12,554 joint records with 16,392 hits, 65 length cutoffs, 65,536 equality tests, 2,048 complement settings, 8,192 masking cases and 16,384 median cases. [walk.py](walk.py) checks the coupled permission gadget and integer weights for walks of one through three steps on a small degree-three example, including missing contacts, collisions and 105,428 blocker cases. These are finite controls. The earlier equality, residual and adverse control scripts were also replayed at the pinned revision.

From the root use Lean 4.19.0 with sibling Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -eo pipefail
dest=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-weak-cuts
wcprior=${dest%/*}/l3-boundary-queries
pin=3ac0b456bf90261816fdb1e8a41678086bf9680a
for f in tests walk; do python3 -B "$dest/$f.py"; done
for f in game residual controls; do git show "$pin:$wcprior/$f.py" | python3 -B -; done
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
t="$PWD/$dest"
(cd lean && "$HOME/.elan/bin/lean" --version)
git -C "$HOME/Workspace/math/.lake/packages/mathlib" rev-parse HEAD
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --root="$t" "$t/Margin.lean")
node graph/github_math.cjs "$dest/"*.md
node --test graph/test_markdown_math.cjs | tail -10
```
