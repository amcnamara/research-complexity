import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Charge a reserve only when the preceding departure counts disagree. -/
namespace JointBranch
open Finset

variable {I : Type*}

/-- The directed mismatches are products on the two input flags. -/
theorem countIdentity (P : Finset I) (a b : I → ℝ) :
    (∑ g ∈ P, (a g * (1-b g) + (1-a g) * b g)) =
    (∑ g ∈ P, a g) - (∑ g ∈ P, b g) + 2 * (∑ g ∈ P, (1-a g)*b g) := by
  rw [← sum_sub_distrib, mul_sum, ← sum_add_distrib]
  exact sum_congr rfl fun _ _ => by ring

/-- Integer count gap plus twice the smaller directed mismatch. -/
theorem refund (a b : ℕ) (E L R : ℝ)
    (hl : 0 ≤ L) (hr : 0 ≤ R)
    (h₁ : E = (a:ℝ) - b + 2*L) (h₂ : E = (b:ℝ) - a + 2*R) :
    let e : ℝ := if a = b then 0 else 1
    let gap : ℝ := if b ≤ a then (a:ℝ) - b - e else (b:ℝ) - a - e
    let v : ℝ := if b ≤ a then L else R
    0 ≤ gap ∧ 0 ≤ v ∧ E = e + gap + 2*v := by
  dsimp
  rcases lt_trichotomy a b with h | h | h
  · have hh : (a:ℝ) + 1 ≤ b := by exact_mod_cast Nat.succ_le_of_lt h
    rw [if_neg (ne_of_lt h), if_neg (not_le_of_gt h), if_neg (not_le_of_gt h)]
    exact ⟨by linarith, hr, by linarith⟩
  · subst b
    simp only [le_refl, if_true]
    exact ⟨by linarith, hl, by linarith⟩
  · have hh : (b:ℝ) + 1 ≤ a := by exact_mod_cast Nat.succ_le_of_lt h
    rw [if_neg (ne_of_gt h), if_pos h.le, if_pos h.le]
    exact ⟨by linarith, hl, by linarith⟩

/-- One reserve per later deviating stage. Rows without a departure take k h = 0. -/
theorem redistribute [Fintype I] [LinearOrder I] (k w : I → ℝ) (d : ℝ) :
    (∑ g : I, (∑ h : I, if g < h then d * k h else 0) * w g) =
      ∑ h : I, d * k h * (∑ g : I, if g < h then w g else 0) := by
  simp_rw [sum_mul, mul_sum]
  rw [sum_comm]
  refine sum_congr rfl fun h _ => sum_congr rfl fun g _ => ?_
  by_cases hh : g < h <;> simp [hh]

/-- With S = T at a common winning word, every padded column is a
nonnegative sum of original columns. Reuse the same left factors. -/
theorem reuse (P : Finset I) (u x y : I → ℝ) (a b scale : ℝ)
    (hx : ∀ i, 0 ≤ x i) (hy : ∀ i, 0 ≤ y i) (hl : 0 ≤ scale)
    (ha : (∑ i ∈ P, u i*x i) = a) (hb : (∑ i ∈ P, u i*y i) = b) :
    (∀ i, 0 ≤ x i + scale*y i) ∧ (∑ i ∈ P, u i * (x i + scale*y i)) = a + scale*b := by
  refine ⟨fun i => add_nonneg (hx i) (mul_nonneg hl (hy i)), ?_⟩
  simp_rw [mul_add, sum_add_distrib, ha, mul_left_comm (u _) scale, ← mul_sum, hb]

#print axioms countIdentity
#print axioms refund
#print axioms redistribute
#print axioms reuse
end JointBranch
