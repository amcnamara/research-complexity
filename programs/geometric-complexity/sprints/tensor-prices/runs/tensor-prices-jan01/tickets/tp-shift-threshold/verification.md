# Verification and replay

**Author checks.** The argument concerns exact nonnegative real products and an existential positive shift, common to both copies. There is no numerical rank inference. No independent review of these results is claimed. Earlier reviews of other assignments do not cover these proofs.

## Kernel-checked part

The three Lean files use finite types of labels with nonnegative row and column values. A witness with exactly $r$ slots allows unused slots with zero factors and proves an upper bound of $r$ on the minimum. At the pinned Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` the following checks passed with warnings treated as errors.

* [Packing.lean](Packing.lean) proves `Pack.foldList`, `Pack.firstTwo` and `Pack.three`. The latter takes a Boolean table on three alphabets `Fin k`, three arbitrary row maps with accepting image and three arbitrary column maps with rejecting image. It supplies $`7k`$ products for the sum of the three disagreements minus $`4/(2^{k+1})^2`$. This includes nonnegativity at the interpolated endpoints and subtraction of the coincident selected sign. No hypothesis on the order or frequency of the addresses is needed.
* [Square.lean](Square.lean) proves `Pack.guarded` and `Pack.positiveShift`. The former takes factorizations of $`L,S,L-S,S-\delta J,CJ-L`$ with widths $`n,s,a,u,p`$ respectively. It constructs $`2an+2s(a+u)+2(u+p)+1`$ products for the grouped square at $`\delta^2/(2C)`$. The shift lemma checks admissibility for $`0\lt\delta\le1\le C`$.
* [Boundary.lean](Boundary.lean) proves `Pack.Width.squareSlice` even when the nonnegative sliced table is zero, and `Pack.changedDistance` with the explicit label budget of [(12)](boundary.md#changing-the-distance-without-paying-for-every-shifted-cross-term). The latter assumes the four ingredient widths for $`P,Q,P-tQ,CJ-P`$, one grouped source square, $`Q\ge J`$, $`C\ge1`$ and $`t,e\in(0,1]`$. It checks the new shift, both copies, and the label count. The proof imposes no one-copy structure on the source factors.

All seven `#print axioms` outputs list exactly `[propext, Classical.choice, Quot.sound]`. The bit and digit partitions, prices of the ingredients in the applications, count representatives, sign theorem and minor argument, rank lower bounds, probability estimates, asymptotic consequences, (8), and the literature deductions remain mathematical arguments outside these Lean statements.

Run from the checkout root with the sibling Mathlib build already present. The temporary objects are discarded.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-shift-threshold
export LEAN_PATH="$(find "$PWD/../math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
python3 -B - "$d" <<'PY'
import os, sys, subprocess, tempfile
from pathlib import Path
d = Path(sys.argv[1]).resolve()
with tempfile.TemporaryDirectory() as tmp:
    os.environ["LEAN_PATH"] = tmp + os.pathsep + os.environ["LEAN_PATH"]
    for name in ("Packing", "Square", "Boundary"):
        subprocess.run([os.path.expanduser("~/.elan/bin/lean"),
                        "--trust=0", "-t0", "-DwarningAsError=true",
                        "--root="+str(d), "-o", tmp+"/"+name+".olean",
                        str(d/(name+".lean"))], cwd="lean", check=True)
PY
```

## Exact integer checks

```sh
python3 -B "$d/checks.py"
python3 -B programs/geometric-complexity/sprints/tensor-prices/controls.py
node graph/github_math.cjs "$d"/*.md
```

[checks.py](checks.py) uses seed `9927`. It passed all $`2046`$ sign words of lengths one through ten, all $`256`$ two-letter-alphabet Boolean tables on triples, and four sampled tables for each alphabet size three, four and seven. Across those tables it tested $`125731`$ crossing entries, including $`19229`$ equal last addresses. It covered every count at each of $`257`$ block lengths using the repeated bits.

For $`(d,m)=(3,4),(4,3),(5,2),(6,2),(7,2)`$ the script reconstructs the label values after clearing denominators. It passed $`500`$ sampled word entries including the six ingredient lists, and $`450`$ sampled grouped square entries, with both sides of each product computed separately. The sprint controls also passed, including $`2976`$ shifted entries. Those controls are baseline checks. Neither replay proves any lower bound.

## First adverse tests for a reviewer

Check the first-two-address product when only the second address changes and the hybrid may be at either extreme. Then take unequal first two addresses and an equal last address. The selected positive and negative parts must each pay one even at the smallest margin. With different last addresses, the subtraction must vanish. Finally try an arbitrary grouped product whose factors do not themselves factor across the copies. Restriction in (5) and (12) only evaluates a fixed second row and second column. It never assumes the two maps split.

A tempting six-block shortcut is to make the positive intermediate list in (6) constant-width while leaving a cheap remainder. [The support calculation](intermediate.md) contradicts this on the counted cuts. That argument concerns this specific multiplication of lists. A new joint factorization could still cost less.
