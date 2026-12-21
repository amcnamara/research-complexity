import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace RareReplacement

theorem nonrare (u q d : ℝ) (hq : 0 < q) :
    (u-q)*(u-q-2*d-d^2/q) = (u-q-d)^2-u*d^2/q := by
  field_simp
  ring

theorem geometric (q d : ℝ) (hq : 0 < q) :
    q*(q+2*d+d^2/q) = (q+d)^2 := by
  field_simp
  ring

theorem posterior (a b c : ℝ) (ha : 0 ≤ a) (hb : 0 < b)
    (hc : 0 ≤ c) (h : 4*b^2 ≤ 5*a*c) :
    4*b/(15*a+4*b+c) ≤ 3/8 := by
  have hu : 20*b ≤ 3*(15*a+c) := by
    by_contra! hj
    have hv := mul_self_lt_mul_self (show 0 ≤ 3*(15*a+c) by linarith) hj
    nlinarith [sq_nonneg (15*a-c), sq_nonneg b]
  apply (div_le_iff₀ (by linarith : 0 < 15*a+4*b+c)).mpr
  linarith

theorem score (r p : ℝ) (hr : 1/2 ≤ r) (hp : 20/31 ≤ p) :
    1/8 < r*(p-3/8) := by nlinarith

theorem orientation (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) (hz : 0 < x+y) :
    min x y / 4 ≤ x*y/(2*(x+y)) := by
  apply (le_div_iff₀ (by linarith : 0 < 2*(x+y))).mpr
  rcases le_total x y with h|h
  · rw [min_eq_left h]
    nlinarith
  · rw [min_eq_right h]
    nlinarith

#print axioms nonrare
#print axioms geometric
#print axioms posterior
#print axioms score
#print axioms orientation

end RareReplacement
