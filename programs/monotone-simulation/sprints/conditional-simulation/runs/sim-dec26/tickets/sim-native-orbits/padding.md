# Native padding and the first small branch

Use the [same model and cofactor interface](orbits.md) throughout. The next two observations explain what a putative compression would need. The qualitative obstruction below uses an established monotone clique bound in place of the sparse matching input to [the sharper count](support.md). All claims concern exact nonuniform size.

## Shifting a band without ignored coordinates

Write $`n=\binom v2`$, $`k=\lceil v/2\rceil`$ and $`v\ge3`$. Keep the original $v$ vertices. Add $c$ core vertices forming a clique and joined completely to the originals. Add $c$ spare vertices with no edges among them or to the originals. The $`c^2`$ links between core and spares are freely settable **constants**. At size $`V=v+2c`$ the native threshold is exactly $`c+k`$ in either parity. A clique meeting a spare has size at most $`c+1`$. A clique on the rest reaches the threshold exactly when the old graph contains a $k$-clique. Some larger old cliques can replace core vertices, so counts of witnesses need not be preserved.

Let $`N=\binom V2`$ and $`b=cv+\binom c2`$. To move the input interval starting at $a$ to the target interval starting at $w$, tie $`w-a-b`$ spare links high. The image has weight $`w+|X|-a`$. Two useful choices are as follows.

* For $`c=v`$ take $`w=\lfloor N/2\rfloor`$. Then $`w-b=\lfloor(3v^2-v)/4\rfloor\in[n,v^2]`$, so all $`1\le a\le n`$ work.
* For $`c=3v`$ one has $`3(b+n)\le N\le3(b+c^2)/2`$ by expansion. Every $`w\in[\lceil N/3\rceil,\lfloor2N/3\rfloor]`$ works for all the same $a$. Here $`V=7v`$.

All ties and relabellings are fixed before evaluation, with $`N=O(n)`$. The ordinary source hypothesis is eventual on **all** native lengths, hence supplies size $`N^A`$ at these lengths, with one exponent. It never supplies positive band correctness by itself.

Suppose a single positive circuit of size $s$ at that larger length agrees on $D$ consecutive layers starting at $w$. Use $`K=\lceil n/D\rceil`$ differently wired copies to partition the positive weights into intervals of length $D$, shortening the last. One implementation of the selector uses $`q=\lceil\log_2 K\rceil`$ NOTs. Tabulate all thresholds with at most $`2n^2`$ binary gates by the recurrence for at least $j$ ones among the first $i$ bits. OR the previous threshold with the AND of the current bit and the previous threshold at $`j-1`$, using constant boundary values.

Pad the ordered intervals to $`2^q`$ with empty intervals starting at $`n+1`$. Start a binary tree with the root active. At each depth OR over nodes the conjunction of activity and the threshold for the start of that node's right half. This is the unique active node's decision. Negate it once and use the two polarities with each node's activity to activate its children. By induction on depth the one active leaf on a positive weight is the correct interval. AND its flag into each corresponding answer, OR the terms and mask by the weight-one threshold for zero. Size is at most

```math
Ks+2n^2+4(2^q-1)+q+2K+1 .
```

There is no inversion at $`K=1`$. If $`s=N^{O(1)}`$ at one fixed degree and $`D\to\infty`$, this would save a diverging number of NOTs below $`\lceil\log_2 n\rceil`$. Neither hypothesis about a growing positive band is proved here.

## What if the recursion varies its signed sources?

Consider a root at $V$ vertices and $N$ bits, correct on $D$ consecutive central weights starting at $w$. Use [the cofactor steps](orbits.md#separation-on-labelled-inputs), charging one actual wire per required answer even if computed by a shared subgraph. Suppose the whole DAG has at most $`N^B`$ gates with $B$ fixed. Put $`d=\lfloor 2B\rfloor+1`$ and suppose $`D\ge d`$. At each depth below $d$ associate a signed source of size at most $`N^C`$ for fixed $C$, with a child for **each** distinct remaining negative coordinate of that source. Treat a positive leaf as a source with zero such coordinates.

Some node at depth $`j\lt d`$ has **fewer than $`V/8`$** such coordinates for all sufficiently large $V$. Otherwise there are at least $`(V/8)^d`$ ordered paths and at least $`(V/8)^d/d!`$ distinct deletion sets. These sets need distinct gates by (2) and the labelled separation in [the orbit proof](orbits.md). This exceeds $`N^B`$. This argument uses only the actual child requirement even if the source choices are adaptive and paths merge. Two interpretations of the source now diverge.

### Full residual source

Suppose this node's signed circuit computes $`F_V(X\setminus S)`$ everywhere, where $`|S|=j`$ and $`F_V`$ denotes native HC. Isolate the endpoints of $S$ and of the remaining negative coordinates. More than $`3V/4-2d`$ vertices remain. Put $`u=\lfloor(V/8)^{1/4}\rfloor`$. Retain $`u^4`$ of them as free graph vertices and $`\lceil V/2\rceil-u`$ more as a clique completely joined to those vertices. The required total is at most $`V/8+\lceil V/2\rceil`$. Isolate everything else. This realizes the $u$-clique function on $`u^4`$ vertices using positive wires alone, since every negative input became constant.

[Cavalar, Kumar and Rossman, v2, 5 August 2022, Theorem 3.23](https://arxiv.org/pdf/2012.03883v2) with $`\delta=1/12`$ gives a monotone size lower bound $`(u^4)^{\Omega(u)}`$ for this function. See also the [published article](https://doi.org/10.1007/s00453-022-01000-3). It exceeds $`N^C`$. This independently rules out a growing interval under the full-source rule. Its constant bound is weaker than (3) of the orbit proof.

### Source required only inside its band

Instead suppose the signed source agrees with its node wire $`G_S`$ on inputs disjoint from $S$ of weights in $`[w,w+D-1-j]`$. It may differ elsewhere. In the $`V=7v`$ construction put all endpoints of $S$ and all endpoints of the source's negative coordinates among the spares. There are at most $`2d+V/4\le3v`$ for large $v$. Every negative input is now fixed. The displayed padding maps any original interval of at most $`D-j`$ weights into the node's promised range.

On this image, clearing $S$ changes nothing. Filling $S$ adds $j$ edges only among spares, so the weight remains in the root interval. A clique using spares meets no original vertices and can include at most $`j+1\lt k`$ spares for large $v$. Thus both root evaluations still give the native bit on the original $v$ vertices. By (2) the node wire and hence the signed source agree with that bit. The restricted source is positive.

Consequently, a polynomial family of such recursions on central intervals of growing length would already contain **one local signed source per length** whose restrictions give positive circuits on every interval of length at most $`D-d+1`$ on the smaller native inputs. The cost per interval is at most $`N^C`$, with only the selector cost above to recover the full function. This is a necessary test for proposals relying on a restricted source class. The full-cube contradiction does not apply to these band-specific sources. An implementation using other auxiliary signals, omitting required children or never exposing these cofactor wires is outside the test.

## Replay and attribution

The [shared padding argument](https://github.com/amcnamara/research-complexity/blob/e93b986580eac9cc8016c5acef6bf0d7d4d42fa0/metrics/2026-12-25-circuits/central-bands.md) uses ignored inputs. The concurrent [LIMIT result](https://github.com/amcnamara/research-complexity/blob/8ae934dd6fc30795cd5a9b55945c6c917d483e9e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/layers.md) maps arbitrary small ordinary monotone sources to HC and even handles scattered weights. I read that publication after testing the direct threefold vertex padding. The sevenfold version here reserves the endpoints of erased and negative edges, controls both settings and uses only an increase by a constant factor in vertex count for native-to-native transfer. No priority claim for padding or coverage follows.

The invariant versus symmetric circuit distinction is classical. Compare [Anderson and Dawar, 2017, introduction and support theorem](https://doi.org/10.1007/s00224-016-9692-2). We impose no automorphism condition on gates. The [Koroth–Sarma comparison](support.md#evidence-and-prior-work) concerns depth and orientations. [Jukna and Lingas, 2022](https://doi.org/10.1016/j.jcss.2022.05.003) charge negated variables on terms in a formal DNF. Here the omitted labels refer to the entire signed DAG. [Kardeş v1, posted 30 November 2026, §5](https://arxiv.org/pdf/2612.00464v1#page=10) supplies the construction for fixed savings. No wider constant-degree simulation follows by varying its exponent. The [same-length lower team's comparison](https://github.com/amcnamara/research-complexity/blob/93befbf9a8b9a266f076c9021e3482284191a891/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native/panels.md) is separate evidence. This ticket changes neither side of that numerical comparison.

The December 26 search used the programs index, the flagged stale historical index with direct Git checks, semantic paper search and the local academic graph (S2AG CS November 10, arXiv through December 25, partial July Crossref links, all 2026). Terms included symmetric circuits, orbit stabilizers, sparse orientation, negated variables, negation width, pseudo-complements and edge deletion. I checked preprint and DOI citation routes for Anderson–Dawar, Koroth–Sarma and Kardeş. Kardeş had no resolved local S2AG links. I used the [December 25 source and citation ledger](https://github.com/amcnamara/research-complexity/blob/e93b986580eac9cc8016c5acef6bf0d7d4d42fa0/metrics/2026-12-25-circuits/README.md), arXiv v1 and primary sources above. The ECCC mirror for Kardeş was unavailable on this pass. Citation lag, limited editions and incomplete coverage leave priority open. No independent review of these deductions is claimed.

Run from the repository root.

```sh
ticket=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-orbits
python3 -B "$ticket/host.py"
python3 -B "$ticket/orbits.py"
for f in Host Cofactors
do
  (cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$ticket/$f.lean")
done
node graph/github_math.cjs "$ticket"/*.md
node --test graph/test_markdown_math.cjs
```

[Cofactors.lean](Cofactors.lean) uses the pinned Lean 4.19.0 standard library. `bounds`, `different` and `transport` report only `propext` and `Quot.sound`. The hypotheses of `different` include the two evaluations and insensitivity of the competing wire. The hypotheses of `transport` include endpoint correctness. [Host evidence](support.md) specifies the separate projection proof. The remaining quantitative arguments and circuit interpretation are by hand. [orbits.py](orbits.py) checks the finite cases in the [orbit comparison](orbits.md), all 10,648 input and offset pairs at $`v=3,4,5`$ for the threefold padding, and both offset bounds through 10,000 vertices. An initial test wrongly required the same number of witnesses after padding. The corrected test checks both directions of the decision and containment of original witnesses.
