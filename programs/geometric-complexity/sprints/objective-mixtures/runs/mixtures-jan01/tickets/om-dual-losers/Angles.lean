import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace DirectAngles

/-- On the face a tight word and its deficit have the same scale. -/
theorem restrict (t g m v a c z : ℝ) :
    t*g + m*((1-t)*v+t*a-((1-t)*v+t*z)) + c =
        t*(g+m*(a-z)) + c := by ring

theorem extend (g m a b z : ℝ) :
    (g+m*(b-z)) + m*(a-b) = g+m*(a-z) := by ring

/-- Nonzero difference of integer multiples conflicts with contraction. -/
theorem exactAnchor (D C e : ℝ) (hc : D < C)
    (ha : C*|e| ≤ 1) (hi : e ≠ 0 → 1 ≤ D*|e|) : e = 0 := by
  by_contra hn
  linarith [hi hn, mul_lt_mul_of_pos_right hc (abs_pos.mpr hn)]

theorem angular (q u a t x v : ℝ) (he : v = q*u) :
    q*(u+t*x)-(1+t*a)*v = q*t*(x-a*u) := by rw [he]; ring

theorem box (x a v : ℝ) (hx : 0 ≤ x) (hx' : x ≤ 1)
    (ha : 0 ≤ a) (ha' : a ≤ 1) (hv : 0 ≤ v) (hv' : v ≤ 1) :
    |x-a*v| ≤ 1 := by
  have hu := mul_le_mul_of_nonneg_left hv' ha
  rw [abs_le]
  constructor <;> linarith [mul_nonneg ha hv]

/-- Eliminate the shear column in the determinant before counting suffixes. -/
theorem shear (x y a b u : ℝ) :
    a*(y-b*u)-b*(x-a*u)=a*y-b*x := by ring

#print axioms restrict
#print axioms extend
#print axioms exactAnchor
#print axioms angular
#print axioms box
#print axioms shear
end DirectAngles
