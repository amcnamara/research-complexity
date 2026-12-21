import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp

namespace TagReview

/-- Real projector onto (-y,x) via I, Z, X. -/
theorem score (x y a b c d : ℝ) (hv : x^2+y^2=1) :
    (a*c+b*d+(y^2-x^2)*(a*c-b*d)-2*x*y*(a*d+b*c))/2 =
    (x*b-y*a)*(x*d-y*c) := by
  linear_combination -(a*c+b*d)/2 * hv

theorem kills (x y c d : ℝ) : (x*y-y*x)*(x*d-y*c)=0 := by ring

theorem normalize (a b : ℝ) (ha : a ≠ 0) (hb : b ≠ 0) :
    (a*b)⁻¹*a*b=1 := by field_simp

/-- Cross term in a coherent two-sector expectation. -/
theorem leakage (p u v : ℝ) (hu : u^2 = p) (hv : v^2 = 1-p)
    : (2*u*v)^2 ≤ 4*(1-p) := by
  calc
    _ = 4*p*(1-p) := by rw [← hv, ← hu]; ring
    _ ≤ _ := by nlinarith [sq_nonneg (1-p)]

#print axioms score
#print axioms kills
#print axioms normalize
#print axioms leakage
end TagReview
