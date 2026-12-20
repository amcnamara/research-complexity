import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ReceiverVariance

/-- Concavity follows by averaging this identity on the correlation table. -/
theorem mix (x y p : ℝ) :
    1-(p*x+(1-p)*y)^2 =
    p*(1-x^2)+(1-p)*(1-y^2)+p*(1-p)*(x-y)^2 := by ring

/-- a is the probe amplitude, b its cosine and k the weighted
    response norm. The input vectors already lost at most δ. -/
theorem probe (a b k δ : ℝ) (amp : a*k=4*δ)
    (loss : a^2 ≤ δ) (large : 1/2 ≤ b) :
    δ ≤ -δ + 2*b*a*k - 2*a^2 := by
  have h : 0 ≤ δ := (sq_nonneg a).trans loss
  nlinarith only [loss, mul_nonneg (sub_nonneg.mpr large) h,
    congrArg (fun t : ℝ => b*t) amp]

/-- The compression lower bound at the actual deficit yields the
    requested scale at δ. The log factor can be absorbed into T. -/
theorem compress (δ d T m V : ℝ) (pos : 0 < δ) (hd : 0 ≤ d)
    (ht : 0 ≤ T)
    (mass : δ*m ≤ (δ+d)*V) (score : (δ+d)^2 ≤ T*m) :
    δ^2 ≤ T*V := by
  have aux : (δ+d)*δ ≤ T*V := by
    apply le_of_mul_le_mul_left _ (add_pos_of_pos_of_nonneg pos hd)
    nlinarith only [mul_le_mul_of_nonneg_left mass ht,
      mul_le_mul_of_nonneg_left score pos.le]
  nlinarith only [aux,mul_nonneg pos.le hd]

#print axioms mix
#print axioms probe
#print axioms compress
end ReceiverVariance
