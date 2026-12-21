import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace HeaderReview

theorem crossing (a p t h : ℝ) (ha : a ≤ t) (hp : 0 ≤ h)
    (hs : h < 1) (hit : |p-t| ≤ h*a) :
    p/(1+h) ≤ t ∧ t ≤ p/(1-h) := by
  have h1 : 0 < 1+h := by linarith
  have h2 : 0 < 1-h := by linarith
  rw [div_le_iff₀ h1, le_div_iff₀ h2]
  have hh := mul_le_mul_of_nonneg_left ha hp
  rcases abs_le.mp hit with ⟨l,r⟩
  constructor <;> linarith

theorem width (h p : ℝ) (hp : 0 ≤ h) (hs : h < 1) :
    p/(1-h)-p/(1+h)=2*h*p/(1-h^2) := by
  have h1 : 0 < 1+h := by linarith
  have h2 : 0 < 1-h := by linarith
  have h3 : 0 < 1-h^2 := by nlinarith
  field_simp
  ring

theorem maximal (x y : ℝ) (h : 0 ≤ x) (h' : 0 ≤ y)
    (bound : x^2 ≤ 2*x*y) : x ≤ 2*y := by
  by_cases hx : x = 0
  · linarith
  · have : 0 < x := lt_of_le_of_ne h (Ne.symm hx)
    nlinarith

theorem twoCopies (a b : ℝ) : (a+b)^2 ≤ 2*(a^2+b^2) := by
  nlinarith [sq_nonneg (a-b)]

#print axioms crossing
#print axioms width
#print axioms maximal
#print axioms twoCopies
end HeaderReview
