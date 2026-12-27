# CHECK · Finite extraction from a weight clip

**Confirmed for the assigned construction and finite inequality.** I checked [the lift, (11)–(17)](https://github.com/amcnamara/research-complexity/blob/4180d63c4517f0407a120f424783fc4fdde81c8e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-ballot/lift.md) and [the finite argument, (18)](https://github.com/amcnamara/research-complexity/blob/4180d63c4517f0407a120f424783fc4fdde81c8e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-ballot/lower.md#finite-extraction-inequality) of `sn-clip-ballot` at `4180d63c4517f0407a120f424783fc4fdde81c8e`. The pin includes the [parent result](https://github.com/amcnamara/research-complexity/blob/4180d63c4517f0407a120f424783fc4fdde81c8e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/results/sn-clip-ballot.json). Its asymptotic application has additional premises. This verdict covers only the finite claim. It needs neither a quantitative matching theorem nor a family of hard public instances.

With the given seed, public marks and packing assumptions, one increasing bit on $`N=mnk2^{Dl}`$ raw inputs has both positive clips, threshold and switched source at split $`kp`$ at the joint price below. For the single graph output on independent vertex inputs, every exact redesign with at most $`q=\lceil\log_2(r+1)\rceil`$ NOTs satisfies the second line.

```math
\begin{aligned}
s' &\le O(m(s+1))+(m+n)^{O_{A,D}(1)}(u+1)\binom{nk}{k}^2,\\[0pt]
S_q(T)+1 &\ge \min\left\{\frac{S_0(f)}{2(n+1)L_+},\frac{B}{2(a+1)}\right\}.
\end{aligned}
```

Here $`S_0(f)`$ prices the **original** bit. The same enlarged bit works at every vertex and for every public word. Each binary AND and OR and each unary NOT, including an input negation, costs one per physical gate. The DAG is nonuniform, with free inputs, constants, wiring and fan-out, and unrestricted depth and sharing.

## Independence of this review

I froze the adverse test and exposure at 01:06:27 UTC on 27 December 2026, before the deferred reading. The [approved revision](https://github.com/amcnamara/research-complexity/blob/a7ba3da6bc3a49bc4c72de3effc908675e1625dc/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/reports/2026-12-27-005846-prices.md#L3) was pinned at 01:10:12. I am a returning reviewer. Earlier tickets on pairs, adjacent budgets, signed lists, strict success, one pair, cells, six pairs, codes and gain exposed me to threshold clips, cofactors, first inversions, identification, matching and sharing arguments. I knew of related constructions from program reading and earlier searches. I did not recall a proof of this precise claim.

I tried disjoint edges with a cross, undesignated extensions, changes of inversion order, equality at the rank boundary, repeated or constant marks, extreme splits, ties and inconsistent mixed words. [The independent hand proof](independent.md) and [rank lemmas](Rank.lean) were published before I inspected the pinned proof. The [test record](tests.md) distinguishes checks made before and after that inspection.

## Audit of the pinned lift

**Parameters.** Use all $m$ designated edges as types, including any constantly unmarked ones. Two different types conflict when either cross is present. This gives a simple graph of degree at most $D$. Each type has $`nk`$ cells with $D$ incidence ports in each letter. The parent uses $`2n`$-bit messages. With $`k=\lfloor n/(A\log_2 n)\rfloor`$ and $`l=\lceil 4n/k\rceil`$, the probability that any set of $k$ cells loses any nonzero message is at most

```math
2^{2n}\binom{nk}{k}2^{-kl}\le 2^{-2n+2n/A}\lt 1.
```

Thus the phrase “sufficiently large fixed” for $A$ in the parent permits **every** assigned integer $`A\gt4`$ for the finite construction. For sufficiently large $n$, $`k\ge n/(2A\log_2 n)`$ and $`l\le8A\log_2 n+1`$. Every chosen set admits a fixed linear left inverse extended to arbitrary strings.

**Full cube.** Write $`a_i,d_i`$ for the parent's all-copies and any-copy readouts. Let $`H'`$ count all raw ones at split $`kp`$, including multiple letters in a cell, and write $P$ for the parent's disjunction of override tests. Its bit is

```math
g=\bigvee_i f(a_i)\lor(H'\land P).
```

All terms increase. Below the split $`k|a_i|\le |z|\lt kp`$, so the positive lower clip on $`a_i`$ is exact there. At or above the split suppose $`f(a_i)=1`$ and the early tests fail. Then $`a_i\ne0`$ since $`f(0)=0`$, so $i$ has at least $k$ occupied cells. Since $`a_i\le d_i`$, the upper clip test on $`d_i`$ forces $`|d_i|\le p-1`$ when it fails. With no multiple letters, $i$ has at most $`k(p-1)`$ ones. There must be at least $k$ more, all in one conflicting type. Decode any enabled pair of sets of $k$ cells. Either $`v_i`$ fails to contain $`d_i`$ or $`f(v_i)=1`$. This works even if the letters were unrelated. Therefore $P$ fires. It follows that the upper clip is exactly $`H'\land P`$ and the lower clip is the OR of $`H'`$ with the lower runs. The argument includes equality and $`p=1,n`$.

**Cost.** Both signs of a letter bit are positive ORs of raw slots. Where decoded values matter, all selected cells are live and single. Empty cells disable their tests and a collision already makes $P$ true. Parity and its complement have constant binary cost per addition given both input signs. Running an ordinary circuit in both signs costs at most two binary gates per binary gate, with a wire swap for each NOT. Linear inversion uses $`O(nkl)`$ gates on each side. Pay for every set pair on every conflict, at most $`m^2\binom{nk}{k}^2`$ choices, and binary aggregation. The alphabet, pair and triple tests, and the entire prefix threshold table with at most $`2N^2`$ gates cost a polynomial in $`m+n`$ for fixed $A,D$. Even separate copies of the two seed clips per type use at most $`2ms`$ gates. Charge the final NOT and two binary gates. This proves the first line with no suppressed factor depending on the total number of graph vertices or on a relation between $m$ and $n$.

**Joint sampling.** On each conflict use a distinct uniform vector, giving its linear images to one side and those of its translate by the ordered pair of data words to the other. A single fixed letter list gives a projection computing $f$ on every input. Each enabled pair on a conflict join recovers the two actual false words and the upper readouts are those words. The tests all fail. For an independent set of types, fix all data words temporarily. At most one incident copy of each uniform vector occurs, and translation preserves the product measure. Hence the selected letter lists are jointly independent with distributions independent of the data. After unconditioning, the selected raw words are independent because the data were drawn independently. This includes two types with a common neighbor.

My construction uses just a neighbor's message and one set of cells per ordered test. Its outer words on a path can be dependent. Fixing the data **outside** the chosen matching first leaves independent data inside with fixed projections. This is enough for the assigned claim. It does not establish the stronger unconditional distribution property of the parent's construction, which the preceding argument checks separately.

## Audit of the extraction

Put $`t=S_q(T)`$ and $`M=2^q-1`$. In any optimal DAG read the actual $`j\le q`$ NOT inputs as an integer $W$, first topological digit most significant. Each fixed cut

```math
[W\ge i]\qquad\text{or}\qquad [2W+T\ge 2i+1]
```

has positive cost at most $t$. Freezing the NOT outputs to complementary reference digits leaves at most $`t-j`$ gates jointly for all exposed tests and the output. The reverse sweep uses at most $j$ more. The first unequal digit has its true prefix. On a tie the initial value of the sweep decides. This works with arbitrary sharing, with zero inversions and with unattained reference words. A reference above the range gives zero. In particular $W$ is increasing and bounded by $M$.

If $`S_0(f)\le2(n+1)L_+(t+1)`$, the first term suffices. Otherwise the pinned greedy argument on maximal false words gives one distribution on which every positive cover of $f$ of size at most $t$ accepts with probability greater than $`1-1/(2L_+)`$. After $`2(n+1)L_+`$ successive rejections of at least the indicated fraction of survivors, fewer than $`2^n\exp(-(n+1))\lt1`$ remain. The conjunction would be exact, since every false word lies below a maximal one, and its price contradicts the strict assumption. This proves existence of the common distribution. Each fixed letter projection transfers the guarantee to covers of $g$ at that slot without an extra gate.

The marked placement puts the same sampled word on both endpoints of each marked edge. Its answer is zero, since each join rejects and its meet is smaller. Fixed drawings yield only constants and uncomplemented public bits. For any fresh edge isolated from occupied edges, put the same new word on both endpoints. Its diagonal gives $g$, any other touched edge has a zero opposite endpoint and contributes at most $g$, and untouched terms still vanish. The odd cut at the previous rank is therefore a positive cover of $g$. On a false input it passes exactly on a strict rise.

* A no word leaves $`L_-`$ successive insertions apart from **all** marks. Each may use any one slot marginal, even on an undesignated edge. At each fixed history a false rise exists. Thus every initial drawing has $`W\le M-L_-\lt L_+`$.
* For a fixed yes word choose the marked induced matching before sampling. Place only its $`L_+`$ words first. Independence on the matching bounds failure at each fixed history by $`1/(2L_+)`$. With probability at least one half all insertions raise the rank. Filling the remaining marks only increases the input.
* Take the even cut at $`L_+`$ and OR the parent's $`2(a+1)`$ independent repetitions. Every no word is rejected. The chance of missing some yes word is at most $`2^a2^{-2(a+1)}\lt1`$. After fixing successful draws the positive price is at most $`2(a+1)(t+1)`$. This gives the second term with the stated constants.

The strict rank gap is used exactly in the no case. The two interval bounds touch at equality. Reordering the NOTs or completely redesigning the circuit changes the candidate rank but leaves each argument valid. The separator uses restrictions of a circuit required to be correct on all raw words.

## Verification boundaries

* [The parent's Lean file](https://github.com/amcnamara/research-complexity/blob/4180d63c4517f0407a120f424783fc4fdde81c8e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-ballot/Ballot.lean) replays under the pinned toolchain. `highOverride` and `clips` use count and test hypotheses. `pairValue` assumes left inverses, `uniformTranslation` checks a product bijection, and `fresh` checks the cut implication given a diagonal and rank lower bound. `testRestriction` concerns a separate comparison. The six axiom reports use only subsets of `propext`, `Classical.choice` and `Quot.sound`.
* The [two relevant parent checks](https://github.com/amcnamara/research-complexity/blob/4180d63c4517f0407a120f424783fc4fdde81c8e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-ballot/examples.py) reproduce 90,112 clip evaluations with 44 enabled choices and 20 required overrides, plus 2,048 path draws, 1,024 endpoint pairs and 4,096 rejecting joins. These sample labels for fixed occupation patterns.
* [Rank.lean](Rank.lean) checks the comparison, monotonicity and integer gap for arbitrary transcript depth. [Edges.lean](Edges.lean) checks the marked placement and isolated insertion under explicit support conditions. [Tests and replay](tests.md) include exhaustive reduced cubes, a failure without isolation, repeated marks and a dependence control. The actual physical DAG accounting, existence of linear maps, distribution arguments, matching choices and separator construction remain hand arguments. There is no claim of a fully formalized size theorem.

Replay only the pertinent parent computations from the repository root.

```sh
set -eo pipefail
r=4180d63c4517f0407a120f424783fc4fdde81c8e
p=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-ballot
git show "$r:$p/Ballot.lean" | (cd lean && "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true -j 2 --stdin)
git show "$r:$p/examples.py" | python3 -B -c '
import sys
scope = {"__name__": "pinned"}
exec(compile(sys.stdin.read(), "examples.py", "exec"), scope)
scope["raw_check"]()
scope["coupling_check"]()'
```

## Dependencies and comparison

The proof above establishes the finite steps directly. The archived [raw extraction](https://github.com/amcnamara/research-complexity/blob/deb0411ca509979189a16bdc53f79a333640c507/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-raw-ballot/extraction.md#a-quantitative-implication-for-every-raw-circuit) at `deb0411ca509979189a16bdc53f79a333640c507` already supplies the packing and cut method. There, a slot uses the meet of $D$ independent false words. The [greedy argument](https://github.com/amcnamara/research-complexity/blob/deb0411ca509979189a16bdc53f79a333640c507/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-raw-ballot/laws.md#what-exact-hardness-buys) gives hardness for a single draw. The present labels preserve that single-draw guarantee on each projection while making conflict joins reject. No hardness of independent meets is assumed.

* Fathi, [Lemma 7, pp. 8–9](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8), uses the rank among attained transcripts and the same gate-saving sweep. [Proposition 11, p. 11](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=11) allows shared inputs but prices a sum of rank ranges. That sum over edges need not fit the induced matching budget. I inspected the indexed text of the version identified by the [document ledger](https://github.com/amcnamara/research-complexity/blob/9f5c64745ac45eeb9dc2031bb00307cb5daa2ed9/metrics/2026-12-25-circuits/documents.tsv#L30). Live Zenodo access failed.
* Cruz, [TR26-361, abstract, draft of 5 December 2026](https://eccc.weizmann.ac.il/report/2026/361/download/#page=1), extracts from the OR of at least $`2^q`$ disjoint copies. A single diagonal packing supplies at most $`r\le2^q-1`$. I inspected the indexed ECCC text. The live report link returned maintenance.
* Nunley, [v1, 19 December 2026, Section 11, p. 18](https://hexagonmath.org/pdf/2612.04373v1#page=18), uses one reference path to compute a cut in an adaptive model and charges successive independent copies. [Section 12, p. 19](https://hexagonmath.org/pdf/2612.04373v1#page=19) uses induced matchings to share verifier positions. Here two different packing guarantees yield a public separator with charged size.

These are comparisons with manuscripts, with no external theorem required for the verdict. I searched the shared programs, history, paper and full-text indexes for transcript cuts, positive covers, induced packings and disjoint copies. History and DOI vectors were stale. Academic coverage included S2AG CS v2 of 10 November 2026 with citing years from 2020, July Crossref links and arXiv metadata through 25 December, plus selected updates. Both Fathi DOI identifiers lacked resolved S2AG records. The Cruz title search missed the report locally. Indexed web records and primary texts supplemented these gaps. I could not verify complete citation coverage, later editions or review status. Priority remains open.

**Handback for extract.** The finite implication can be used with its explicit hypotheses. Applying it to any proposed family separately requires proving the seed and separator prices, packing geometry and absorption of the validation cost. Even the independent version still enumerates a binomial number of sets. No asymptotic substitution, improved general deletion budget or priority judgment is included.
