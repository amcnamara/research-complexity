import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace RangeProposals

-- l and a+h are the observed extremes after subtracting the minimum noise.
-- a*x+y is any observed coordinate. Avoid division in the circuit.
theorem rounded (x a q d l h y : ℝ) (hx : 0 ≤ x) (hx1 : x ≤ 1)
    (hq : 0 ≤ q) (hl : 0 ≤ l) (hld : l ≤ d) (hh : 0 ≤ h) (hhd : h ≤ d)
    (hy : 0 ≤ y) (hyd : y ≤ d) (hgap : (2*q+1)*d < a) :
    let span := a+h-l
    let scaled := 2*q*(a*x+y-l)
    0 < span ∧ (2*q*x-1)*span < scaled ∧ scaled < (2*q*x+1)*span := by
  have cx : 0 ≤ (1-x)*l + x*h :=
    add_nonneg (mul_nonneg (sub_nonneg.mpr hx1) hl) (mul_nonneg hx hh)
  have cb : (1-x)*l + x*h ≤ d := by
    have u := mul_le_mul_of_nonneg_left hld (sub_nonneg.mpr hx1)
    have v := mul_le_mul_of_nonneg_left hhd hx
    linarith
  have low := mul_le_mul_of_nonneg_left (show (1-x)*l + x*h - y ≤ d by linarith) hq
  have high := mul_le_mul_of_nonneg_left (show y - ((1-x)*l + x*h) ≤ d by linarith) hq
  have gap : 2*q*d < a+h-l := by linarith
  dsimp only
  refine ⟨?_, ?_, ?_⟩
  · linarith [mul_nonneg hq (hy.trans hyd)]
  · linarith only [gap, low]
  · linarith only [gap, high]

#print axioms rounded
end RangeProposals
