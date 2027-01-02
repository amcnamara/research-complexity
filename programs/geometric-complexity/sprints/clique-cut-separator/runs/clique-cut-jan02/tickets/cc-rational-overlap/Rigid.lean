import Mathlib.Data.Int.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OverlapRigid

/-- Exact extraction of a signed block with an a priori magnitude bound. -/
theorem digit (a b L : ℤ) (hL : 0 < L) (h : |a| < L) (eq : a+L*b = 0) :
    a = 0 ∧ b = 0 := by
  have hab := abs_lt.mp h
  have hz : b = 0 := by
    by_contra hne
    rcases lt_or_gt_of_ne hne with neg | pos
    · have hb : b ≤ -1 := by omega
      linarith [mul_le_mul_of_nonneg_left hb hL.le]
    · have hb : 1 ≤ b := by omega
      linarith [mul_le_mul_of_nonneg_left hb hL.le]
  rw [hz, mul_zero, add_zero] at eq
  exact ⟨eq, hz⟩

/-- The first two transformed products along one off-diagonal entry. -/
theorem diagonal (x y a b : ℝ) (h : a ≠ b)
    (same : x = y) (weighted : x*b = a*y) : x = 0 := by
  have hz : (a-b)*x = 0 := by rw [← same] at weighted; nlinarith
  exact (mul_eq_zero.mp hz).resolve_left (sub_ne_zero.mpr h)

/-- The third product forces equality along every nonzero entry of its first row. -/
theorem adjacent (x y c : ℝ) (h : c ≠ 0) (weighted : x*c = c*y) : x = y := by
  apply sub_eq_zero.mp
  exact (mul_eq_zero.mp (show (x-y)*c = 0 by nlinarith)).resolve_right h

#print axioms digit
#print axioms diagonal
#print axioms adjacent
end OverlapRigid
