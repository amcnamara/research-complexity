import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Erase
noncomputable def wire (r s e : ℝ) := min (max 0 (s-e)) (max 0 (2*r-s))

/-- Even extrapolated group readings are safe. If the budget runs out
    no binary classification is needed. -/
theorem decode (s e r : ℝ) (h : 2 * min |r| |r-s| ≤ e) :
    wire r s e = if |r| ≤ |r-s| then 0 else max 0 (s-e) := by
  unfold wire
  by_cases he : s ≤ e
  · rw [max_eq_left (sub_nonpos.mpr he), min_eq_left (le_max_left _ _), ite_self]
  split
  · rename_i hi
    rw [min_eq_left hi] at h
    rw [max_eq_left (show 2*r-s ≤ 0 by linarith [le_abs_self r])]
    exact min_eq_right (le_max_left _ _)
  · rename_i hi
    rw [min_eq_right (le_of_not_ge hi)] at h
    exact min_eq_left (max_le_max le_rfl (by linarith [neg_le_abs (r-s)]))

/-- Multiplication by the product of two binary labels at a common scale. -/
theorem pair (a b t : ℝ) (ht : 0 ≤ t) (ha : a = 0 ∨ a = 1) (hb : b = 0 ∨ b = 1) :
    min (t*a) (t*b) = t*(a*b) := by
  rcases ha with rfl | rfl <;> rcases hb with rfl | rfl <;> simp [ht]

/-- One conditional maximum is preserved. The completed point u has
    zero penalty. The remaining primary scale e covers the residual loss. -/
theorem retains {Z : Type*} (u : Z) (p a : Z → ℝ) (s e : ℝ)
    (small : 0 ≤ e) (live : e < s) (full : p u = 0)
    (gap : ∀ z, z ≠ u → p z ≤ -1)
    (error : ∀ z, a z - a u ≤ e) :
    (a u + s*p u = a u + e*p u) ∧
    ∀ z, a z + s*p z ≤ a u + s*p u ∧ a z + e*p z ≤ a u + e*p u := by
  constructor
  · rw [full, mul_zero, mul_zero]
  intro z
  by_cases h : z = u
  · subst z
    exact ⟨le_rfl, le_rfl⟩
  rw [full, mul_zero, mul_zero]
  constructor
  · linarith [error z, mul_le_mul_of_nonneg_left (gap z h) (small.trans live.le)]
  · linarith [error z, mul_le_mul_of_nonneg_left (gap z h) small]

#print axioms decode
#print axioms pair
#print axioms retains
end Erase
