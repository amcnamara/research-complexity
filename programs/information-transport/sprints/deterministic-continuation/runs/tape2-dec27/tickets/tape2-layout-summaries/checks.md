# Verification and comparisons

## Local tests

The word counts are for bit arrays. None of these tests provides an MCSP verdict or charges arbitrary synthetic layouts to a machine.

| File | What was checked |
|---|---|
| [packets.py](packets.py) | In a four-cell row, all pairs of nonempty two-bit block sets, both shifts and every two-row binary measurement matrix give 115,200 cases. The 441,073 nonempty refined products were rectangular. For the two opposite-half pairings there were 6,144 ordered mixed pairs with distinct donors and 2,038 tight nontrivial square bounds. Dropping the seam information spoiled rectangularity in 5,220 cases. Dropping packet partial sums spoiled it in 12,483 cases. A further 3,000 seeded tests include multiple rows, partial last groups, zero constraints and overlapping supports of equations. There were 259,446 more refined products. Exact rational arithmetic checks the slack in (3) of [the sampling proof](cover.md#sampling-against-these-tests). |
| [controls.py](controls.py) | For 4,096 two-query trees on four cells the count of designated matching targets equaled the number of occupied leaves. There were 5,504 off-list compatibility checks. Sixty cases tested the ordered-pair calculation for a random matrix. A dense two-output example on sixteen cells gave 12,288 swaps retaining an extra pin and both labels. The two-packet membership test checked all 1,048,576 subset and input combinations on four bits. In 401,408 of them every local projection existed but the assembled word was absent. |
| [rank.py](rank.py) | On lists of sizes one through five on four bits and four partitions, 27,536 protocols had 251,652 leaves. The transcript was prefix-free and correct on all 440,576 inputs. The stated length bound was attained by 3,504 protocols. |

## Formal coverage

[formal.py](formal.py) checks that the dependency checker is byte-identical to the [draw revision](https://github.com/amcnamara/research-complexity/blob/1fd12d08a5391b3990724462c6104ef0079415a4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-draw/formal.py) and reuses it with this directory as the source. It checks Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b` and each checkout in the local manifest. Lean 4.19.0, trust zero and warnings as errors passed on all six new lemmas.

* [Packets.lean](Packets.lean) proves that left/right replacement preserves arbitrary local tests with the stated region and seam condition, the injection of ordered hit pairs, the sum over a union of bounded tests, and correctness of a packet membership test from valid local names. `preserve` and `listProtocol` use `propext` and `Quot.sound`. `square` and `testSize` additionally use `Classical.choice`.
* [Rank.lean](Rank.lean) proves the telescoping product inequality and the bit bound from the rank and remaining-size hypotheses. Both lemmas report `propext`, `Classical.choice` and `Quot.sound`.

I checked the pinned parent bytes and reran its three suites and eight Lean lemmas, including [simultaneous choice from columns](https://github.com/amcnamara/research-complexity/blob/1fd12d08a5391b3990724462c6104ef0079415a4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-draw/Sampling.lean). I also reran [piece selection](https://github.com/amcnamara/research-complexity/blob/1fd12d08a5391b3990724462c6104ef0079415a4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-pool/pieces.py) on 262,938 prefix cases and the separate [interval lemmas](https://github.com/amcnamara/research-complexity/blob/46519fb13419f5ab9ae49c0b35bc353bf615cdfa/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-check-intervals/Visits.lean). These are dependency checks. The tape interpretation of local constraints, reachability, coarse circuit synthesis, asymptotic inequalities, simultaneous choice of tests and the general probability bounds remain hand arguments. There is no independent verdict here.

```sh
r=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27
d=$r/tickets/tape2-layout-summaries
a=$r/tickets/tape2-layout-draw
b=$r/tickets/tape2-layout-pool
w=$r/tickets/tape2-layout-witness
for name in packets controls rank formal; do python3 -B "$d/$name.py" || exit 1; done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs

git diff --exit-code 1fd12d08a5391b3990724462c6104ef0079415a4 -- "$a" "$b" "$w" || exit 1
for name in pairs overlap prices formal; do python3 -B "$a/$name.py" || exit 1; done
python3 -B "$b/pieces.py"
git show "46519fb13419f5ab9ae49c0b35bc353bf615cdfa:$r/tickets/tape2-check-intervals/Visits.lean" |
  (cd lean && "$HOME/.elan/bin/lean" --trust=0 -j2 -DwarningAsError=true --stdin)
```

## Prior work and scope

The direct predecessor [prices partial sums per shifted block](https://github.com/amcnamara/research-complexity/blob/1fd12d08a5391b3990724462c6104ef0079415a4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-pool/limits.md#summaries-that-preserve-the-product-argument) for $`b\le Q/2^{24}`$ and allows protocol transcripts. The [draw comparison](https://github.com/amcnamara/research-complexity/blob/1fd12d08a5391b3990724462c6104ef0079415a4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-draw/result.md) uses $H$ extra fair bits and addresses pins and menus. The [earlier local history](https://github.com/amcnamara/research-complexity/blob/1fd12d08a5391b3990724462c6104ef0079415a4/metrics/information-dec20b/j20-coins-wide-residues.md#conditioning-on-the-transcript) also conditions on transcript rectangles, there for simulation of correlated counts. Here the circuit selecting a positive word can work on larger groups of **halves** than the blocks used to pay for tape visits. This separation retains the donor injection. A single partition description can then be counted together with all of its possible classes. [The parent comparison](https://github.com/amcnamara/research-complexity/blob/1fd12d08a5391b3990724462c6104ef0079415a4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-draw/checks.md#closest-comparisons-and-priority) traces local replacement to Hennie and finite sampling to established methods including [Lipton and Young, Theorem 2](https://arxiv.org/pdf/cs/0205035v1#page=3).

[Zhiqiang Zhang and Yaoyun Shi, Section 1](https://arxiv.org/pdf/1004.0436v1#page=2) describe parity queries and their relation to communication on XOR inputs. [Mande, Sanyal and Sherif, Definition 2.5](https://arxiv.org/pdf/2105.01963v3#page=9) describe the nonadaptive representation. Here queries define a promise for the later configuration. Neither evaluating a query nor selecting that point becomes a free machine transition. [Shengyu Zhang's later bound](https://arxiv.org/abs/2611.03452) is about parity decision tree depth from degree and spectral data. Our result requires no such assumption.

[Roughgarden, Lemma 4.1](https://arxiv.org/pdf/1509.06257v1#page=65) states the deterministic two-party transcript rectangle property. The simple local proof in [the protocol argument](packets.md#a-protocol-version) covers the required public transcript with many participants. The distinct-pair count of (4) in [the schedule proof](controls.md#other-conditional-laws) is the classical [Carter and Wegman collision calculation](https://doi.org/10.1016/0022-0000%2879%2990044-8). The positive rank uses the standard [Elias integer code](https://doi.org/10.1109/TIT.1975.1055349) with a separate absent-value flag. The estimates used here are derived in the evidence. No new general coding, communication or sampling lemma is claimed as a priority result.

I searched the program, history, paper and pinned Lean indexes for linear measurements, transcript rectangles, splicing, parity decision trees and finite cardinalities. The local historical index reported staleness. The S2AG CS v2 snapshot dated 2026-11-10 starts citing years in 2020, with Crossref mapping through July and arXiv through December 25. It reported respectively 18, 4, 39, 34, 483 and 243 citing records for the Zhang–Shi, Mande–Sanyal–Sherif, Roughgarden, Lipton–Young, Carter–Wegman and Elias items. The second item returned 51 outgoing S2AG references and the other five returned none.

Following that list to [Kannan, Mossel and Yaroslavtsev, Definition 1.1](https://arxiv.org/pdf/1611.01879v2#page=3), their sketch supplies information for reconstructing a function under a specified error model. Here the linear value only restricts which alternative executions must present the same representation. There is no claim that the decision is a function of the sketch, or that arbitrary tape preparation can be reduced to a linear sketch. Citation coverage is partial. Priority of the tape comparison remains open.
