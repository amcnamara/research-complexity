import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MatchingRecovery

/-- Success probabilities for a pair of finite experiments with a shared tree.
    The third argument after b is the probability in the reference experiment. -/
inductive Coupled (b : ℝ) : ℕ → ℝ → ℝ → Prop
  | leaf (h : ℕ) (x : ℝ) (hx : 0 ≤ x) (hu : x ≤ 1) : Coupled b h x x
  | common {h : ℕ} {p q r s a : ℝ} (ha : 0 ≤ a) (hb : a ≤ 1)
      (left : Coupled b h p q) (right : Coupled b h r s) :
      Coupled b h (a*p+(1-a)*r) (a*q+(1-a)*s)
  | changed {h : ℕ} {p q r s : ℝ}
      (left : Coupled b h p q) (right : Coupled b h r s) :
      Coupled b (h+1) (((1+b)*p+(1-b)*r)/2) ((q+s)/2)

theorem transfer {b p q : ℝ} {h : ℕ} (tree : Coupled b h p q) :
    p^2 ≤ (1+b^2)^h * q := by
  induction tree with
  | leaf h x hx hu =>
    have u : (1:ℝ) ≤ (1+b^2)^h := by
      induction h with
      | zero => simp
      | succ n ih =>
        rw [pow_succ]
        nlinarith [mul_nonneg (sub_nonneg.mpr ih) (sq_nonneg b)]
    nlinarith [mul_le_mul_of_nonneg_right u hx]
  | @common h p q r s a ha hb _ _ l r' =>
    have v := mul_nonneg (mul_nonneg ha (sub_nonneg.mpr hb)) (sq_nonneg (p-r))
    linarith only [v, mul_le_mul_of_nonneg_left l ha,
      mul_le_mul_of_nonneg_left r' (sub_nonneg.mpr hb)]
  | @changed h p q r s _ _ l r' =>
    rw [pow_succ (1+b^2) h]
    have c : 0 ≤ 1+b^2 := by nlinarith
    linarith only [mul_le_mul_of_nonneg_left (add_le_add l r') c,
      sq_nonneg ((1-b)*p-(1+b)*r)]

#print axioms transfer
end MatchingRecovery
