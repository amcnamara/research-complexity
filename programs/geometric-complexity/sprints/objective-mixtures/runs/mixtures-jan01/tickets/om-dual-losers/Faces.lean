import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace ComparisonFaces
open Finset

/-- At each step an earlier selected equality is inherited by the
auxiliary direction by the two-sided bound. -/
theorem inheritZero (a b : ℝ) (h : |a| ≤ b) (hz : b = 0) : a = 0 := by
  exact abs_nonpos_iff.mp (hz ▸ h)

/-- Any witness satisfying the selected earlier equalities makes the
two linear inputs equal. Its comparison bound kills both excesses. -/
theorem tied {I E : Type*} (s : Finset I) (f : I → E → ℝ)
    (a b : ℝ) (L : E → ℝ) (d x : E)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (bound : a+b ≤ L d)
    (hid : ∀ v, (∀ i ∈ s, f i v = 0) → L v = 0)
    (hz : ∀ i ∈ s, f i x = 0)
    (hd : ∀ i ∈ s, |f i d| ≤ f i x) : a = 0 ∧ b = 0 := by
  have h := hid d fun i hi => inheritZero _ _ (hd i hi) (hz i hi)
  constructor <;> linarith

/-- True comparison slacks admit a choice between the two signs. -/
theorem trueStep (a b : ℝ) (h : a = 0 ∨ b = 0) :
    a+b ≤ a-b ∨ a+b ≤ -(a-b) := by
  rcases h with h|h
  · right
    linarith
  · left
    linarith

/-- The affine constraint for every flow point extends from its
vertices with the same coefficient in front of the true gap. -/
theorem blend {I : Type*} (s : Finset I) (u v w : I → ℝ) (K : ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (h : ∀ i ∈ s, u i ≤ K * v i) :
    ∑ i ∈ s, w i * u i ≤ K * ∑ i ∈ s, w i * v i := by
  rw [mul_sum]
  exact sum_le_sum fun i hi => (mul_le_mul_of_nonneg_left (h i hi) (hw i hi)).trans_eq
    (mul_left_comm _ _ _)

/-- Positive scale and zero contact gap forbid any remaining violation. -/
theorem contact (a f t K : ℝ) (ha : 0 < a) (ht : t = 0)
    (h : a*f ≤ K*t) : f ≤ 0 := by
  rw [ht, mul_zero] at h
  exact nonpos_of_mul_nonpos_right h ha

/-- Affinity over a tied square would force the two opposite-corner
sums of the extra coordinate to agree. -/
theorem square (u v w z : ℝ)
    (h : u+z = v+w) (hu : u = 0) (hv : v = 0) (hw : w = 0) (hz : z = 1) :
    False := by linarith

#print axioms inheritZero
#print axioms tied
#print axioms trueStep
#print axioms blend
#print axioms contact
#print axioms square
end ComparisonFaces
