import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace PrefixCheck

/-- Scalar Hellinger estimate including an empty child. -/
theorem tangent (a : ℝ) (ha : 0 ≤ a) :
    2*a*(a-1) ≤ a^2 * Real.log (a^2) := by
  rcases ha.eq_or_lt with h | hp
  · subst a
    simp
  rw [Real.log_pow]
  have h := Real.log_le_sub_one_of_pos (inv_pos.mpr hp)
  rw [Real.log_inv] at h
  have h' := mul_le_mul_of_nonneg_left h hp.le
  rw [mul_sub, mul_inv_cancel₀ hp.ne'] at h'
  push_cast
  linarith [mul_le_mul_of_nonneg_left h' hp.le]

/-- If a² and b² are twice the two conditional probabilities then
    the squared bias is bounded by four times the binary divergence. -/
theorem split (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (h : a^2+b^2=2) :
    ((a^2-b^2)/2)^2 ≤ 4*((a^2*Real.log (a^2)+b^2*Real.log (b^2))/2) := by
  have hi : (a+b)^2 ≤ 4 := by linarith [sq_nonneg (a-b)]
  have hj := mul_le_mul_of_nonneg_right hi (sq_nonneg (a-b))
  linarith [tangent a ha, tangent b hb, sq_nonneg (a+b-2)]

/-- The centered likelihood telescopes for either prescribed sign. -/
theorem coin (p L : ℝ) (hp : 0 < p) (hq : p < 1) :
    p*(L/p)+(1-p)*0 = L ∧ p*0+(1-p)*(L/(1-p)) = L := by
  have hk : 0 < 1-p := by linarith
  constructor <;> field_simp

#print axioms tangent
#print axioms split
#print axioms coin
end PrefixCheck
