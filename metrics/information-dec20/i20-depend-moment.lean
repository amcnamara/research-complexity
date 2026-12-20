import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace EvenCenters
open Finset

/-- Distances to the even set switch parity across a cube edge. The fold
about L retains a unit log step on every such edge, including ties. -/
theorem unitStep (d e L : ℤ) (lip : d ≤ e+1 ∧ e ≤ d+1) (par : d%2 ≠ e%2) :
    abs (|d-L| - |e-L|) = 1 := by
  simp only [abs_eq_max_neg]
  omega

/-- d and c are the sending and competing distances, D and C their
values after up to two changes. -/
theorem robust (d c D C L U : ℤ) (lo : L + 2 ≤ d)
    (hi : d ≤ U) (gap : U + 4 < c)
    (move : d-2 ≤ D ∧ D ≤ d+2) (other : c-2 ≤ C) :
    D < C ∧ |D-L| = D-L := by
  simp only [abs_eq_max_neg]
  omega

/-- A subprobability of good received words embeds pointwise in the folded
weight after rescaling. This controls the actual bad mass and squared
density without any estimates on the number of ties outside the good set. -/
theorem transfer {Y : Type} [Fintype Y] (w good : Y → ℝ) (bad : Finset Y)
    (b ε : ℝ) (hb : 0 < b) (he : 0 ≤ ε) (small : ε ≤ 1/2)
    (pos : ∀ y, 0 ≤ w y) (cap : ∀ y, w y ≤ 1)
    (total : ∑ y, w y ≤ b)
    (lower : b * (1-ε) ≤ ∑ y, good y)
    (embed : ∀ y, good y ≤ w y)
    (zero : ∀ y ∈ bad, good y = 0) :
    let Z := ∑ y, w y
    0 < Z ∧ (∑ y ∈ bad, w y) / Z ≤ 2 * ε ∧
    (∑ y, (w y / Z)^2) ≤ 2 / b := by
  let Z := ∑ y, w y
  have h : b * (1-ε) ≤ Z := lower.trans (sum_le_sum fun y _ => embed y)
  have hz : b/2 ≤ Z := by nlinarith
  have hp : 0 < Z := by linarith
  refine ⟨hp, (div_le_iff₀ hp).mpr ?_, ?_⟩
  · calc
      _ = ∑ y ∈ bad, (w y - good y) := by
        exact sum_congr rfl fun y hy => by rw [zero y hy, sub_zero]
      _ ≤ ∑ y, (w y - good y) :=
        sum_le_sum_of_subset_of_nonneg (subset_univ bad)
          fun y _ _ => sub_nonneg.mpr (embed y)
      _ ≤ 2 * ε * Z := by
        rw [sum_sub_distrib]
        nlinarith [mul_le_mul_of_nonneg_right hz he]
  · calc
      _ = (∑ y, w y ^ 2) / Z^2 := by
        simp only [div_pow]
        simp only [div_eq_mul_inv, ← sum_mul, Z]
      _ ≤ Z / Z^2 := by
        exact div_le_div_of_nonneg_right (sum_le_sum fun y _ => by
          simpa [pow_two] using mul_le_mul_of_nonneg_left (cap y) (pos y)) (sq_nonneg Z)
      _ ≤ 2 / b := by
        rw [div_le_div_iff₀ (pow_pos hp 2) hb]
        nlinarith [mul_le_mul_of_nonneg_left hz hp.le]

#print axioms unitStep
#print axioms robust
#print axioms transfer
end EvenCenters
