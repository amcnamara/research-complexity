import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ProbeCenter

/-- Mix a putative response with a scaled opposite probe. -/
theorem center (s z y : ℝ) (hs : 0 < s)
    (h : s * z + (-s * y) = 0) : z = y := by
  have e : s * (z - y) = 0 := by linarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp e).resolve_left (ne_of_gt hs))

/-- Opposite signs leave zero residual on a tight face. -/
theorem opposite (ε u : ℝ) (he : 0 < ε)
    (h : 0 ≤ ε * u) (k : 0 ≤ ε * (-u)) : u = 0 := by
  have e : ε * u = 0 := by linarith
  exact (mul_eq_zero.mp e).resolve_left (ne_of_gt he)

/-- The slope constant in the reverse nonnegative factorization. -/
theorem payment (d c a v : ℝ) (hc : 0 ≤ c) (ha : 0 ≤ a)
    (h : -d ≤ c * (a * v)) (small : c*a ≤ 1) :
    0 ≤ d + (c * a) * v ∧ 0 ≤ c*a ∧ c*a ≤ 1 := by
  refine ⟨?_, mul_nonneg hc ha, small⟩
  rw [mul_assoc]
  linarith

/-- A bounded error in one binary lookup vanishes at unit mass. -/
theorem lookup (mass a z : ℝ) (h : |z-a| ≤ 1-mass) (e : mass = 1) :
    z = a := by
  have m := abs_le.mp h
  linarith

/-- A reversible perturbation of a point on a supporting hyperplane
    remains on it, provided both signs are feasible. -/
theorem tangent (δ b : ℝ) (hd : 0 < δ) (hp : 0 ≤ δ*b)
    (hn : 0 ≤ -δ*b) : b = 0 := by
  have h : δ*b = 0 := by linarith
  exact (mul_eq_zero.mp h).resolve_left (ne_of_gt hd)

#print axioms center
#print axioms opposite
#print axioms payment
#print axioms lookup
#print axioms tangent
end ProbeCenter
