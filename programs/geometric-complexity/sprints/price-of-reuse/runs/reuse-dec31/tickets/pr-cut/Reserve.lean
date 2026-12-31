import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith

namespace RegisterReserve

/-- A bound on each generator propagates to a sum of points and rays. -/
theorem generators (s d : ℕ → ℝ) (K : ℝ)
    (bound : ∀ i, s i ≤ K * d i) (n : ℕ) :
    (∑ i ∈ Finset.range n, s i) ≤ K * ∑ i ∈ Finset.range n, d i := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, Finset.sum_range_succ, mul_add]
    exact add_le_add ih (bound n)

/-- A surviving residual representation on all lifted points gives
a dual identity with strictly positive coefficient on the chosen position. -/
theorem addPosition {Y : Type} (gap slack residual : Y → ℝ) (a K : ℝ)
    (pos : 0 < a) (small : a*K ≤ 1)
    (bound : ∀ y, slack y ≤ K * gap y) (nn : ∀ y, 0 ≤ gap y)
    (read : ∀ y, gap y - a * slack y = residual y) :
    ∀ y, 0 ≤ residual y ∧ gap y = residual y + a * slack y := by
  intro y
  constructor
  · linarith [read y, mul_le_mul_of_nonneg_left (bound y) pos.le,
      mul_le_mul_of_nonneg_right small (nn y)]
  · linarith [read y]

/-- Per-column separation. The positive multiplier forces a zero slack and
so a strict coordinate in a feasible optimal preimage rules it out. -/
theorem exclude (p s : ℝ) (strict : 0 < s) (zero : p*s = 0) : p = 0 :=
  (mul_eq_zero.mp zero).resolve_right strict.ne'

/-- Debit only the marked departures. The overlap with earlier column
departures and the possible terminal mark have already been removed. -/
theorem refund (k earlier common terminal later : ℤ)
    (budget : earlier < k) (sub : common ≤ earlier) (flag : terminal ≤ later) :
    let residue := (k-1-earlier) + (earlier-common) + (later-terminal)
    0 ≤ residue ∧ k-common-terminal+later = 1+residue := by
  dsimp
  omega

#print axioms generators
#print axioms addPosition
#print axioms exclude
#print axioms refund
end RegisterReserve
