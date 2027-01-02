# A separator for a hidden partition and a low-rank residual

MARGINAL · [cover](../../../../../../OBLIGATIONS.md) · author candidate · [registered grid](../../../../MODEL.md#the-registered-test)

**The unknown partition can be paid for.** For each $k=3r$ and caps $`1\le q\le k`$, $`0\le h\le k`$, one uniformly generated linear lift excludes every forbidden corner and includes every encoding of

```math
  Y=B+R,\quad B,R\text{ genuine},\quad
  B\text{ invariant within the cells of some partition into at most }q
  \text{ parts},\quad \mathrm{rank}\, L(R)\le h.
```

Here $L$ inserts the singleton masses as the diagonal of the pair matrix. A genuine array is a nonnegative combination of the pair indicators of $r$-subsets. Invariance at the pair level suffices by symmetrizing a law. The lift gets only the signed name. It needs no partition, background arrays, weights, count law or residual support. Either summand can vanish.

For $`d=\binom k2`$, field width $W=dJ$, $N=2dW$, the physical price is at most $`2N+4G`$, where the gate count $G$, generation time and bit lengths are polynomial in

```math
                        k,\quad W,\quad (k+1)^q,\quad 2^{q(q+h)} .
```

This is **polynomial for constant** $q$ **and logarithmic** $h$, and quasipolynomial for polylogarithmic $q+h$. These are bounds for a branch with restricted completeness. The full separator question remains open.

## Why the selection works

1. [Exchange](span.md) · `260b81ad7121a7f5704391e394ab8da58f92db9c`. Complete the unobserved diagonal using the within-cell pair value of the background plus the true residual diagonal. This has rank at most $p=q+h$. An invisible cell difference changes every residual mask by a scalar. Once a short list of witness masks has excluded nonintegral changes, positivity forces every moved bit to be binary. Entire families of assignments can substitute for the original. Guessing all exceptional labels gives an initial quasipolynomial lift accepting only genuine arrays.
2. [Localization](core.md) · `af67ce978026db4f22066e64e26e905524e7b441`. To remove the expensive guesses, expose ordinary rows with disjoint off-diagonal pivots. The sparse failures of binary interpolation lie in a quadratic space of small dimension. Put their union and some reserved sites into a core. Each remaining diagonal error can be moved into that core by exchanging with a reserve, keeping all pairs and mask sizes. Some generated description gets the cells and a template for each residual mask right outside this common core, with at most $4p$ errors per assignment inside.
3. [Conditional test and price](counts.md) · `ddb9de090ad290c67d2572e7a4a6ad3bf3b6394b`. Include all generated partitions and two-cell templates. Share the degree-two readings of a cut word across all of them. On conditioning on cell counts inside and outside a core, a replacement cut reduces each relevant mask hit to an interval of width at most $8p$. The degree bound from the earlier hit identity is needed only on the small core. This also accepts mixtures of components covered by different views. A real violating word works in every view simultaneously. The relative radii and explicit allowance gap pay for precision before conversion to ordinary linear inequalities.

Zero, duplicate encodings and cancellations are included. Negative entries fail directly. Ties and strict violations use the given pair readings and the same common winner test. The moment argument preserves exact boundary decisions with slack in the precision estimate. It gives no prescribed answer in the free gap and imposes no restriction on real redesign or the choice of positive shift.

## Comparisons and first missing step

[Examples and attribution](compare.md) · `77a766aa4312c67902a4275a4980b7436ab90b72`. Three hidden cells suffice on a full-support family with logarithmic residual rank where observed transposition classes are singletons and minimum subtraction violates a cut. Covering it by a choice among fixed affine background spaces of uniformly sublinear dimension plus a residual of uniformly sublinear rank requires exponentially many spaces. This distinguishes the new branch from the earlier fixed-background calculation in that regime.

Conversely, genuine positive products with one off-diagonal pivot can require $`2q+h\ge k-1`$ in a single decomposition. A fixed list of $d$ two-cell views already covers those products. The same general test with extra fixed views handles the [four-bit ties and positive neighbors](compare.md#boundary-and-common-controls) for a fixed placement with at least three markers. The strict neighbor survives every view.

For the full grid one sufficient next step is to generate, from each input, a short list of views covering the summands of **one** realizing law whenever the input is genuine. Mere existence of a sparse law leaves selection unpaid. A fixed small list cannot prove this even for all pure masks. A direct bound on the common quadratic reading could bypass that condition. Neither obstruction is a lower bound on general lifts.

## Verification

[Audit](audit.py) tests the whole localization path on 32 planted cases and zero. It uses the planting to choose one legal sequence of guesses, then checks the label and mask errors, the core bound, sizes and exact pair readings. Over eight relabelings per family, integral shifts allowed 126 tag changes, half-integral shifts needed one witness each, and 32 previously unseen errors moved into reserves. The last family uses two singleton cells, uniform pair background $`2^{541}`$ and residual masses $1$ and $`2^{257}-1`$. The tests do not enumerate all branches. The proof charges for all of them.

```sh
S=programs/geometric-complexity/sprints/clique-cut-separator
D=$S/runs/clique-cut-jan02/tickets/cc-marginal-exchange
python3 -B "$S/controls.py"
for f in core counts compare audit; do python3 -B "$D/$f.py" || exit 1; done
node graph/github_math.cjs "$D"/*.md
(cd lean && for f in Move Core Counts Compare; do
    LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/$f.lean" || exit 1
done)
```

The four notes give the exact checks, earlier inputs and primary sources. These include 174,251 interval comparisons, 14,848 averaged orbit checks, the masked parity example, the endpoint and a strict loss at exponent $W-20$, the safe nonintegral count example and 393,216 four-bit control readings. Lean 4.19 checks 19 supporting statements at trust zero with axioms contained in `propext`, `Classical.choice` and `Quot.sound`. The general selection proof, conditional moment argument, bit price and asymptotic comparisons are manual. The established cap identity and relative-ball theorem are inputs. No full-width lift was constructed numerically. Independent review and priority are open. The two main review targets are simultaneous relocation with a protected basis and the error budget after substituting the cut on the true cells.
