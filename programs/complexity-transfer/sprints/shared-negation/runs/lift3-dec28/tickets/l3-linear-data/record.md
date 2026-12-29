# Linear data and one residual decision

**PRODUCT · circuit · candidate.** For the same fixed family and both full closures, a single ordinary monotone test with a particular average advantage would suffice for an unbounded saving. The needed advantage is open. Two natural methods for building the decision have superpolynomial physical obstructions. Neither obstruction gives the unrestricted lower midpoint.

## Decision and scales

Use $`\ell=\log_2 P`$ and $`L=\log_2\ell`$. The strongest constructive target obtained here is [the one-test inequality (9)](laws.md#one-ordinary-monotone-test-at-a-time) at `1fc08feefef269682029e9d81547580ee59227a2`. For **each** pair of laws on the two remaining signs, add the mean negative weight minus the mean positive weight to $`P+W`$ times the best acceptance advantage of one monotone circuit of size $`P^5`$. Reaching $W$ would suffice. Cutting a residual chain shows necessity with the actual chain size as test budget.

* [The common return](return.md) at `ee958e882af4c8bdeb1493d3672acc638de13ac8` prices one physical copy, the selector, both reviewed outputs and the final two gates. At fixed size cap $P^8$, (9) at diverging $`W=O(\ell)`$ gives $`\ell-\log_2 W+O(1)`$ NOTs. At $`W=\Theta(\sqrt\ell)`$ this would be $`\ell-L/2+O(1)`$, and at $`W=\Theta(\ell)`$ it would be $`\ell-L+O(1)`$. An order subsequence gives just that subsequence. Tests on the supplying data of order $`n=\Theta(P\ell^2)`$ need exponent slack as in (10), or use the bounded scores of (13). [The chain projection](chain.md) at `7b5ee8da229f6e61fd9fabb764ea60d45e19fbe7` retains every tuple permission in one linear connected piece. A further sparse substitution covers **all** remaining inputs in the receiving direction.
* [A sufficient signed approximation](reads.md) at `01e2364de3979fae51ae160f183d0cf320a5706e` asks to use negatively only positions of total mass $`1/(2W)`$ or less for every port weighting, with error sum at most $`1/128`$ for the given two laws. It achieves the right order of that mass on the restriction to one varying logarithmic piece among $`\Theta(P/\ell)`$ pieces. The averaging control does not extend to arbitrary configurations by the same estimate. The next decision is whether one can obtain (14) on the whole remaining promise or violate it with a common weighting and pair of laws. A violation would still leave the weaker (9) to test.
* [The exact recursion](states.md) at `2c23d94f3a833c4a7a95e687c65ae2d1b9a9d047` shares every weight cut at once. Its enumeration of cleared sets still grows faster than every fixed power at diverging width. [The two-mask argument](collapse.md) at `285d11caadef5e162b7c659c0e95e4a504e3e6f0` gives a simultaneous constant substitution in any successful monotone band DAG. Almost every deletion set loses all exact complementary pairs with **no** loss of inputs or gates added. A program depending on one nonconstant such pair for each set costs at least $`\binom m{w-1}^{1/2}-O(P)`$. This covers arbitrary joint use of these pairs. Only one-sided correctness at opposite signs need not imply complementary values on (6).
* [The comparison bound](comparisons.md) at `2c23d94f3a833c4a7a95e687c65ae2d1b9a9d047` excludes common trials even with per-reference choices of weights and many prespecified cross interactions. A cheap switch circuit on the tested restriction escapes it. [The interface bound](interface.md) at `9c374f30096d6dd4bd06ba72762ad2338a218e09` uses the same active ports for two different purposes and counts distinct restricted computations. Only pure or bounded-multiplicity parts give a corresponding direct gate price. All these arguments permit adverse off-band values. None needs a chosen proof support. The stricter lower direction stays at the [three-premise comparison](../../../../SPRINT.md#remaining-work-in-lift3-dec28) of $`\ell-L-O(1)`$ in general.

No growing full-host improvement is established at any degree or on a subsequence. The growing widths for the small-data and routed controls refer only to the specified restrictions. The lower tests for particular designs do not exclude redesign with arbitrary shared physical producers.

## Which adverse laws survive

The [exponential-size comparison of GUARD](../l3-weak-guards/computed.md#an-obstruction-even-on-computed-inputs) at `316488dc01033a6cb3dc5b011f2754de21bc34ff` gives a useful test of the difference between the two games. **Any** two laws on the remaining signs with acceptance advantage at most $`2^{-\chi P}`$ for every positive circuit of size $`2^{\xi P}`$, for fixed positive $`\chi,\xi`$, already satisfy (9) at every logarithmic width even with a constant test. Indeed choose a small fixed $`\beta\gt0`$ with $`\beta\log_2(e/\beta)\lt\xi/2`$. Apply the state calculation on the full port span extension at width $`V=\lfloor\beta P\rfloor`$. The recurrence and binomial estimate still apply at this width, giving cost below $`2^{\xi P}`$. Add the gap bounds on its $`P+V`$ positive cuts as in the necessity proof of (9). Then

```math
 \Delta\ge V-(P+V)2^{-\chi P}=\Omega(P).
```

This argument only uses large circuits to deduce a property of the laws. The mean term itself then pays the whole requested advantage at the small budget. More generally a violation of (9) at width $W$ and polynomial cost would have to allow an advantage greater than $`W/(P+2W)`$ at the state price for width $2W$, since $`\Delta\lt W`$. Thus the gap between the two test sizes matters in using an adverse pair. GUARD's own relative-margin obstruction is unaffected.

## Context and verification

The pinned parent and controls are linked at each use. The original selector, per-cut recursion, binary span test, hard classes, routing, reviewed pair and published residual reductions remain inputs. The new scope here is one integer program for the linear data, the two-mask and sparse comparison restrictions, and the mean-weight criterion for that program. Compare [the earlier two-law test](../../reports/2026-12-29-014629-two-laws.md) at `286ea4a5045cc5bb4b229b3f4002f02ecc89fc5b`. It asks for a relative margin on a difference of two monotone tests and uses a different score. The lifted product and the [prior small-data work](../l3-short-bands/record.md) at `eaf79faedb8adf3edb909bf08cb5a9e0538ff0e5` already give conditional restrictions, count sharing and the smaller full-assignment example.

I checked current and historical records by operation, the semantic indexes and the offline academic graph. Topics included clipped circuits, shared linear witnesses, threshold asummability, permutation networks, weak Boolean lattice embeddings and approximate sorting. Compare [Kardeş v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10), [the two-sum condition](https://arxiv.org/pdf/1603.00329#page=7), [the published record with changed title](https://doi.org/10.1007/s11238-017-9606-z), [the definition of weak embedding](https://arxiv.org/pdf/1606.08226#page=1) and [O'Donnell, section 8.4](https://arxiv.org/pdf/2105.10386#page=220) for biased expansions. The application proofs give the details used. I checked reference and citation records including the threshold preprint and DOI, the analysis text, the recursion preprint and the routing DOI from the prior work. S2AG CS v2 of 10 November 2026, Crossref to arXiv through July 2026 and arXiv changes through 25 December 2026 give partial coverage. Local history vectors were stale, older citation edges incomplete and no S2AG corpus ID resolved for the recursion preprint. These checks establish no priority or independent review.

[Tags.lean](Tags.lean) checks local comparison separation and its density count. [TwoMasks.lean](TwoMasks.lean) checks exchange connectivity, constant values and favorable pin inequalities. [Laws.lean](Laws.lean) checks the tilted inequality, empirical slack, both shift counts and the clamped cut identity. The printed axioms are `propext`, `Classical.choice` and `Quot.sound`. The circuit interpretations, minimax, sampling, lifting inputs, graph placement, cost bounds and asymptotics are hand proofs.

[Controls](controls.py) include all twenty monotone three-bit tables and arbitrary irrelevant cut answers. [Mask tests](masks.py) check 84,672 ordered pairs, 6,450 connectivity cases and two equality-only escapes. [Interface tests](interfaces.py) check 45 small injections, 895 biased inequalities and 1,071 order and gap cases. [Law tests](law_checks.py) check 214,500 shifts, 82,784 lookup words and 14,553 tilt inequalities. [Read tests](read_checks.py) check 10,240 prices, 3,200 cuts and 148,960 valuation tests. These are finite checks. I reran the prior 34,304-case small projection and earlier threshold checks. Reproduce with Lean 4.19.0 and sibling Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-linear-data
python3 -B "$d/../l3-short-bands/finite.py"
for f in controls masks interfaces law_checks read_checks
do
  python3 -B "$d/$f.py"
done
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
for f in Tags TwoMasks Laws
do
  (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean")
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
