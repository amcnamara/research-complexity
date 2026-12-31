import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace ExactVariation

/-- A redundant box allowance disappears on the original exposed face. -/
theorem onFace (e M δ : ℝ) (h : |e| ≤ M*δ) (hz : δ = 0) : e = 0 := by
  rw [hz, mul_zero] at h
  exact abs_eq_zero.mp (le_antisymm h (abs_nonneg e))

/-- An outside vertex can use one fixed auxiliary point, then mix. -/
theorem mix (u v e f M a b : ℝ) (hu : 0 ≤ u) (hv : 0 ≤ v)
    (he : |e| ≤ M*a) (hf : |f| ≤ M*b) :
    |u*e+v*f| ≤ M*(u*a+v*b) := by
  apply le_trans (abs_add_le _ _)
  rw [abs_mul, abs_mul, abs_of_nonneg hu, abs_of_nonneg hv]
  linarith [mul_le_mul_of_nonneg_left he hu, mul_le_mul_of_nonneg_left hf hv]

/-- With the old summand frozen only the auxiliary payment changes. -/
theorem payment (a b j x y : ℝ) (h : b-a = x) (hy : y=0) :
    (b+j+y)-(a+j) = x := by linarith

/-- Unit subsegment inside a positively oriented sum of parallel intervals. -/
theorem segment (lo hi m : ℝ) (hl : lo ≤ m) (hr : m ≤ hi) :
    lo ≤ m ∧ m+1 ≤ hi+1 ∧ m < m+1 := by
  exact ⟨hl, by linarith, by linarith⟩

/-- Setting the block length from the budget gives the required ratio. -/
theorem ratio (k q d t : ℝ) (hk : 0 ≤ k) (ht : t ≤ q)
    (h : k*q < d) : k*t < d :=
  lt_of_le_of_lt (mul_le_mul_of_nonneg_left ht hk) h

/-- From sparse-coordinate counting to the product lower bound. -/
theorem budget (u v h q : ℝ) (hu : 0 < u)
    (hbound : h ≤ 2*u) (hq : 0 ≤ q) (hh : u*v ≤ h*q) : v ≤ 2*q := by
  apply le_of_mul_le_mul_left _ hu
  linarith [mul_le_mul_of_nonneg_right hbound hq]

#print axioms onFace
#print axioms mix
#print axioms payment
#print axioms segment
#print axioms ratio
#print axioms budget
end ExactVariation
