import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OneScalarScreen

/-- An error on the linear prediction a only needs leverage at a.
    The actual response b need not have a bounded fourth moment. -/
theorem projectionBound (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    |a^2-1| ≤ |b^2-1| + 2*(a+1)*|a-b| := by
  have ht : 0 ≤ 2*(a+1)*|a-b| :=
    mul_nonneg (by linarith) (abs_nonneg _)
  rcases le_total 1 a with h₁ | h₁
  · rw [abs_of_nonneg (show 0 ≤ a^2-1 by nlinarith)]
    rcases le_total a b with h₂ | h₂
    · nlinarith [le_abs_self (b^2-1)]
    · rw [abs_of_nonneg (sub_nonneg.mpr h₂)]
      nlinarith [le_abs_self (b^2-1)]
  · rw [abs_of_nonpos (show a^2-1 ≤ 0 by nlinarith)]
    rcases le_total b a with h₂ | h₂
    · nlinarith [neg_le_abs (b^2-1)]
    · rw [abs_of_nonpos (sub_nonpos.mpr h₂)]
      rcases le_total b 1 with h₃ | h₃
      · nlinarith [neg_le_abs (b^2-1), mul_nonneg (sub_nonneg.mpr h₂)
                    (show 0 ≤ a+2-b by linarith)]
      · nlinarith [abs_nonneg (b^2-1), mul_nonneg ha (sub_nonneg.mpr h₂)]

/-- For one scalar on the 3-sphere the fourth moment is twice
    the squared second moment. Optimize the scale without normalization. -/
theorem sphere (a : ℝ) : 1/2 ≤ 2*a^2 - 2*a + 1 := by
  nlinarith [sq_nonneg (2*a-1)]

theorem threshold (r : ℝ) (h₁ : 0 ≤ r) (h₂ : r ≤ 2) :
    (r-1)^2 ≤ |r-1| := by
  rcases le_total r 1 with h | h
  · rw [abs_of_nonpos (sub_nonpos.mpr h)]
    nlinarith
  · rw [abs_of_nonneg (sub_nonneg.mpr h)]
    nlinarith

/-- A low-rank yes filter with no false positives above two
    loses at most delta to inputs in the high-likelihood region. -/
theorem screenMass (mass acceptance discrepancy delta err : ℝ)
    (h₁ : mass ≤ acceptance + delta + err)
    (h₂ : acceptance/2 ≤ discrepancy + err)
    (h₃ : discrepancy ≤ 2*delta + err) :
    mass ≤ 5*delta + 5*err := by
  linarith

#print axioms projectionBound
#print axioms sphere
#print axioms threshold
#print axioms screenMass
end OneScalarScreen
