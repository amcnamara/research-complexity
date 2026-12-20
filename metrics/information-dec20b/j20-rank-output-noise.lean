import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OutputNoise

/-- Test (5) against any dual nonnegative functional. b is the unnormalized
    value, z the value after dividing by the observation probability p. -/
theorem normalize (b z p c u : ℝ) (hz : 0 ≤ z)
    (he : b = p*z) (hp : c ≤ p) (hp' : p ≤ 1)
    (hl : c*u ≤ b) (hu : b ≤ u) :
    c*u ≤ z ∧ c*z ≤ u := by
  constructor
  · nlinarith only [hl, he, mul_le_mul_of_nonneg_right hp' hz]
  · nlinarith only [hu, he, mul_le_mul_of_nonneg_right hp hz]

/-- Testing both containment statements in (6) against the same functional. -/
theorem surround (z c u s : ℝ) (hc : 0 ≤ c) (hc' : c ≤ 1)
    (hu : 0 ≤ u) (hz : 0 ≤ z) (hs : 0 ≤ u+s)
    (hl : c*u ≤ z) (hh : c*z ≤ u) :
    0 ≤ z + c*s ∧ 0 ≤ u + c*(z-u) ∧ 0 ≤ u - c*(z-u) := by
  refine ⟨?_, ?_, ?_⟩
  · nlinarith only [hl, mul_nonneg hc hs]
  · nlinarith only [mul_nonneg hc hz, mul_le_mul_of_nonneg_right hc' hu]
  · nlinarith only [hh, mul_nonneg hc hu]

/-- Noise can be charged within a single event instead of on the entire word. -/
theorem bridge (a b e p t : ℝ) (hp : p ≤ a) (h : a-b ≤ e)
    (he : e ≤ p*t/4) (ht : t ≤ 1) (hp' : 0 ≤ p) :
    p/2 ≤ b ∧ 2*e ≤ p*t/2 := by
  constructor
  · nlinarith only [hp,h,he,hp',mul_le_mul_of_nonneg_left ht hp']
  · linarith only [he]

theorem discount (b p t : ℝ) (h : p/2 ≤ b) :
    b*(1-t^2/4) + (1-b) ≤ 1-p*t^2/8 := by
  nlinarith only [mul_le_mul_of_nonneg_right h (sq_nonneg t)]

#print axioms normalize
#print axioms surround
#print axioms bridge
#print axioms discount
end OutputNoise
