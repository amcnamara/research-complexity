import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Even-moment growth for the difference of two copies of a log likelihood. -/
namespace ScoreReview
open Finset
variable {ι : Type*} [Fintype ι]

noncomputable def moment (p z : ι → ℝ) (k : ℕ) := ∑ i, p i * z i ^ k

theorem grow (p z : ι → ℝ) (hp : ∀ i, 0 ≤ p i) (hz : ∀ i, 0 ≤ z i)
    (a : ℝ) (ha : 0 ≤ a)
    (base : a * moment p z 1 ≤ moment p z 2) (k : ℕ) :
    a * moment p z (k+1) ≤ moment p z (k+2) := by
  induction k with
  | zero => exact base
  | succ k ih =>
    have point (i : ι) :
        a * (p i * z i^(k+2) - a * (p i * z i^(k+1))) ≤
          p i * z i^(k+3) - a * (p i * z i^(k+2)) := by
      have h := mul_nonneg (mul_nonneg (hp i) (pow_nonneg (hz i) (k+1))) (sq_nonneg (z i-a))
      rw [pow_succ _ (k+2), pow_succ _ (k+1)]
      linarith only [h]
    have h := sum_le_sum (s := univ) fun i _ => point i
    simp only [← mul_sum, sum_sub_distrib] at h
    change a * (moment p z (k+2) - a * moment p z (k+1)) ≤
      moment p z (k+3) - a * moment p z (k+2) at h
    exact sub_nonneg.mp ((mul_nonneg ha (sub_nonneg.mpr ih)).trans h)

theorem allMoments (p z : ι → ℝ) (hp : ∀ i, 0 ≤ p i) (hz : ∀ i, 0 ≤ z i)
    (v : ℝ) (hv : 0 ≤ v)
    (second : moment p z 1 = 2*v) (fourth : 8*v^2 ≤ moment p z 2) (k : ℕ) :
    (4*v)^(k+1) ≤ 2 * moment p z (k+1) := by
  have base : 4*v * moment p z 1 ≤ moment p z 2 := by rw [second]; linarith
  have h : 0 ≤ 4*v := by linarith
  induction k with
  | zero => rw [second, pow_one]; linarith
  | succ k ih =>
    rw [pow_succ _ (k+1)]
    linarith only [mul_le_mul_of_nonneg_right ih h, grow p z hp hz (4*v) h base k]

#print axioms ScoreReview.grow
#print axioms ScoreReview.allMoments
end ScoreReview
