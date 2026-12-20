import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace RareSection
open Finset

/-- The target weights are restricted to the thin strips. The proposal
    weights still include leakage on each of the selected exterior values. -/
theorem extract {ι : Type*} (s : Finset ι)
    (p q r c : ι → ℝ) (b δ : ℝ) (hb : 0 < b) (hd : 0 < δ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (hq : ∀ i ∈ s, 0 ≤ q i)
    (hm : ∀ i ∈ s, c i ≤ min (p i) (q i))
    (hr : ∀ i ∈ s, c i ≤ (p i + q i) * r i)
    (budget : ∑ i ∈ s, (p i + q i) ≤ 4*b)
    (retain : δ*b/2 ≤ ∑ i ∈ s, c i) :
    ∃ i ∈ s, 0 < p i ∧ 0 < q i ∧ δ/10 ≤ r i := by
  by_contra! none
  have h : ∀ i ∈ s, c i ≤ (p i + q i) * (δ/10) := by
    intro i hi
    by_cases hpos : 0 < c i
    · have hmin := hpos.trans_le (hm i hi)
      exact (hr i hi).trans (mul_le_mul_of_nonneg_left
        (none i hi (lt_min_iff.mp hmin).1 (lt_min_iff.mp hmin).2).le
        (add_nonneg (hp i hi) (hq i hi)))
    · exact (le_of_not_gt hpos).trans
        (mul_nonneg (add_nonneg (hp i hi) (hq i hi)) (by linarith))
  have hsum := retain.trans (sum_le_sum h)
  rw [← sum_mul] at hsum
  have hu := hsum.trans (mul_le_mul_of_nonneg_right budget (show 0 ≤ δ/10 by linarith))
  nlinarith [mul_pos hd hb]

/-- Dominant binomial coefficient at 2 vs 0. -/
theorem shift (p q k : ℝ) (hk : 0 < k) (hp : 0 < p)
    (h : (2*k+1)*q=2*k*p) : q/p = 1 - 1/(2*k+1) := by
  rw [div_eq_iff hp.ne']
  have hx : 0 < 2*k+1 := by linarith
  have hh := (div_mul_cancel₀ (1 : ℝ) hx.ne')
  apply mul_left_cancel₀ hx.ne'
  linarith [congrArg (fun z : ℝ => z*p) hh]

#print axioms extract
#print axioms shift
end RareSection
