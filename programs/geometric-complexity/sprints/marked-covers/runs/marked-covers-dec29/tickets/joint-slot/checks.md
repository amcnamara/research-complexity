# Evidence and scope

**Candidate for the peripheral obligation.** The [theorem](proof.md) precommits a single based plat and a single initial exponent one from $K$ alone. For each $5\le k\le K$ the exact unmarked connected degree $k$ count for preferred $1/15$ surgery attains its initial value precisely at positive even increments divisible by $2\exp(A_k)$. All failures give strict increases. The diagram is deterministic, with $O(K^3)$ strands and $O(K^6+P)$ literal crossings. There is no randomized error, no marked coloring in the count and no claim about the geometry. The construction concerns comparisons to the initial exponent.

## Reproduction

Use Python 3.12 or later, the pinned Lean 4.19.0 and Node from the repository root.

```sh
set -eu
d=programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/joint-slot
python3 -B "$d/torus.py"
python3 -B "$d/caps.py"
python3 -B "$d/common.py"
python3 -B "$d/stress.py"
python3 -B "$d/replay.py"
(cd lean && "$HOME/.elan/bin/lean" "../$d/Joint.lean")
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

The scripts use [the one-slot reader](../one-slot/shared.py) and [path tracer](../one-slot/periphery.py), [the earlier short braid operations](../short-witness/blocks.py) and [joins](../short-witness/witness.py), [the moved pairs](../connected-period/examples.py) and [the signed tracer](../framed-period/replay.py). The sibling files are pinned at [the assigned revision](https://github.com/amcnamara/research-complexity/tree/dfabdeb70335d2ee19ddb76a19cef9f388fc77f9/programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets).

From the ticket directory, `from common import Family` and `from replay import Source` give the constructor `s = Source(Family(K))`. The signed indices in `s.before` specify the whole initial plat between adjacent caps. The zero-based slot position is `s.pos` and `s.edited(P)` copies the word with that single insertion. The compact integer arrays are for practical replay sizes. The asymptotic encoding in the proof allows the number of bits per index to grow with $K$.

## Numerical coverage

* [torus.py](torus.py) enumerates the torus tables per joining double transposition. It checks the slot on all nine tables at one such meridian. With the empty surrounding word it checks the complete joined diagrams at $P=0,30,60,90$ with zero, one and two ordinary copies. In particular the sign of the count change alternates. Choosing odd multiplicity is essential to the common direction of change here.
* [caps.py](caps.py) checks each required order through $K=12$ in every degree from its smallest support through twelve. The direct torus traces check the preferred longitude on each summand and the sum. The orbit check adds the star generators on the original support to the actual cap labels. This tests the seven-letter factorization needed to extend a moving four-cycle and swap to a new fixed letter of the meridian.
* [common.py](common.py) uses two rows and two independent choices, checking all four strings separately on both the involution and four-cycle types. It verifies distinct paired top colors and the shifted lower pairing.
* [stress.py](stress.py) checks both $V$ and $V^{-1}$ for all $120^2$ ordered choices of the cyclic meridian and the moving label in $S_5$, with a fixed intervening label. It compares each physical path to identity. It also builds one word with $312$ ports and three bits for $(r,j)=(3,2),(4,3),(7,6),(8,4),(9,3),(11,10)$. The length is $4662419$ before and $354275$ after adjacent inverse cancellation. For each row it tests $N=j$ and $N=j+r$ with different masks, verifying the normalized pair paths, preferred longitude and writhe on the moving plat.
* [replay.py](replay.py) fixes the full $K=7$ source before choosing a degree. The fifteen rows use $210$ bit pairs, $1332$ moving ports and a word of length $34523793$ before cancellation, $4921193$ afterwards. With all torus copies and the interaction, the source has $1380$ strands and $9844165$ crossings. Each edit replaces crossing $4921492$, counted from one. The following new tables are transitive and satisfy the preferred filling. The same top labels fail the initial lower cap test.

| Degree | Increment | Selected order | Residue | Bits set | Edited writhe |
|---|---|---|---|---|---|
| $5$ | $20$ | $3$ | $1$ | $0$ | $59$ |
| $5$ | $12$ | $5$ | $1$ | $210$ | $67$ |
| $6$ | $60$ | $4$ | $2$ | $1$ | $19$ |
| $7$ | $120$ | $7$ | $4$ | $1$ | $-41$ |
| $7$ | $420$ | $4$ | $2$ | $105$ | $-341$ |

For the same full diagram at degree five and increment thirty, the script verifies two tables that close on both sides. One fills only before the change and the other only afterwards. This is why an injection via the identical top tuple cannot justify the full comparison. The [parity formula](torus.md#exact-difference) gives the exact change in that case. The [orbit bound](proof.md#an-orbit-estimate-allowing-losses) covers the exponentially many choices in the other cases. The scripts never enumerate that full family.

## Formal coverage

[Joint.lean](Joint.lean) uses only `Std`. The theorem `strict` proves strict growth from a list of distinct tables, a list of new representatives whose relabelings cover them and the numerical bound on the old count. It allows collisions in the relabeling list. The theorem `afterToggle` proves the strict parity comparison for any odd number of ordinary copies, assuming the two-state recurrence. Each reports `[propext, Quot.sound]`.

The five closed calculations `involution`, `fourCycle`, `closes`, `count` and `commuting` report no axioms. They check both choices in both projections on the initial letters, closure of the sample torus table, the length of the interaction and its two resulting slot colors. A hand-expanded loop in the first Lean transcription omitted one repeated crossing and the slot equation failed. Defining both loops from the routed four crossings fixed it. The printed construction and Python word already had that crossing.

These checks leave the topological dictionary, signed normalization for the whole braid, cap generation, actual realization of all bit strings and asymptotic bounds in the written proof. [The earlier path identities](../one-slot/Paths.lean) separately verify the four-strand update and preferred correction under the stated pairing hypotheses. No independent review is claimed here.

## Earlier guarantees and priority

The [old degree-specific construction](../one-slot/proof.md) already gives a single slot with polynomial size, a paired-path proof and an injection of old orbits in the larger degrees. The [older linear family](../connected-period/short.md) controls prime support and has a simultaneous equality implication in smaller degrees. The changes here are to use one small support per order, connect it to extra letters by torus copies, couple a distinguished copy through the same site, and realize independent choices on the paired tuples to beat all possible losses. The exceptional longitude case has its own exact formula.

* [Kanev, v1, Main Lemma 2.1](https://arxiv.org/pdf/math/0509154v1#page=16) permits inverse-pair conjugation by the remaining entries. [Kuperberg and Samperton, v1, Lemma 4.6 and Theorem 4.7](https://arxiv.org/pdf/1907.05981v1#page=9), [journal version](https://doi.org/10.2140/agt.2021.21.1479), give much broader eventual control for a fixed simple group and class. The direct product of possibly different alternating groups in [rows.md](rows.md) only needs special tuples. The word acts on every bit string via the same two commutators per position, without using a separate product factor for each string.
* [Eisermann, v1, Corollary 2.6 and Theorem 3.1](https://arxiv.org/pdf/0707.3895v1#page=6) gives the connected sum and preferred longitude formulas. [Al Fran and Tuffley, v1, Theorem 2.1(2)](https://arxiv.org/pdf/1810.07853v1#page=4) supplies the peripheral presentation on each torus factor. The [archived cap table](https://github.com/amcnamara/research-complexity/blob/956d99050bf7caac34831782a8f2c2a006a9749d/branches/unmarked-icosahedral-fillings.md#L27-L39) already uses the two parity weights. The new local word cancels the contribution of one copy at a thirty-crossing increment while acting trivially on every cyclic input of that copy.
* [Clark, Saito and Vendramin, v4, Lemma 3.6](https://arxiv.org/pdf/1407.5803v4#page=10) gives a connected sum formula for a finite homogeneous quandle with an end-monochromatic summand. The exterior coloring total alone cannot detect the five-sheet change here, since the return of the colors is exact. The preferred longitude and restriction to connected filled actions are both part of the question.

**Priority remains open.** On 29 December 2026 I searched the program and history indexes semantically and lexically for joint slots, growing intervals of degrees, torus caps, support extensions and amplification of connected counts. I checked the primary passages above, searched publicly for twist periods, composite coloring and longitude formulas, and queried references and incoming citations under arXiv and journal identifiers where available. These include [Eisermann](https://doi.org/10.2140/pjm.2007.231.305), [Al Fran and Tuffley](https://doi.org/10.1142/S0218216519500354) and [Clark, Saito and Vendramin](https://doi.org/10.1142/S0218216516500243). Kanev was located by preprint. Local coverage was arXiv 316 with updates through 29 December, Crossref to arXiv from July 2026, and S2AG CS v2 from 10 November 2026 with CS-to-CS links since 2020. Many topology papers lack outgoing references there. OpenAlex supplied incoming links and Semantic Scholar refreshes encountered rate limits. I did not exhaust all journal differences or corrections. These coverage limits leave novelty separate from the proof.
