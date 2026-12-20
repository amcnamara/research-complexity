import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace PrefixSketch

/-- Averaging the tilt at an off-path node, conditional on the ancestors. -/
theorem cancel (p k : ℝ) :
    p*(1+k*(1-p)) + (1-p)*(1+k*(0-p)) = 1 := by ring

/-- The signed relative derivative of the chosen transition. -/
theorem step (p L : ℝ) (hp : 0 < p) :
    L*(1-p)/p = L/p - L := by field_simp; ring

/-- Prefix sum scaled by the match probability before the next test. -/
theorem match_step (p a d : ℝ) (hp : 0 < p) :
    p * (a + (1/p-1)*d) = p*a + (1-p)*d := by field_simp; ring

theorem stop_cost (s p a d : ℝ) (hs : 0 < s) :
    s*(1-p)*|(a-d)/s| = (1-p)*|a-d| := by
  rw [abs_div, abs_of_pos hs]
  field_simp; ring

/-- Two consecutive stop deficits pay for the directional change. -/
theorem variation (p a d e : ℝ) (hp : 0 ≤ p) (hp' : p ≤ 1) :
    |e-d| ≤ |a-d| + |(p*a + (1-p)*d)-e| := by
  have hu : |(p*a+(1-p)*d)-d| ≤ |a-d| := by
    rw [show p*a+(1-p)*d-d=p*(a-d) by ring, abs_mul, abs_of_nonneg hp]
    exact mul_le_of_le_one_left (abs_nonneg _) hp'
  have hv := abs_sub_le e (p*a+(1-p)*d) d
  rw [abs_sub_comm e (p*a+(1-p)*d)] at hv
  linarith

/-- Square-function bound underlying the tag fourth moment. -/
theorem fourth (a b : ℝ) :
    ((a+b)^4 + (a-b)^4)/2 ≤ (a^2+3*b^2)^2 := by
  nlinarith [sq_nonneg (b^2)]

#print axioms cancel
#print axioms step
#print axioms match_step
#print axioms stop_cost
#print axioms variation
#print axioms fourth
end PrefixSketch
