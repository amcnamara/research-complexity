import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace SeedEnvelope

/-- Compare the sum of both internal conditional informations to the
joint information, with one wrong-direction charge per message. -/
theorem internal (f r ext j leakage holes : ℝ)
    (step : f+r = ext+j+leakage-holes) (nonneg : 0 ≤ holes) :
    f+r ≤ ext+j+leakage := by
  linarith

/-- All single-letter quantities are scaled by the block length. -/
theorem total (F R C f r c x y o j ell ext path d : ℝ)
    (forward : F ≤ f+x) (reverse : R ≤ r+y)
    (report : C ≤ c+o)
    (joint : f+r ≤ ext+j+ell) (chain : ext+c ≤ path)
    (cost1 : x+j+ell ≤ d) (cost2 : y+o ≤ d) :
    F+R+C ≤ path+2*d := by
  linarith

/-- The total-rate weight multiplies the two input rewards and the
decoder entropy. The actual decoder may have gained entropy by averaging. -/
theorem reward (a b c X S Z F R C decoder f r t : ℝ)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c)
    (hf : F ≤ f) (hr : R ≤ r) (ht : F+R+C ≤ t)
    (hd : Z-C ≤ decoder) :
    (a+c)*X+(b+c)*S+c*Z-(a*f+b*r+c*t) ≤
      (a+c)*(X-F)+(b+c)*(S-R)+c*decoder := by
  linarith only [mul_le_mul_of_nonneg_left hf ha, mul_le_mul_of_nonneg_left hr hb,
    mul_le_mul_of_nonneg_left ht hc, mul_le_mul_of_nonneg_left hd hc]

#print axioms internal
#print axioms total
#print axioms reward
end SeedEnvelope
