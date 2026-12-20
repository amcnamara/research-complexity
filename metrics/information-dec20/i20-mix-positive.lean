import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

/-! The all-agree event of the two-copy argument for i20-mix-positive.
    p is the local marginal, w its collision probability and s a balanced sign. -/
namespace PairwiseCollision
open Finset Real
variable {I : Type} [Fintype I]

theorem collision_entropy (p : I → ℝ) (hp : ∀ i, 0 < p i)
    (norm : ∑ i, p i = 1) (w : ℝ) (hw : 0 < w) (hsq : ∑ i, p i ^ 2 = w) :
    w - 1 / 8 ≤ ∑ i, p i ^ 2 * log (8 * p i ^ 2 / w) := by
  have term (i : I) :
      p i ^ 2 * log (8 * w) + 2 * p i ^ 2 - 2 * w * p i ≤
        p i ^ 2 * log (8 * p i ^ 2 / w) := by
    have h := hp i
    have e := log_le_sub_one_of_pos (div_pos hw h)
    rw [log_div hw.ne' h.ne'] at e
    have d := mul_le_mul_of_nonneg_left e (sq_nonneg (p i))
    have eq : p i ^ 2 * (w / p i - 1) = w * p i - p i ^ 2 := by
      field_simp
      ring
    rw [eq] at d
    rw [log_div (by positivity) hw.ne', log_mul (by norm_num) (pow_ne_zero 2 h.ne'),
        log_pow, log_mul (by norm_num) hw.ne']
    norm_num
    linarith only [d]
  have lower : w - 1 / 8 ≤ w * log (8 * w) := by
    have e := log_le_sub_one_of_pos (inv_pos.mpr (show 0 < 8*w by positivity))
    rw [log_inv] at e
    have d := mul_le_mul_of_nonneg_left e hw.le
    have eq : w * ((8*w)⁻¹ - 1) = 1/8 - w := by
      field_simp
      ring
    rw [eq] at d
    linarith
  refine le_trans ?_ (sum_le_sum (fun i _ => term i))
  rw [sum_sub_distrib, sum_add_distrib, ← sum_mul, ← mul_sum, ← mul_sum, hsq, norm]
  linarith

theorem parity_collision (p s : I → ℝ) (hp : ∀ i, 0 < p i)
    (norm : ∑ i, p i = 1) (bal : ∑ i, s i = 0) (upper : ∀ i, s i ≤ 1)
    (card : Fintype.card I = 8)
    (w : ℝ) (hw : 0 < w) (hsq : ∑ i, p i ^ 2 = w) :
    ∑ i, s i * p i ^ 2 ≤ (∑ i, s i * p i) / 4 +
      ∑ i, p i ^ 2 * log (8 * p i ^ 2 / w) := by
  have step (i : I) : s i * p i ^ 2 ≤
      1/4 * (s i * p i) - 1/64 * s i + (p i ^ 2 - 1/4 * p i + 1/64) := by
    linarith only [mul_nonneg (sub_nonneg.mpr (upper i)) (sq_nonneg (p i - 1/8))]
  refine le_trans (sum_le_sum (fun i _ => step i)) ?_
  simp only [sum_add_distrib, sum_sub_distrib, ← mul_sum, bal, norm, hsq,
    sum_const, card_univ, card, nsmul_eq_mul]
  norm_num
  linarith only [collision_entropy p hp norm w hw hsq]

#print axioms collision_entropy
#print axioms parity_collision
end PairwiseCollision
