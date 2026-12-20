import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace ValueLottery

/-- Even selecting which answer to give after seeing both records
    cannot beat the probability that at least one MAP guess is correct. -/
theorem choice (p q : ℝ) (p0 : 0 ≤ p) (q0 : 0 ≤ q)
    (p1 : p ≤ 1) (q1 : q ≤ 1) :
    max p q ≤ 1 - (1-p)*(1-q) := by
  apply max_le
  · linarith [mul_nonneg (sub_nonneg.mpr p1) q0]
  · linarith [mul_nonneg (sub_nonneg.mpr q1) p0]

/-- Limiting per-class errors for a single experiment at the tie prior. -/
theorem obstruction (x y : ℝ)
    (xx : x*x ≤ 1) (yy : y*y ≤ 1) (xy : x*y ≤ 2374/2387) :
    35719 < 2000*(177/10 + (422499/14360)*(2-x-y))-1 := by
  have hx : x ≤ 1 := by nlinarith [sq_nonneg (1-x)]
  have hy : y ≤ 1 := by nlinarith [sq_nonneg (1-y)]
  linarith [mul_nonneg (sub_nonneg.mpr hx) (sub_nonneg.mpr hy)]

/-- For every class proportion, one endpoint or BOTH lottery branches
    are within the specified cap before the possible extra class bit. -/
theorem cover (a b : ℝ) (weights : 1023*a+413*b = 422499/10) :
    (13/2387)*a ≤ 159/1000 ∨ (13/2387)*b ≤ 159/1000 ∨
    ((a+b)/500 + (a-b)/25 ≤ 159/1000 ∧
     (a+b)/500 + (b-a)/25 ≤ 159/1000) := by
  by_cases h : a-b ≥ 4/5
  · right; left; linarith
  by_cases k : b-a ≥ 4/5
  · left; linarith
  right; right; constructor <;> linarith

#print axioms choice
#print axioms obstruction
#print axioms cover

end ValueLottery
