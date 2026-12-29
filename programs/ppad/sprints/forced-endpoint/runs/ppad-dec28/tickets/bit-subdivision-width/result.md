# Exact projected subdivisions require at least five halves of the old width to leading order

**No** to $`(2+o(1))m`$ under the [two-copy print conventions](../bit-two-map-copies/result.md) at `4d2e694bf4e6138bec5ed0b127c59a4cf38a30c5`. This is a candidate obstruction for [structure](../../../../../../OBLIGATIONS.md). For locality two, a fixed projection producing exact directed subdivisions plus isolates, preserving zero and embedded colours and giving either prescribed pair of crossing counts, needs

```math
      n\ge\frac52m-O(m/\log m),\qquad
      N\ge 10m\log_2m-O(m).
```

The first bound counts bits in a vertex. The second counts both maps, both names in every row, and tables and arities. The input length is $`L=4m\log_2m+O(m)`$. This rules out the proposed width even with unlimited stretch and unlimited reuse of old literals, including complemented literals. It assumes the positions, layout and width are fixed before seeing the input bits.

## Where the extra width comes from

[The proof](proof.md) uses only acyclic graphs of paths of at most two edges, with all endpoints blue. The total number of crossings has to be common across these inputs. The embedded colours alone force that total to be at least $`2^{m-1}`$. With just one old edge the successor therefore needs at least that many distinct heads, even when the old maps are constant and their names are freely chosen.

When uses are optional, two variable name digits in different old rows can control the presence of a detached blue–red–blue path. Omitting both digits from the new successor forces them to share a predecessor record. Otherwise a legal change of predecessor records preserves an entire segment from zero that already uses every crossing. The number of pairs each record can hold forces almost all free digits into successor names.

The [address lemma](names.md) then puts a quantitative cost on carrying those digits. In $M$ fields of width $w$ using $D$ different free digits, one assignment yields at most

```math
                    M-D/w+8\cdot2^w/w+w
```

distinct addresses. The proof covers repeated and complemented digits even within a field. For $`n=O(m)`$ the successor has $`M=2n`$ and $`D/w\ge4m-O(m/\log m)`$. At least $`m-1`$ distinct inputs are still needed for its image. This forces the extra $`m/2`$ vertex bits. More generally $`Jn\ge(2K+1)m-O_{K,J}(m/\log m)`$ for fixed old locality $`K\ge2`$ and new locality $`J\ge1`$ under the same graph conditions.

## Two tests of the storage explanation

Both tests have zero imbalance. Both attain either prescribed count with a matching, at locality two, with **exactly** one use of each old name position per direction and one use of each old table or arity position overall.

| Old family | New vertex bits | Stretch |
|---|---|---|
| [Dense two-cycles and one source edge](dense.md) with payload involutions | $`2m+39`$ or $`2m+44`$ for two names and four truth bits per row | At most five |
| [One fixed blue edge](singleton.md) with arbitrary legal names | $`(5/2+o(1))m`$ | $`\Theta(2^m)`$ |

The dense example keeps every old bit on its embedded words. The clock adds constant width before accommodating unused copies. Fixed extra metadata can be packed in $`O(m/\log m)`$ more rows. In the single-edge case, matching requires at least $`2T-1`$ steps for $T$ crossings. A [rotating register and two exposed blocks](port.md) realize the whole path, including the reverse tests on intermediate states. The bank of copies of the mask signal allows many different names to do the same physical work. Every dummy output is forced at both ends. On this restricted family and **with compulsory uses**, the coefficient $`5/2`$ is sharp. When uses are optional there, the fixed graph alone takes only $`m+o(m)`$ bits by this construction.

These examples answer different questions about the width cost. There is no multiplicative charge of the maximum stretch for every old edge. The general obstruction concerns the simultaneous placement of all the old literals and the range a local map can have under one assignment. The signed crossing contribution of each replacement path is always the difference of its endpoint colours, by telescoping. That identity does not impose this layout, stretch or copy cost on a separator. The entire lower-bound family even admits the constant blue answer.

## Prediction, sources and limits

I wrote the earlier padding, two-input implementation, exact subdivision, single-copy obstruction and two-copy construction. I had also seen the comparison with ordered input gates. Before further comparisons I predicted that the proposed width would fail by concentrating the names on the one-edge family. I first expected to need one occurrence per direction. Repeated or interleaved digits seemed capable of defeating simultaneous choices. Grouping by the maximum number of unassigned digits and using the two-position control removed this restriction. The sharpness test started with a print having only loops. The single-path comparison required a different construction.

- The [earlier argument](../bit-linear-subdivision/bounds.md) at `dd920eac518286780f7b67a218f8b4541a422786` forced almost all old positions into both maps at linear width. It gave the leading lower bound two by counting positions alone. The present comparison permits two different columns, maps and digit levels in one test. With a common successor it needs no common terminal assumption.
- [Chvátal, 1979, pp. 233–234](https://people.stfx.ca/tjsmith/lec/W25CSCI435/Chv79.pdf#page=2) is the greedy set-cover comparison. The new use here requires consistent partial assignments across overlapping fields and an additive cost bound per stage. [Liao, Sotiraki and Zampetakis, v1, Definition 3.7 and Theorem 3.11](https://arxiv.org/pdf/2612.13413v1#page=10) treat exact search at fixed locality. [Lee, v1.0.0, Lemmas 3.1, 3.3 and 3.4, pp. 9–10](https://zenodo.org/records/25293698/files/Main.pdf#page=9) supplies the two-input guard, conjugation and shifted evaluation ideas used in the earlier implementations. I used locally indexed primary pages for Lee. These statements do not supply the width obstruction.
- After designing the rotating comparison I found [Enciso and Just, v1, Theorem 1 and Section 1](https://arxiv.org/pdf/0711.2799v1#page=3). A small controller on a circular tape for a long orbit is prior work. They obtain periods of at least $`c^n`$ for fixed $`1\lt c\lt2`$ at some sufficiently large $n$ in a cooperative network with bounded input and output degrees. Here we allow unbounded use of a vertex bit and impose two-way validity on every mutual pair, an exact open path, prescribed crossings and literal counts. I also checked the [2011 journal listing and author abstract](https://people.ohio.edu/just/longpubl.html) for Just and Enciso, *Exponentially long orbits in Boolean networks with exclusively positive interactions*. I could not verify the full journal version or identify the two proofs as the same.

I searched program, historical, semantic, academic and current public sources for address projections, hitting sets, exact local endpoints and rotating Boolean networks. The academic graph reported S2AG CS v2 dated 2026-11-10 with citing years from 2020, arXiv 316 through 2026-12-25 and Crossref to arXiv from 2026-07. I checked both citation directions under the Chvátal DOI, Lee concept and version DOIs, the two arXiv identifiers and their DOIs, and the indexed 2011 title. There were incoming leads for Chvátal, sparse or missing links for the others and no useful reference lists there. The historical graph reported staleness. Edition and citation coverage are incomplete. Priority remains open.

## Verification and replay

[Hit.lean](Hit.lean) and [Fields.lean](Fields.lean) prove the full finite address bound, including simultaneous assignment for the actual literal format. [Capacity.lean](Capacity.lean) checks the pair count, its numerical consequence, the edge injection and the combination of budgets. The pinned [Segments.lean](../bit-linear-subdivision/Segments.lean) covers the segment operation. [Clock.lean](Clock.lean) and [Tape.lean](Tape.lean) check local identities and the inverse operation on a whole rotating register. The five new files report at most `propext`, `Classical.choice` and `Quot.sound` on Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The graph controls, projection interpretation, asymptotics and controller assembly remain hand arguments.

[hitting.py](hitting.py) and [control.py](control.py) check finite projections and the old comparison graphs. [dense.py](dense.py) prints both dense families and checks their complete incidences after forced zeros. [tape.py](tape.py) and [packing.py](packing.py) test controller transitions, colour scheduling, mask reads and packed records separately. No complete print of the large single-path compiler is enumerated. There is no independent review claim.

```sh
set -e
d="$PWD/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-subdivision-width"
node graph/github_math.cjs "$d"/*.md
for f in "$d"/*.py
do
    python3 -B "$f"
done
python3 - "$d" <<'PY'
import os, pathlib, subprocess, sys, tempfile
d = pathlib.Path(sys.argv[1]).resolve()
lib = pathlib.Path('../math/.lake/packages').resolve()
cmd = [str(pathlib.Path.home()/'.elan/bin/lean'), '--trust=0', '-DwarningAsError=true']
with tempfile.TemporaryDirectory() as out:
    os.environ['LEAN_PATH'] = os.pathsep.join([out, *map(str,lib.glob('*/.lake/build/lib/lean'))])
    for name in ['Hit', 'Fields', 'Capacity', 'Clock', 'Tape']:
        extra = ['--root='+str(d), '-o', out+'/Hit.olean'] if name == 'Hit' else []
        subprocess.run([*cmd, *extra, str(d/(name+'.lean'))], check=True, cwd='lean')
PY
```

**Next decision.** Does $`(5/2+o(1))m`$ suffice for arbitrary old tables and wiring? The single-edge construction makes its variable name ranges carry identical signals. A general projection must give meaning to the actual old reads. A useful further obstruction would have to charge that semantic use, or another constraint beyond the number of distinct addresses and the existence of a long path.
