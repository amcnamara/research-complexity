import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace RigidColumns

/-- Two opposite moves preserving a feature also preserve it at the endpoints. -/
theorem feature {I : Type*} [Fintype I] (m h f : I → ℝ)
    (hz : ∑ i, h i * f i = 0) (a : ℝ) :
    ∑ i, (m i + a*h i) * f i = ∑ i, m i * f i := by
  simp_rw [add_mul, mul_assoc a, Finset.sum_add_distrib, ← Finset.mul_sum, hz]
  ring

/-- Opposite exhausted moves give a barycenter identity on each atom. -/
theorem restore (m h a b : ℝ) (ha : 0 < a) (hb : 0 < b) :
    b / (a+b) * (m+a*h) + a / (a+b) * (m-b*h) = m := by
  have hx : (a+b) ≠ 0 := by linarith
  apply mul_right_cancel₀ hx
  rw [add_mul, mul_right_comm _ (m+a*h), mul_right_comm _ (m-b*h),
      div_mul_cancel₀ _ hx, div_mul_cancel₀ _ hx]
  ring

/-- Zero disagreement with a tag on a positive atom forces the advertised bit. -/
theorem read_tag (x z : ℝ) (hx : x*x = x) (hz : z*z = z)
    (he : x+z-2*x*z = 0) : x = z := by
  have h : (x-z)^2 = 0 := by linarith
  nlinarith

#print axioms feature
#print axioms restore
#print axioms read_tag

end RigidColumns
