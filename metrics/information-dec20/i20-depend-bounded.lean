import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace BoundedMoment
open Real Finset

noncomputable def weight (x u : ℝ) := exp (-|x-u|/128)

/-- Moving the center toward either tail recovers the entire decay factor. -/
theorem tailPoint (x u H : ℝ) :
    (if H < |x-u| then weight x u else 0) ≤
    exp (-H/128) * (weight x (u+H) + weight x (u-H)) := by
  unfold weight
  rw [mul_add, ← exp_add, ← exp_add]
  split
  next h =>
    rcases lt_abs.mp h with pos|neg
    · apply le_add_of_le_of_nonneg _ (exp_pos _).le
      rw [abs_of_pos (show 0 < x-(u+H) by linarith), exp_le_exp]
      linarith [le_abs_self (x-u)]
    · apply le_add_of_nonneg_of_le (exp_pos _).le
      rw [abs_of_neg (show x-(u-H) < 0 by linarith), exp_le_exp]
      linarith [neg_le_abs (x-u)]
  next => exact add_nonneg (exp_pos _).le (exp_pos _).le

theorem senderTail {I : Type} [Fintype I] (p f : I → ℝ)
    (hp : ∀ i, 0 ≤ p i) (u H : ℝ)
    (optimal : ∀ v, ∑ i, p i * weight (f i) v ≤ ∑ i, p i * weight (f i) u) :
    (∑ i, p i * (if H < |f i-u| then weight (f i) u else 0)) ≤
    exp (-H/128) * (2 * ∑ i, p i * weight (f i) u) := by
  have h := sum_le_sum (s := univ) fun i _ =>
    mul_le_mul_of_nonneg_left (tailPoint (f i) u H) (hp i)
  simp only [mul_left_comm (p _) (exp (-H/128)), ← mul_sum, mul_add,
    sum_add_distrib] at h
  apply h.trans
  rw [two_mul, mul_add]
  exact add_le_add (mul_le_mul_of_nonneg_left (optimal _) (exp_pos _).le)
    (mul_le_mul_of_nonneg_left (optimal _) (exp_pos _).le)

/-- On the tail starting at match count j, the raw rival mass is bounded
using its tilted atom cap, with a geometric sum independent of n. -/
theorem rivalTail (N : ℕ) (p q : ℕ → ℝ) (c M : ℝ)
    (hc : 0 ≤ c) (hm : 0 ≤ M)
    (tilt : ∀ i, p i = c * q i * (3/11)^i)
    (cap : ∀ i, q i ≤ M) :
    ∑ i ∈ range N, p i ≤ c*M*(11/8) := by
  calc
    _ ≤ ∑ i ∈ range N, c*M*(3/11)^i := by
      refine sum_le_sum fun i _ => ?_
      rw [tilt]
      exact mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left (cap i) hc)
        (pow_nonneg (by norm_num) i)
    _ ≤ _ := by
      rw [← mul_sum]
      apply mul_le_mul_of_nonneg_left _ (mul_nonneg hc hm)
      have h := geom_sum_mul (3/11 : ℝ) N
      nlinarith [pow_nonneg (show (0:ℝ) ≤ 3/11 by norm_num) N]

#print axioms senderTail
#print axioms rivalTail
end BoundedMoment
