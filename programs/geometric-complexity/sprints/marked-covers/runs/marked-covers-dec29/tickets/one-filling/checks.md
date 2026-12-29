# Replaying the printed plat

Use Python 3.12 or later. The [printer](filling.py) implements the [geometry lemma](proof.md) at `0051039becb4fdd6ebca6909520c2a414ef57506`. Its argument is a positive even half-twist period. Its standard input is one JSON object, with an even `strands` count and the literal `crossings` list of signed one-based indices in travel down the page. The optional `start_down` names a top port oriented down, defaulting to one. Both ends always have the consecutive cap matching. All basings use the common front point of the proof.

The output is one JSON object. It gives both matchings and directions, the same starting port, the right-over-positive convention, every individual crossing and the slope in the meridian and **preferred** longitude basis. The line breaks in `crossings` separate physical rows. They can be discarded. Maximal runs of a single absolute index are exactly the slots since consecutive slots have distinct indices. For source letter $i$ (numbering from one) the active slot is in row $2i-1$ for an even generator, row $2i$ otherwise, and one takes the two edges of that slot. The opposite row and disjoint slots are empty on the source side. New top pairs, if any, use the stabilization in the proof.

For example, from this ticket directory this shell pipeline counts the crossings of the smallest output at $P=2$.

```sh
printf '%s\n' '{"strands":2,"crossings":[]}' | python3 -B filling.py 2 \
  | python3 -c 'import json,sys; print(len(json.load(sys.stdin)["crossings"]))'
python3 -B check.py
```

The [standalone check](check.py) parses the emitted bytes. The short census uses all signed words of length zero through three at one through four pairs with the rightmost top port downward. An independent graph walk on the two cap matchings classifies 353 knots and 3,987 other links. All knots pass for both $P=2$ and $P=4$. All other links are rejected. Additional controls include invalid widths, signs and periods. The longer tests gave these results.

| Source | Period | Pairs out | Physical rows | Distance by formula | Crossings |
|---|---:|---:|---:|---:|---:|
| Empty two-strand | 2 | 4 | 27 | 7 | 551 |
| One torus summand | 6 | 4 | 139 | 35 | 10,967 |
| Two summands | 60 | 5 | 259 | 44 | 267,620 |
| Three summands | 120 | 7 | 387 | 39 | 1,159,710 |
| Empty two-strand | 1,024 | 4 | 27 | 7 | 280,579 |

The check walks the actual crossings for connectivity, orientation and Fox updates. It checks cap format, slot runs, signed residues including inserted slots, length, slope and distance arithmetic. For the Fox check, adjacent pairs of equal unit entries and zeros elsewhere span the kernel of the alternating sum even over a composite ring. Eliminate entries from the left using consecutive pairs. The alternating sum forces the final entry to vanish. In particular $P=4$ gives $q=9$. The center is also tested on each single unit vector in the displayed examples. There it adds a nonzero common shift, so the product-one restriction in the proof is essential. This is a finite diagnostic. No distance or hyperbolicity recognition software is used.

## Pinned composition test

The only extra inputs to [integration.py](integration.py) are the published [source printer](../based-plat/plat.py) and [oriented traversal](../framed-period/replay.py). To replay those revisions from the repository root, use the following command.

```sh
python3 -B - <<'PY'
import os, pathlib, subprocess, sys, tempfile
d = pathlib.Path('programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/one-filling')
with tempfile.TemporaryDirectory() as tmp:
    for rev, source in [
        ('aba34df83933647dbb91919682c370303e427ffe','based-plat/plat.py'),
        ('db02bcb1da6574e877bec3ecf573867ea53c1534','framed-period/replay.py'),
    ]:
        (pathlib.Path(tmp) / pathlib.Path(source).name).write_bytes(
            subprocess.check_output(['git', 'show', f'{rev}:{d.parent}/{source}']))
    subprocess.run([sys.executable, '-B', d/'integration.py'], check=True,
                   env=dict(os.environ, PYTHONPATH=tmp))
PY
```

The test takes four supplied tuples. It extends through each right stabilization with the rightmost bottom label and its inverse, reads the new output crossing by crossing, then compares the actual directed cycle, raw product and preferred longitude against the stabilized input. It separately compares the preferred longitude across the curls. Dropping every source field except `strands`, `crossings` and `start_down` gives identical output bytes.

| Supplied case | Period | Crossings out | Source writhe | Stabilized | Output writhe | Satisfies filling on both |
|---|---:|---:|---:|---:|---:|---|
| Four strands, two middle strands up | 120 | 58,807 | 5 | 7 | 3,607 | No |
| Six strands with no inserted twist | 60 | 82,929 | 8 | 9 | 36,609 | No |
| Six strands with 30 inserted twists | 60 | 180,159 | 38 | 39 | 90,639 | Yes |
| Three summands, padding alone active | 60 | 579,870 | 30 | 30 | 71,070 | Yes |

On the padding case the three local longitudes evaluate to two identities and the given double transposition. The two singles and their product probe are identities. This exercises one nontrivial action despite the zero response.

The [separate period argument](../framed-period/period.md) at `2b29420068b3e31b2ef0ba2055c2c34a4cb19919` supplies the premise of the final section of the geometry lemma. Its period $P=2E$ works for targets of exponent dividing $E$. In particular use $P=120$ for all five-sheeted exterior actions or $P=60$ for the fillings alone, since the latter actions factor through the alternating group by vanishing first homology. Use $`P=2E_k`$ for all symmetric groups through degree $k$. The proof's bound on $`E_k`$ gives polynomial literal output for $`k=O(\log M)`$. This is a deduction using that argument, independent of whether the finite diagnostics happen to pass. The geometry proof for arbitrary even periods has no such dependency.
