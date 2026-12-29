# One forced bit reaches the semantic query ceiling

**Candidate for lift.** At locality $K=3$, deciding the first bit of the other endpoints costs $`\Theta(m\log m)`$ single-coordinate probes in deterministic exact worst-case depth, both adaptively and nonadaptively. This holds on the full [promise](../../../../../../CONTROL.md) and already on one path from the known source with all other vertices isolated. Each probe names one map, any $m$-bit vertex and one output position. There is no printed access, randomness or instance-dependent advice. Computation is free. The lower bound holds against any completion on mixed instances.

The [family](family.md) has $m=6n+4$ and one hidden chain of active rows. For fixed lists, $`n\lceil\log_2(n-1)\rceil`$ probes are necessary even on chains of length one or two. For adaptive trees take $`n=4^k`$, $k\ge 11$. For **every** tree of depth at most $`n\log_2(n)/16`$ there are two legal chains with the same replies along the chosen branch and opposite endpoint bits. The [adaptive argument](adaptive.md) includes padding to every sufficiently large length and a matching fixed-list upper bound on the full promise at each fixed $K\ge3$. The lower bound therefore applies also at the earlier locality six.

## The failure of the public gate order

I had worked on [bit-access](../bit-access/access.md) at `17772ebda14ba30a4e0bccdc0f7b4d987c61187a`, including the hidden parents, the universal-set ceiling and the difficulty of preserving a transcript with unknown evaluation order. Before comparisons at 03:23 UTC on 29 December 2026 I predicted a fixed-list separation by choosing matching columns after probes. For adaptive trees I expected the order to matter and proposed testing a hidden path against masks in both directions.

That distinction is real. In the [earlier pair family](../bit-access/access.md#family-and-two-presentations), put $`n=2^h`$ with $h\ge2$ and use $r\ge1$ pair gates. Its fixed-list bit depth is exactly $rh$ for **every** $r$. The previously described $h$ code masks per pair suffice. If a list has fewer than $rh$ probes, some pair gate has fewer than $h$ tests of its value. In each final group choose two distinct positions with identical data columns over those tests. Choose the same copy wiring for both instances, keeping both values available up to the preceding layer. Give the selected group-zero copies equal values and the selected group-one copies opposite values. All pairs can use the chosen group-zero positions. Change just the under-tested pair to the group-one positions. Its masked XORs are still zero. All other gate functions are unchanged, including downstream parity gates evaluated on the supplied probe data. The required parity flips.

For $r=n$ the old adaptive upper bound is linear because one test per gate in the public order suffices. In the new family even the outer coordinate layout and path length are public. Which rows supply the chain dependencies is hidden. A new successor can agree with an inactive row on all prior probes by using a spare index with the same data column as its parent. Its predecessor compares two clock positions with equal columns on past tests. It never names a child. A census of small data classes lets us select a row which can **also** serve as a parent after the next batch. This is the step a fixed-list collision alone would miss. The two masks need no consistency with computations or even with each other.

## Same witness, different observations

These costs refer to the hidden chain family at $`n=4^k`$ with the stated public layout. Each row of the table uses only the indicated observation.

| Observation per query | Adaptive depth | Fixed-list depth |
|---|---:|---:|
| Both maps at one vertex | $`\Theta(\log m)`$ | $`\Theta(\log m)`$ |
| One map bit at one vertex | $`\Theta(m\log m)`$ | $`\Theta(m\log m)`$ |
| One printed bit in the essential-name format | $n$ | $n$ |

A whole reply costs at most $2m$ single-bit probes by direct simulation, giving the first lower bound from the second. The same masks in the [ceiling proof](adaptive.md#length-and-ceiling) work for every output simultaneously. Returning only one entire map changes these bounds by at most a factor of two.

In the [binary format](family.md#maps) every inactive predecessor data row has arity one. Every active one has arity three. Its own bit and the two distinct clock bits are all essential, since the printed function is defined on every vertex. Thus the high bit of each of the $n$ two-bit arities is the activity indicator. Their XOR is the required colour. For necessity, follow the empty-chain transcript. In fewer than $n$ printed probes some data index has neither its successor nor its predecessor record touched. Activate just that row at time three with auxiliary time one and any different spare. Only those two records can change. The answer flips. This comparison is specific to the family and canonical representation.

The full encoding charges $`N=2\ell+1+2m(2+3w+8)=\Theta(m\log m)`$ with $`w=\lceil\log_2 m\rceil`$ and $`\ell=\lfloor\log_2 m\rfloor+1`$. Even the optimal semantic depth is linear in $N$. A transfer excluding polynomial time would need, for instance, to turn any polynomial-time separator into a tree of depth $`o(m\log m)`$ on this witness. An argument using only correctness and cheap printed inspection on the family would already fail the arity test. The unrestricted cost of processing the description remains open. There is no time or complexity-class lower bound here.

## Closest comparisons and coverage

* [Liao, Sotiraki and Zampetakis, v1, 8 December 2026, Theorem 3.11 and Lemma 3.12](https://arxiv.org/pdf/2612.13413v1#page=11) concern exact search at constant locality. The clock check uses their fixed-point guard. The proof here derives every mutual edge directly. It does not assume a promise-preserving completeness reduction.
* [Bshouty and Costa, v1, 21 June 2017, Section 2.1, Lemma 2](https://arxiv.org/pdf/1706.06934v1#page=6) give the folklore universal-set argument. Compare [ALT](https://doi.org/10.1007/978-3-319-46379-7_8) and [TCS](https://doi.org/10.1016/j.tcs.2017.12.032). A lower bound for identifying every row does not imply one for deciding just the colour. The two legal completions supply that additional conclusion.
* [Göös et al., v3, 22 July 2024, Definition 4](https://arxiv.org/pdf/2205.02168v3#page=13) price production of target bits by trees on a source input. Here the two maps are already supplied and the requested bit belongs to an endpoint. No decoding lower bound is used.

**Priority unresolved.** I used the [earlier citation and edition checks](../bit-access/decision.md#which-older-statements-apply) at `17772ebda14ba30a4e0bccdc0f7b4d987c61187a`, including both directions for the preprint and publication identifiers. The 10 November 2026 S2AG computer science slice misses the December preprint and the TCS lookup. It retained no references for the junta preprint or ALT lookup. The July Crossref links and arXiv release 316 with updates through 25 December do not close those gaps. The locators above refer to the linked preprints. Additional program and paper index, academic title and external searches on 29 December used pointer bits, adaptive pointer chasing, list ranking, hidden order and locality in End-of-Line. I found no matching forced-colour theorem in the material checked. This is an author result awaiting independent review.

## Verification and replay

* [Adaptive.lean](Adaptive.lean) proves `HiddenRows.sharp` for every $k\ge11$, including the integer inequalities. A stronger query supplies independent masks and gets two bits. The predicate `survives` preserves all earlier replies after each adaptation.
* [Graph.lean](Graph.lean) uses that same `reply` for the actual data maps. `edgeIff` ranges over arbitrary states. `unique` and `colour` identify the answer and its parity. `oneBit` and `collision` apply the adversary to the raw bit tree. `opposite` gives opposite colours with equal tree output.
* [Locality.lean](Locality.lean) proves `HiddenRows.finiteOpposite`. Both completions preserve the finite blocks, every output depends on at most three in-range wires, the zero source satisfies all three conditions, and each graph has exactly one qualifying vertex. Their last parity coordinates differ, yet the given tree has equal output. `HiddenRows.transcript` also allows a different stopping time on each branch and gives equality of the entire list of addresses and replies together with the leaf value. This proves indistinguishability at every prefix of the chosen branch. The predicate `fits` uses zero extension of two blocks of length $2n+2$ and two of length $n$. Block indices start at zero, seed code $n$ reads clock index one, and the chain list stores the most recent entry first. The tree even permits arbitrary extensions of probe strings.
* Lean 4.19.0 passed with trust zero and warnings as errors. The printed axiom lists use only `propext`, `Classical.choice` and `Quot.sound`. The identification of the four finite blocks with the physical layout putting the last parity bit first, binary accounting, the fixed-list refinements, asymptotic estimates, padding, ceiling and cross-model comparisons are hand arguments.
* [family.py](family.py) checks all 1,873 chains for $n=4$. It first enumerates 1,048,576 clock and check inputs, then 4,794,880 data and parity cases over the surviving clocks and all chains. For one switch at $n=5$ it checks all clock and data masks in both directions. In each direction 65,536 masks satisfy the matching condition and all preserve the reply. Another 32,768 masks actually distinguish the switch. These finite controls do not establish the asymptotic bound.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-semantic-depth
python3 -B "$d/family.py"
node graph/github_math.cjs "$d/family.md" "$d/adaptive.md" "$d/decision.md"
node --test graph/test_markdown_math.cjs
python3 - "$d" <<'PY'
import os, pathlib, subprocess, sys, tempfile
root = pathlib.Path(sys.argv[1]).resolve()
lean = pathlib.Path.home() / ".elan/bin/lean"
libs = (pathlib.Path.cwd().parent / "math/.lake/packages").glob("*/.lake/build/lib/lean")
with tempfile.TemporaryDirectory() as tmp:
    env = dict(os.environ, LEAN_PATH=os.pathsep.join([tmp, *map(str, libs)]))
    for name in ("Adaptive", "Graph", "Locality"):
        out = [] if name == "Locality" else ["-o", f"{tmp}/{name}.olean"]
        subprocess.run([lean, "--trust=0", "-DwarningAsError=true", f"--root={root}",
                        *out, root / f"{name}.lean"], cwd="lean", env=env, check=True)
PY
```

**Next decision.** The proof closes the logarithmic gap and warrants early return. A distinct question is whether the same depth is forced at locality two. The successor threshold and the predecessor comparison each currently use a third input, as do clock and parity checks. Splitting these functions would require pricing probes of every new helper bit and checking the entire mutual-edge relation again. Independent review should first try to distinguish the two completions through arbitrary predecessor inputs or a heavily tested choice of the next parent.
