import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace WideResidues

/-- Both children of a report split are charged to the same
remaining number of strict class refinements. -/
theorem reportTree (p h used r t left right : ℝ) (hp : 0 ≤ p) (hp' : p ≤ 1)
    (cost : h ≤ p*used*t)
    (l : left ≤ (r-used)*t) (w : right ≤ r*t) :
    h + p*left + (1-p)*right ≤ r*t := by
  have a := mul_le_mul_of_nonneg_left l hp
  have b := mul_le_mul_of_nonneg_left w (sub_nonneg.mpr hp')
  linarith

/-- A success removes 'size' input blocks. Conditional expected
entropy deficit on the children pays for all subsequent removals. -/
theorem inputTree (p rate size k kl kr l r : ℝ)
    (hp : 0 ≤ p) (hp' : p ≤ 1) (hs : 1 ≤ size)
    (charge : p*(rate*size - 1) + p*kl + (1-p)*kr ≤ k)
    (left : (rate-1)*l ≤ kl) (right : (rate-1)*r ≤ kr) :
    (rate-1)*(p*(size+l)+(1-p)*r) ≤ k := by
  have a := mul_le_mul_of_nonneg_left left hp
  have b := mul_le_mul_of_nonneg_left right (sub_nonneg.mpr hp')
  have c := mul_le_mul_of_nonneg_left hs hp
  linarith

/-- A pointwise relative residue estimate survives restricting
to any coset, uniformly in the number of points retained. -/
theorem restrictCoset (p q eps : ℝ) (ep : 0 ≤ eps) (small : eps ≤ 1/2)
    (ap : 1-eps ≤ p) (bp : p ≤ 1+eps)
    (aq : 1-eps ≤ q) (bq : q ≤ 1+eps) :
    |p/q-1| ≤ 4*eps := by
  have hq : 0 < q := by linarith
  have h := mul_le_mul_of_nonneg_left (show 1/2 ≤ q by linarith) ep
  rw [abs_le, le_sub_iff_add_le, sub_le_iff_le_add, le_div_iff₀ hq, div_le_iff₀ hq]
  constructor <;> linarith

#print axioms reportTree
#print axioms inputTree
#print axioms restrictCoset
end WideResidues
