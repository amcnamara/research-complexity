import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum

namespace SupportLaws

/-- Loss when a product mask has t additional selected labels. -/
theorem shift (m h z t : ℝ) :
    m - (h + t*m) + z + t*h + (t*(t-1)/2)*m =
    m - h + z + t*h + t*(t-3)*m/2 := by ring

/-- Single large support in a cell pays a pair bill. -/
theorem pairBill (m h z b : ℝ) (hb : 0 < b)
    (floor : (b+1)*m ≤ b*h) (test : 0 ≤ m-h+z) :
    m ≤ b*z := by
  nlinarith [mul_nonneg hb.le test]

/-- Total exceptional mass is small, leaving a positive good part. -/
theorem goodMass (m bg bad total good : ℝ)
    (hm : 0 < m) (hbg : 0 ≤ bg) (he : bad ≤ m/100)
    (ht : total = m+bg) (hg : total = bad+good) :
    99*m/100 ≤ good ∧ 0 < good := by constructor <;> linarith

/-- Good supports can only cover this much of the independent part. -/
theorem menu (m bad n k : ℝ)
    (hm : 0 < m) (hk : 0 < k)
    (hb : bad ≤ m/100) (hu : (m-bad)*k ≤ n*m) :
    99*k/100 ≤ n := by
  by_contra! hc
  nlinarith [mul_pos (sub_pos.mpr hc) hm, mul_nonneg (sub_nonneg.mpr hb) hk.le]

/-- Weighted loss at one selected marker with at most one old label. -/
theorem marker (s : ℝ) (hs : s = 0 ∨ s = 1) :
    ((1+s)-1)*((1+s)-2)/2 = 0 := by
  rcases hs with rfl | rfl <;> norm_num

/-- Variance identity for the number of old labels conditional on marker. -/
theorem oldCount (d r u : ℝ) (hu : u^2 = u) :
    (d-r+(r-1)*u)^2 =
    d*(d-1)+(1-2*r)*d+r^2+2*(r-1)*d*u+(1-r^2)*u := by
  linear_combination (r-1)^2 * hu

#print axioms shift
#print axioms pairBill
#print axioms goodMass
#print axioms menu
#print axioms marker
#print axioms oldCount
end SupportLaws
