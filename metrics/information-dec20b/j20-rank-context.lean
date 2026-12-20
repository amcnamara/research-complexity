import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace PublicContext

/-- Consequence of prefix domination for the integrated cube. -/
theorem cubeRatio (p q h : ℝ) (hp : 0 ≤ p) (hq : 0 < q) (hh : q ≤ 2*h) :
    p^3 / h^2 ≤ 4*(p^3 / q^2) := by
  have ph : 0 < h := by linarith
  rw [← mul_div_assoc]
  apply (div_le_div_iff₀ (pow_pos ph 2) (pow_pos hq 2)).mpr
  have aq : q^2 ≤ 4*h^2 := by nlinarith
  nlinarith [mul_le_mul_of_nonneg_left aq (pow_nonneg hp 3)]

/-- Cauchy after the clipping estimate gives a squared upper bound. -/
theorem paired (x b V z : ℝ) (hb : 0 ≤ b) (hV : 0 < V)
    (cauchy : x^2 ≤ V*z) (budget : z ≤ b^2/V) : x ≤ b := by
  have h := (le_div_iff₀ hV).mp budget
  nlinarith

/-- Orthogonal error plus bias at a single cut. -/
theorem oneCut (x y b t : ℝ) (u : x^2 ≤ b) (v : y^2 ≤ b)
    (err : t ≤ (x+y)^2) : t ≤ 4*b := by nlinarith [sq_nonneg (x-y)]

/-- Select by signed event discrepancies on two complementary events. -/
theorem compare (eta g a b m : ℝ) (hg : g ≤ eta / 10)
    (ha : a ≤ g + 3*eta/10) (hb : b ≤ g + 3*eta/10) (hm : m ≤ g + a + b)
    (pos : 0 ≤ eta) : m ≤ eta := by linarith

#print axioms cubeRatio
#print axioms paired
#print axioms oneCut
#print axioms compare
end PublicContext
