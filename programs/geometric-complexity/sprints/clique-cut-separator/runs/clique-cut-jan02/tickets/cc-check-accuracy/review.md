# CHECK of the accuracy threshold for the raw clique grid

**Confirmed** for the three statement-only questions in `cc-check-accuracy`, linked to `cc-reflect-suffix` under [slack](../../../../../../OBLIGATIONS.md). The confirmed target is the raw reflected order at [revision bf0f05490](https://github.com/amcnamara/research-complexity/tree/bf0f05490ae032a6f00f10d51cdaa1f6bcc378cf/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect-suffix). All quantifiers below use one shared list of $u$ nonnegative real products per size, its actual length and one shift $`0\lt\epsilon\le1`$. For $`D(x,y)=(a(x)-a(y))^2`$ the error allowed about $`D-\epsilon`$ is $`\epsilon/(u+4)^\alpha`$.

1. **Endpoint, promised pairs.** For $`\alpha=1/2`$ polynomial width is equivalent to polynomial separator price $`p(r)`$. The same holds for quasipolynomial growth. This covers arbitrary fixed bit orders, all sufficiently large sizes and all the stated interior, control, distance and simultaneous interval tests with the full absolute exception count. The shift can decrease on return. See [the full transfer](transfer.md) and [the exact repair](repair.md).
2. **Below the endpoint.** For each fixed $`0\le\alpha\lt1/2`$ and each prescribed allowed shift, polynomial width succeeds on every unequal raw pair without any deletions. I checked the sampling argument and a [deterministic construction](parities.md) with shared gates.
3. **Common-set obstruction.** At $`\alpha=1/2`$ the same $M$ words on both sides with every unequal pair tested force $`M\le(u+3)^2`$. See [the independent diagonal test](repair.md#independent-diagonal-test) and [the Lean proof](Diagonal.lean).

No failed premise in this scope. Neither direction of the equivalence decides whether a cheap separator exists. In particular the last test cannot be applied directly to the disjoint promise sets. The weighted improvement and deterministic construction in these notes are separate deductions by the reviewer. No verdict here on packed observations, other claims in the parent directory, a fixed positive endpoint shift, input generation, or a transfer beyond the stated separator.

## Independence and adverse cases

This is a reused reviewer. I had done the five previous checks in this session, including the [earlier fixed-scale comparison](https://github.com/amcnamara/research-complexity/blob/bf0f05490ae032a6f00f10d51cdaa1f6bcc378cf/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-check-scale/review.md). I knew related reflection, rank, grid, moment and coupling arguments and had seen shared filenames and commit subjects. I had no known previous reading of this precise accuracy proof. The linked result records the full exposure and test frozen before disclosure of the proof for this assignment.

The frozen attacks were a concentration of errors on prefixes, rows or copies, a large uncontrolled diagonal, loss of the positive shift, and a code beating the threshold after charging the actual list. The first attack is handled by counting bad *ordered pairs of tags* before choosing any row basis. An ambient bad entry spoils at most one ordered tag pair. This also handles the correlations between the two digit systems. For the second I used the column projector after diagonal scaling. I separately checked the exact reserve under repeated rows and an alternative using a determinant-maximizing probability distribution on the residual rows. Finally I counted each distinct XOR gate with its multiplicity absorbed in the weight. All these arguments use simultaneous row and column functions, with no new observations of the opposite input. The shift can be arbitrarily small.

In the pinned argument [threshold.md](../cc-reflect-suffix/threshold.md) replaces the earlier error and copy requirement in [interior.md](../cc-reflect-suffix/interior.md). The strengthened tag inequality there follows from the same count since the logarithm of the new requirement is still polylogarithmic. For [window.md](../cc-reflect-suffix/window.md) the original difference-of-powers dilation is also valid. For each modulus $`r,r-1`$ two powers among exponents zero through that modulus agree modulo it. The product of their positive differences is divisible by $`r(r-1)`$. Writing the expansion as $`P-Q`$, the matrix mixing unsigned halves has determinant $`P^2-Q^2\gt0`$ and $`P+Q\le4\cdot2^{2r}`$. This fits the stated buffers even for sums of $d$ fields. The simpler separate halves in this review suffice when only the growth class matters. The [copy count](../cc-reflect-suffix/copies.md#from-entries-to-copies) and the direct tag argument agree.

## Sources and coverage

The row selection, projected diagonal bound and parity sources are located beside the proofs in [repair.md](repair.md) and [parities.md](parities.md). I checked the conference and preprint statements for the swap lemma. The binary field family including the basis improvement is already in the remark after Proposition 3 of [Alon, Goldreich, Håstad and Peralta](https://www.math.tau.ac.il/~nogaa/PDFS/aghp4.pdf#page=11). [Kol, Moran, Shpilka and Yehudayoff, ECCC Report 46, Theorem 5](https://eccc.weizmann.ac.il/report/2014/046/download/#page=5) treats Boolean communication matrices. It does not by itself give an exact positive shift from width-dependent additive error on these real entries.

I searched program, history and paper indexes for volumetric spanners, shifted approximate nonnegative rank, perturbed identities, complementary parities and small bias. The earlier fixed-scale result concerns exact comparisons. Here the missing implication was recovery from partial approximate data at the proposed width. Local history was flagged stale. The offline graph covered S2AG CS v2 dated 2026-11-10 with restricted citing years and subjects, Crossref to arXiv through 2026-07, arXiv metadata through 2026-12-29 and selected updates. Reference and citation probes gave the following limited evidence.

- `2310.00175` and its arXiv DOI resolved to 32 S2AG references and six citations. The conference paper was checked directly. A separate conference graph record was unresolved.
- `1205.6218` and `10.1137/130934490` gave no indexed links in either direction. For `10.1007/s00037-018-0176-4` there were seven S2AG citations and no indexed references.
- Published identifiers `10.1002/rsa.3240030308` and `10.1017/s0963548307008917` gave 54 and 27 S2AG citations respectively. The design DOI `10.4153/CJM-1960-030-4` had no resolved S2AG record. Older reference coverage, preprint matches and later journal changes are incomplete. I compared the original design paper and available author and report versions. Priority remains open.

## Reproduction

All 23 files in the pin matched their recorded SHA-256 digests at `bf0f05490ae032a6f00f10d51cdaa1f6bcc378cf`. The review uses the four named arguments and their checks. The result record contains the full pin. At the same revision the sprint file `MODEL.md` has SHA-256 `8a44bb0aca026336d09dd6d348f00e4dceab0cfcbfefc7059cd048aaa67ac79b`, `controls.py` has `71e81bcc8b4de483c528f7b664a16407b8a3d83b49c49332a93586c166c31530` and `cc-check-scale/review.md` has `220b5a17a3c0f11bb5912b3c05520e08b6523560a12cfbd2c4286ab1a8b98358`.

From the repository root use the pinned copies for the parent scripts, including their local imports. The comparisons below stop if these files changed.

```sh
set -e
rev=bf0f05490ae032a6f00f10d51cdaa1f6bcc378cf
s=programs/geometric-complexity/sprints/clique-cut-separator
t=$s/runs/clique-cut-jan02/tickets
p=$t/cc-reflect-suffix
d=$t/cc-check-accuracy
for f in "$s/controls.py" "$p"/{window,copies,interior,threshold}.py; do
  git show "$rev:$f" | cmp - "$f"
  python3 -B "$f"
done
python3 -B "$d/payments.py"
node graph/github_math.cjs "$d"/*.md
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Window Copies Interior Threshold; do
    git show "$rev:$p/$f.lean" | "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin
  done
  for f in Diagonal Correction; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean"
  done
)
```

The pinned Python replays included 94,206 binary prefix cases, 1,024 conflict graphs, 207 axial readings, 1,320 lifted comparisons, 788 determinant substitutions, 3,456 signed payments and 86,870 pair partitions. The sprint controls included 87,380 ordered reflection pairs. [payments.py](payments.py) independently checked 65,520 ordered readings. All passed.

Lean 4.19.0 at trust zero reported only `propext`, `Classical.choice` and `Quot.sound` for 17 pinned declarations and five new ones. [Correction.lean](Correction.lean) assumes the weighted reconstruction data. The determinant and support arguments, embedding, probability bounds, Farkas comparison, Boolean pullback and general subthreshold constructions are hand proofs.

**Next decision.** The unresolved test for [slack](../../../../../../OBLIGATIONS.md) is whether one can exploit the disjoint promises to meet endpoint accuracy cheaply. A concrete successor is to test families of parity partitions chosen only for the retained disagreements, counting the shared gate products and all pairs exceeding the allowed error. Any claimed saving should exhibit which unequal words outside the promise fail, since a small universal list at the endpoint is ruled out.
