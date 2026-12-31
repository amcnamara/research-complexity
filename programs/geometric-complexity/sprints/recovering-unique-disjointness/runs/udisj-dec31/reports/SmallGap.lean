import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace SmallGap

/-- The degree-four lower estimate on cosh already clears the exponent. -/
theorem rate : (8 : ℚ) < (1 + (668/1000)^2/2 + (668/1000)^4/24)^10 := by
  norm_num

/-- Entry bounds for one common column, including negative motion. -/
theorem levels (lo hi gap disj hit δ ω : ℝ) (hlo : 1-2*δ ≤ lo)
    (hhi : hi ≤ 1+2*δ) (hl : lo ≤ hi)
    (hg : 0 ≤ gap) (hw : gap ≤ ω)
    (hd : disj ≤ δ) (ht : 1-2*δ ≤ hit)
    (hs : δ ≤ 1/1000) (ho : ω ≤ 1/198) :
    1-3*δ ≤ hi+gap-disj ∧ hi+gap-hit ≤ (1-3*δ)/100 := by
  constructor <;> linarith

/-- Reoptimization of the exact prices after paying the partial inequalities. -/
theorem exactBound (t p e δ ω pieces blocks : ℝ)
    (hd : 0 ≤ δ) (hbig : t-p ≤ blocks)
    (hs : t-2*p+e ≤ 1+2*δ+ω)
    (hp : -e ≤ δ*(pieces+t+p))
    (hb : δ*(pieces+3*blocks)+ω ≤ 1/99) :
    t-2*p ≤ 1+1/99 := by
  by_contra hbad
  have hgood : 1+1/99 < t-2*p := lt_of_not_ge hbad
  nlinarith [mul_nonneg hd (sub_nonneg.mpr hbig),
    mul_nonneg hd (show 0 ≤ t-2*p-1 by linarith)]

#print axioms rate
#print axioms levels
#print axioms exactBound
end SmallGap
