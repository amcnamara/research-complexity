import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace HarmonicBand

theorem transfer (p angle pi : ℝ) (hp : 3/5 ≤ p)
    (ha : angle ≤ 102/1000) (hpi : 3 ≤ pi) :
    angle/(pi*p) < 6/100 := by
  have w : 9/5 ≤ pi*p := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hpi) (sub_nonneg.mpr hp)]
  apply (div_lt_iff₀ (show 0 < pi*p by linarith)).mpr
  linarith

theorem noiseCharge (p : ℝ) (hp : 3/5 ≤ p) :
    (10^4 * (2*(1/4000:ℝ)^2 + (1/4000:ℝ)^4) + 2/100)/p < 4/100 := by
  apply (div_lt_iff₀ (show 0 < p by linarith)).mpr
  norm_num
  linarith

theorem fixedTolerance (p e f : ℝ) (hu : p ≤ 3/4)
    (he : e ≤ 6/100) (hf : f ≤ 4/100) :
    e + f + 1/64 < 1/8 ∧ 1/8 < 1-p-e := by
  constructor <;> linarith

#print axioms transfer
#print axioms noiseCharge
#print axioms fixedTolerance
end HarmonicBand
