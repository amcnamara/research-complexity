import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MarkedTie

/-- The three winners have equal scores, the fourth has strictly lower
    score, and the displayed first singleton is scaled by (Q+1)/Q.
    Multiply scores by Q to use integer arithmetic. -/
theorem radius {Q a b c : ℤ} (hQ : 0 < Q)
    (ten : (Q+1)*a + Q*c = 0) (eleven : (Q+1)*a + Q*b = 0)
    (lost : Q*b + Q*c < 0) : b = c ∧ Q+1 ≤ -b := by
  have same : b = c := mul_left_cancel₀ hQ.ne' (by linarith : Q*b = Q*c)
  subst c
  have pos : 0 < -b := by
    by_contra! hn
    have nn : 0 ≤ b := by omega
    linarith [mul_nonneg hQ.le nn]
  have eq : -b = (Q+1)*(-b-a) := by linarith
  have lower : 1 ≤ -b-a := by
    by_contra! hn
    have nonpos : -b-a ≤ 0 := by omega
    have h := mul_nonpos_of_nonneg_of_nonpos (show 0 ≤ Q+1 by omega) nonpos
    linarith
  exact ⟨rfl, by nlinarith⟩

/-- Affine outputs have zero second difference at three collinear prices.
    The true matching support has second difference 4 * amplitude. -/
theorem matching {amplitude error plus minus zero : ℝ}
    (aff : plus + minus = 2*zero)
    (hplus : 2*amplitude - error ≤ plus)
    (hminus : 2*amplitude - error ≤ minus)
    (horigin : zero ≤ error) : amplitude ≤ error := by
  linarith

#print axioms radius
#print axioms matching

end MarkedTie

namespace MarkedTie

/-- A single forbidden pattern forces an integral reciprocal price to be
    negative, assuming the alternating-difference identity. -/
theorem negative {best lost price : ℤ} (h : lost < best)
    (table : best + best - best - lost = -2*price) :
    price ≤ -1 := by
  omega

/-- Only the sum of the affected reciprocal prices and one cut price
    enter the exchange of two tied winners. -/
theorem exchange {cut sum lower left right best : ℤ}
    (a : left < best) (b : right < best)
    (change : left + right - 2*best = 2*cut - 2*sum)
    (debt : sum ≤ -lower) : lower + 1 ≤ -cut := by
  omega

/-- Stability under approximate face scores. A single mixed difference
    using the whole left group avoids a factor for the number of terms. -/
theorem stable {cut sum lower err left right best : ℝ}
    (a : left ≤ best + err) (b : right ≤ best + err)
    {old₁ old₂ : ℝ} (u : best - err ≤ old₁) (v : best - err ≤ old₂)
    (change : left + right - old₁ - old₂ = 2*cut - 2*sum)
    (mixed : 2*lower - 4*err ≤ -2*sum) : lower - 4*err ≤ -cut := by
  linarith

#print axioms negative
#print axioms exchange
#print axioms stable

end MarkedTie
