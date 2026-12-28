import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- From the centered spectrum to count moments. Use actual finite sums,
   without silently changing the law of positions to independent draws. -/
namespace MovingMoments
open Finset

-- x: nonconstant Walsh coefficients of an indicator, e: shift multipliers.
theorem spectral {ι : Type} (I : Finset ι) (x e : ι → ℝ) (w D : ℝ)
    (parseval : ∑ i ∈ I, (x i)^2 = w*(1-w))
    (small : ∀ i ∈ I, (D * e i)^2 ≤ 1) :
    D^2 * ∑ i ∈ I, (e i * x i)^2 ≤ w*(1-w) := by
  rw [mul_sum, ← parseval]
  refine sum_le_sum fun i hi => ?_
  rw [mul_pow, ← mul_assoc, ← mul_pow]
  exact mul_le_of_le_one_left (sq_nonneg _) (small i hi)

variable {ι α : Type} [DecidableEq ι]

-- Number of ordered hits of distinct sample labels, even when two
-- labels point to the very same population element.
theorem factorial (U : Finset ι) (a : ι → ℝ)
    (bit : ∀ i ∈ U, a i * a i = a i) :
    (∑ i ∈ U, a i)*((∑ i ∈ U, a i)-1) =
    ∑ i ∈ U, ∑ j ∈ U.erase i, a i * a j := by
  rw [sum_mul]
  refine sum_congr rfl fun i hi => ?_
  rw [mul_sub, mul_one, mul_sum, ← sum_erase_add _ _ hi, bit i hi]
  ring

-- R is the set of rows, U is the set of draw indices. Pair and
-- marginal bounds are not assumed for indices at different rows.
theorem count (R : Finset α) (U : Finset ι) (a : α → ι → ℝ)
    (bit : ∀ z ∈ R, ∀ i ∈ U, a z i * a z i = a z i)
    (w c : ℝ) (D : ℝ) (size : D = U.card)
    (avg : ∀ i ∈ U, (∑ z ∈ R, a z i) = R.card * w)
    (pair : ∀ i ∈ U, ∀ j ∈ U, j ≠ i →
      ∑ z ∈ R, a z i * a z j ≤ R.card * (w^2 + c))
    (H : α → ℝ) (hits : ∀ z ∈ R, H z = ∑ i ∈ U, a z i) :
    (∑ z ∈ R, H z) = R.card * (D*w) ∧
    (∑ z ∈ R, H z * (H z - 1)) ≤ R.card * (D*(D-1)*(w^2+c)) := by
  constructor
  · rw [sum_congr rfl hits, sum_comm, sum_congr rfl avg, sum_const, nsmul_eq_mul, size]
    ring
  · have elem (z : α) (hz : z ∈ R) :
        H z*(H z-1) = ∑ i ∈ U, ∑ j ∈ U.erase i, a z i * a z j := by
      rw [hits z hz]
      exact factorial U (a z) (bit z hz)
    have one (i : ι) (hi : i ∈ U) :
        ∑ z ∈ R, ∑ j ∈ U.erase i, a z i * a z j ≤
          (D-1) * (R.card * (w^2+c)) := by
      rw [sum_comm]
      have h := sum_le_sum (s := U.erase i) fun j hj =>
        pair i hi j (mem_erase.mp hj).2 (mem_erase.mp hj).1
      rw [sum_const, nsmul_eq_mul, card_erase_of_mem hi,
          Nat.cast_sub (card_pos.mpr ⟨i, hi⟩), Nat.cast_one, ← size] at h
      exact h
    rw [sum_congr rfl elem, sum_comm]
    have g := sum_le_sum one
    rw [sum_const, nsmul_eq_mul, ← size] at g
    exact le_trans g (le_of_eq (by ring))

theorem bounds (D w c : ℝ) (hD : 4 ≤ D) (hw : 0 ≤ w)
    (hc : 0 ≤ c) (bias : D^2*c ≤ w*(1-w)) :
    D*(D-1)*(w^2+c) ≤ (D*w)^2 + (D*w)/4 ∧
    D*(D-1)*(w^2+c) + D*w - (D*w)^2 ≤ D/2 := by
  have pos : 0 ≤ D := by linarith
  have small : D*(D-1)*c ≤ w*(1-w) := by
    nlinarith [mul_nonneg pos hc]
  constructor
  · nlinarith [mul_le_mul_of_nonneg_right hD hw, mul_nonneg pos (sq_nonneg w)]
  · have h : w*(1-w) ≤ 1/4 := by nlinarith [sq_nonneg (2*w-1)]
    nlinarith [mul_le_mul_of_nonneg_left h pos]

#print axioms spectral
#print axioms factorial
#print axioms count
#print axioms bounds
end MovingMoments
