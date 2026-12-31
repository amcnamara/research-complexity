import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Centering leaves the full affine average fixed, while the two-coordinate
test below bounds every signed reconstruction with small coordinate errors. -/
namespace RegisterCenter
open Finset

variable {I : Type*}

/-- The centering constant includes the zero contributions from all other words. -/
theorem fixed_sum (J : Finset I) (a u : I → ℝ) (c Γ : ℝ)
    (hc : ∑ i ∈ J, u i = J.card * c) :
    (∑ i ∈ J, (a i + Γ * (u i - c))) = ∑ i ∈ J, a i := by
  rw [sum_add_distrib, ← mul_sum, sum_sub_distrib, hc, sum_const,
      nsmul_eq_mul, sub_self, mul_zero, add_zero]

/-- A constant subtracted for every word cancels in its mixed difference. -/
theorem mixed (a b c d u r s t h Γ : ℝ) :
    (a + Γ*(u-h)) - (b + Γ*(r-h)) - (c + Γ*(s-h)) + (d + Γ*(t-h)) =
    (a-b-c+d) + Γ*(u-r-s+t) := by ring

theorem discrete (a b : ℝ) (ha : a = -1 ∨ a = 0 ∨ a = 1)
    (hb : b = -1 ∨ b = 0 ∨ b = 1) (hne : a ≠ 0 ∨ b ≠ 0) :
    1 ≤ a-2*b ∨ a-2*b ≤ -1 := by
  rcases ha with rfl|rfl|rfl <;> rcases hb with rfl|rfl|rfl <;>
    first | (left; linarith) | (right; linarith) | simp at hne

/-- An approximation by a multiple of the target and a vector of the form
(z,z/2) needs a nonnegligible coefficient on the target. -/
theorem requires_signal (a b z f : ℝ) (hsep : 1 ≤ a-2*b ∨ a-2*b ≤ -1)
    (hx : -1/4 ≤ (1+f)*a-z ∧ (1+f)*a-z ≤ 1/4)
    (hy : -1/4 ≤ (1+f)*b-z/2 ∧ (1+f)*b-z/2 ≤ 1/4) :
    f ≤ -1/4 := by
  by_contra! h
  have ht : 0 < 1+f := by linarith
  rcases hsep with he|he
  · nlinarith [mul_le_mul_of_nonneg_left he ht.le]
  · nlinarith [mul_le_mul_of_nonneg_left he ht.le]

#print axioms fixed_sum
#print axioms mixed
#print axioms discrete
#print axioms requires_signal
end RegisterCenter
