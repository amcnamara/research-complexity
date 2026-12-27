# Formal coverage of the common entry replacement

Two Lean files check three parts of [the normalization](normalization.md). They cover arbitrary nonlinear truth functions and arbitrary exterior dependence of Alice's selectors. The graph construction verifying their hypotheses is a hand argument. Neither file formalizes [the asymptotic walk and size bound](bound.md).

1. [Charge.lean](Charge.lean), `Difference.editLaw`. With host incidence lists and the leaf formulation of a forest, compare two Alice rows at two Bob inputs. The differences outside the forest must stay unchanged, and all four evaluations must give the prescribed parity at each endpoint in the forest. All common entries may change. The theorem proves at every edge that either the two selectors coincide or the difference does not change. This also handles replacing a whole table in one step when both addressed words are preserved. The leaf hypothesis follows from girth and the support size bound. Correctness at each forest endpoint follows from the remote sole defect and universal decoding.
2. [Local.lean](Local.lean), `Difference.Model.localEntry`. For one host edge take $`I=S_h`$, $A=[M]$, $X$ the unrestricted global rows, `addr` their restriction to $I$, and `ok` membership in $`Q_h`$. Take `far` to mean that the two rows use distinct addresses on every table outside $I$. Any two local rows extend this way. A third row can avoid any two specified addresses coordinatewise by $`M\ge3`$. Two of the three constant rows have the common selector $c$. The `edit` premise is the conclusion of part 1 for two local patterns and a change confined to one local table. For equal patterns, fill the exterior with a flat extension having the remote defect. For different patterns and `far` rows, realize the two extensions simultaneously in the exterior. The two full inputs then differ only on that one local table and both rows retain the respective selected words. This justifies `edit`, using bits as Booleans in this file.

The proof of `localEntry` makes an alternative interpolation argument. First, `stable` changes one entire table at a time with two fixed witnesses. Then `same` shows that for one readable pattern the proposed entry does not depend on the witness. Thus `move` can change exterior addresses to enforce `far` before comparing different fillings. The `consistent` proof connects a pair of witnesses $x,y$ to the equal-selector pair $a,b$ via $z,y$ and $z,b$, where $z$ avoids both $y$ and $b$ coordinatewise. At each change one compatible filling supports the two successive pairs. This replaces the connected graph of nonconstant binary vectors in the hand proof. The final existential quantifier puts one Bob function before every row, local table tuple and valid read. It proves (4) simultaneously on all such reads, with the same $`L_h`$.

3. [Charge.lean](Charge.lean), `Difference.fixedMask`. Here $B,b$ are the original and new common edge functions, `a` is the row-dependent summand $`s_h(x)L_h(Y)`$ and `valid` means no source defect in $`D_w^+`$. The two compared maps have the same summand. Equation (4) supplies `localEq` on each incident edge of each good pair. For the original parity implication use $`D_w\subseteq D_w^+`$. Joint readability of two words uses distinct constant rows. The disjointness condition on $r,t$ supplies the one fixed input `y0` with a good row at each star. The theorem checks the quantifier order, allowing that row to vary with the star, and proves the original charge at every good star after the one public mask.

## Replay

From the repository root with the adjacent pinned math checkout, run

```bash
set -eo pipefail
work="$PWD/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-difference"
export PATH="$HOME/.elan/bin:$PATH"
cd ../math
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$`(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean`$' | paste -sd ':' -)"
lean --version
for unit in Local Charge; do
  lean -t 0 -DwarningAsError=true -j 2 --root="$work" "$work/$unit.lean"
done
```

Lean 4.19.0 at trust zero reported `propext`, `Classical.choice` and `Quot.sound` on `stable`, `consistent`, `localEntry` and `editLaw`. It reported only `propext` and `Quot.sound` on `fixedMask`. The two files are separate local proofs with the hypothesis correspondences above, without a formal end-to-end theorem.
