import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace ChannelSupport

/-- A pair and the reversed pair have observations of equal likelihood.
    One missing transition kills both cross likelihoods. -/
theorem certify (a b c z : ℝ) (ha : 0 < a) (hb : 0 < b) (hz : z = 0) :
    0 < a*b ∧ b*a = a*b ∧ z*c = 0 ∧ c*z = 0 := by
  exact ⟨mul_pos ha hb, mul_comm _ _, by rw [hz, zero_mul], by rw [hz, mul_zero]⟩

/-- The entries of the probability root are ordered by the two chosen
    indicators, each oriented toward hidden bit zero. The last two premises
    are the trace and determinant identities for squared singular values. -/
theorem copyGap (u v w z a b c d t s r : ℝ)
    (ht : 0 < t) (hu : t ≤ u-v) (hw : t ≤ w-z)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) (hd : 0 ≤ d)
    (h11 : a^2 = (u*w + v*z)/2)
    (h10 : b^2 = (u*(1-w) + v*(1-z))/2)
    (h01 : c^2 = ((1-u)*w + (1-v)*z)/2)
    (h00 : d^2 = ((1-u)*(1-w) + (1-v)*(1-z))/2)
    (hr : 0 ≤ r) (htrace : s+r = 1) (hdet : s*r = (a*d-b*c)^2) :
    s ≤ 1 - t^4/4 := by
  have mass : a^2+b^2+c^2+d^2 = 1 := by linarith only [h11,h10,h01,h00]
  have upper : a*d+b*c ≤ 1/2 := by
    linarith only [mass, sq_nonneg (a-d), sq_nonneg (b-c)]
  have cov : (a*d-b*c)*(a*d+b*c) = (u-v)*(w-z)/4 := by
    rw [mul_comm (a*d-b*c), ← sq_sub_sq, mul_pow, mul_pow, h11, h00, h10, h01]
    ring
  have bound := mul_le_mul hu hw ht.le (ht.le.trans hu)
  have pos : 0 ≤ a*d-b*c := by
    apply le_of_not_gt
    intro hn0
    have hn := mul_nonpos_of_nonpos_of_nonneg hn0.le
      (add_nonneg (mul_nonneg ha hd) (mul_nonneg hb hc))
    linarith only [hn, cov, bound, mul_pos ht ht]
  have root : t^2/2 ≤ a*d-b*c := by
    linarith only [cov, bound, mul_le_mul_of_nonneg_left upper pos]
  have loss := mul_le_mul root root (by positivity) pos
  have aux : s*r ≤ 1*r :=
    mul_le_mul_of_nonneg_right (by linarith only [htrace, hr]) hr
  linarith only [aux, htrace, loss, hdet]

#print axioms certify
#print axioms copyGap
end ChannelSupport
