# Verification and prior work

**Author candidate for the peripheral obligation.** The [main theorem](proof.md) gives a witness with at most $22k$ strands, $601000k^2$ initial crossings and exactly $P$ additional crossings, for each positive even $P$ missing a prime power of $2\exp(A_k)$ at $k\ge5$. The [fixed-source version](uniform.md) pays a larger polynomial to choose one initial diagram before seeing $P$. Both refer to exact connected cover classes over the base of the preferred $1/15$ surgery. There are no sampled labels, marked meridians, probabilities or errors.

The charge is literal. Including the name of each braid generator uses $O((k^2+P)\log k)$ bits in the first construction with fixed-width indices. The construction does not require printing a long power to determine the initial word. The bound permits any oriented knot plat, with no hyperbolicity or width promise on either knot. This is a structural obstruction to a common modulus. The [individual-edit example](../connected-period/short.md) shows why adaptive choices require a different analysis.

## Reproduction

Use Python 3.12 or later and the pinned Lean 4.19.0 from the repository root. The build puts the imported module in a temporary directory.

```sh
set -eu
d=programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/short-witness
python3 -B "$d/blocks.py"
python3 -B "$d/witness.py"
python3 -B "$d/orders.py"
python3 -B "$d/uniform.py"
python3 - <<'PY'
import os, subprocess, tempfile, pathlib
root=pathlib.Path('programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/short-witness').resolve()
prev=root.parent/'framed-period'
lean=pathlib.Path.home()/'.elan/bin/lean'
with tempfile.TemporaryDirectory() as tmp:
    subprocess.run([lean,'--root='+str(prev),'-o',tmp+'/Twist.olean',prev/'Twist.lean'],cwd='lean',check=True,stdout=subprocess.DEVNULL)
    subprocess.run([lean,root/'Lift.lean'],cwd='lean',check=True,env=dict(os.environ,LEAN_PATH=tmp))
PY
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

The scripts use the [parent cycle and cap formulas](https://github.com/amcnamara/research-complexity/blob/c05249b1694c4d8c51934f7ef33f448465113b83/programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/connected-period/examples.py) and through them the [literal signed crossing and framing tracer](https://github.com/amcnamara/research-complexity/blob/5cae07a3f4735a86010e7a9940f46101e6107f79/programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/framed-period/replay.py). The [group-law file](https://github.com/amcnamara/research-complexity/blob/5cae07a3f4735a86010e7a9940f46101e6107f79/programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/framed-period/Twist.lean) supplies the Lean operations and elementary identities.

## Coverage

* [Lift.lean](Lift.lean) takes the group laws and defines double block exchange by the two successive conjugations. `loop_effect` computes the action when the products commute. `track` proves the value of an arbitrary signed word on the head and each indexed block. `restored` proves exact auxiliary restoration for a commutator of any two words, with no disjointness assumption on their indices. All three `#print axioms` reports are `[propext, Quot.sound]`. The expansion of a block exchange into adjacent braid letters, the permutation choices, topology and estimates are outside this formalization. The [parent Lean comparison](../connected-period/Connected.lean) separately handles strict growth from a transitive action separating a fiber of a surjection.
* [blocks.py](blocks.py) checks the two simultaneous label trajectories, the auxiliary blocks after their preparation and restoration, the final cap pairing and its shift, and the raw crossing budget. It also cancels consecutive inverse letters to reduce the size of the replays. During development an order-four test caught an extra inversion in the first-coordinate reset. The first two leading pairs after the local undo both start with $z$, as in the [lemma](routing.md). Involution-only tests cannot detect that distinction.
* [orders.py](orders.py) sets $P=2\exp(A_k)/p$ to omit just the top power at a prime $p$. It replays every such case for $5\le k\le13$, handling the exceptional degree-five power of two directly on the six-plat. It also tests the selected maximal orders $16,25,27,32$ whenever present in degrees $18,25,27,34$. In all there are $46$ two-coordinate checks, plus the six-plat where the $225$ pairs at fixed first meridian give zero then eight filled tables. The parent formula accounts for all meridians and sheet relabeling. The large runs use $P\bmod 2r$ on the moving pair. For example at $k=34,r=32$ and $P=144403552893600$ the surrounding word has $4947269$ raw letters and $182233$ after cancellation. The enormous edit itself was not expanded.
* [witness.py](witness.py) expands the actual edited diagrams in the table below. It builds the reflected braid by reversing port order and crossing signs. It reverses and inverts the corresponding geometric tuple. For each case it checks exact equality outside the one insertion, the old connected action on both diagrams, the additional connected action on the new diagram, and failure of its cap equations on the old one. The tracer computes travel signs from the actual plat and tests the preferred longitude with local and global writhe corrections. The table uses the reduced surrounding words.

| Degree | Order | Increment | Mirror increment | Old crossings | New crossings |
|---|---|---|---|---|---|
| $5$ | $3$ | $20$ | $20$ | $14756$ | $14776$ |
| $6$ | $4$ | $60$ | $4$ | $33308$ | $33368$ |
| $7$ | $7$ | $120$ | $8$ | $54240$ | $54360$ |
| $9$ | $9$ | $840$ | $48$ | $89160$ | $90000$ |
| $10$ | $8$ | $2520$ | $8$ | $84304$ | $86824$ |
| $11$ | $11$ | $5040$ | $24$ | $101656$ | $106696$ |

[uniform.py](uniform.py) tests the [larger single-source construction](uniform.md#replay). The sampled actions are witnesses. Strictness for **all** unmarked classes uses the proof's injection and separation, independently of deck orders. For a test of that counting step with stabilizers of sizes $1$ and $60$ on the same base, see [the parent's adverse cases](../connected-period/checks.md#adverse-cases).

## Attribution and remaining scope

The parent [exact theorem](../connected-period/proof.md) and [size question](../connected-period/checks.md#scope-and-remaining-size-question) already supply the moved pairs, mirror shortening, torus caps and orbit comparison. The change here is to replace eventual transitivity by a quadratic word for the particular two cap tests and a linear number of ports. The construction can choose the tuples. It gives no diameter bound for arbitrary generating tuples. Whether a single precommitted slot on one polynomial-size diagram can detect every failing $P$ by a direct increment remains a distinct question.

* [Kanev, v1, Main Lemma 2.1, p. 16](https://arxiv.org/pdf/math/0509154v1#page=16) permits conjugating an adjacent inverse pair by the group generated by the remaining entries, leaving those entries fixed. This is the first use of (2) in the braid lemma. The second use has product $(1,y)\ne1$ on the selected pair in the product group. Commutators restore the auxiliaries while changing the first coordinate there. The proof prices the words giving those conjugators.
* [Kuperberg and Samperton, v1, Lemma 4.6 and Theorem 4.7](https://arxiv.org/pdf/1907.05981v1#page=9), also [Algebraic & Geometric Topology 21](https://doi.org/10.2140/agt.2021.21.1479), obtain much broader orbit control for sufficiently many ports at fixed group. Their product-group argument explains why pairs of tuples are natural. [Samperton, v3, Theorem 1.1(2)](https://arxiv.org/pdf/1709.03182v3#page=2) classifies the orbits for generating classes and sufficiently large branch counts. [Roberts and Venkatesh, v1, Lemma 4.1 and Theorem 5.1](https://arxiv.org/pdf/1401.7379v1#page=9) likewise use sufficiently large multiplicities. Those statements do not supply both a polynomial port count and a polynomial word length in the growing sheet degree here.
* In the archive, [AK-ACTION](https://github.com/amcnamara/research-complexity/blob/f5353d93951fae1d9d315486e8a8756229db4ab5/branches/alexander-trivial-gate-compiler.md#L5-L19) uses a moved orbit at fixed group and [the longitude construction](https://github.com/amcnamara/research-complexity/blob/956d99050bf7caac34831782a8f2c2a006a9749d/branches/longitude-phase-gates.md#L25-L35) uses phase control. The present argument permits an unknown longitude that cancels against its shortened reversed mirror.

**Priority is open.** On 29 December 2026 I searched the program and history indexes semantically and lexically for paired braid actions, Hurwitz moves and orbit length, balanced conjugacy tuples, Schur invariants, and twist periods. Public searches included effective Conway–Parker bounds, inverse pairs and Harbater–Mumford representatives. I checked the primary statements above and looked up references and citations in the local scholar graph under preprint and journal identifiers where available. Local coverage includes arXiv 316 with updates through 29 December 2026, Crossref to arXiv from July 2026, and S2AG CS v2 from 10 November 2026 with CS-to-CS links from 2020. Much of the topology literature lies outside that citation subset. OpenAlex supplied incoming links only and the shared Semantic Scholar queue encountered rate limits. Kanev's record was located as a preprint. I did not verify all journal versions against the cited preprint passages or exhaust later corrections.
