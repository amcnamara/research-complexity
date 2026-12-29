import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
A lower bound for the expectation of a product of likelihood ratios from
the first two moments of each relative change. No independence premise.
-/
namespace Retention
open Finset Real
noncomputable section

def factor (den : Bool) (y : ℝ) := if den then (1+y)⁻¹ else 1+y

theorem positive (d : Bool) {y : ℝ} (h : -(1/2:ℝ) ≤ y) : 0 < factor d y := by
  have hp : 0 < 1+y := by linarith
  cases d
  · exact hp
  · exact inv_pos.mpr hp

theorem term (d : Bool) {y : ℝ} (h : -(1/2:ℝ) ≤ y) :
    (if d then -y else y) - 2*y^2 ≤ log (factor d y) := by
  have hp : 0 < 1+y := by linarith
  cases d
  · change y - 2*y^2 ≤ log (1+y)
    have low := log_le_sub_one_of_pos (inv_pos.mpr hp)
    rw [log_inv] at low
    have bound : (1+y)⁻¹ ≤ 1 - y + 2*y^2 := by
      rw [← one_div, div_le_iff₀ hp]
      nlinarith only [mul_nonneg (sq_nonneg y)
        (show 0 ≤ 1+2*y by linarith only [h])]
    linarith only [low, bound]
  · change -y - 2*y^2 ≤ log (1+y)⁻¹
    rw [log_inv]
    linarith only [log_le_sub_one_of_pos hp, sq_nonneg y]

variable {B T : Type} [Fintype B] [Fintype T]

theorem single (w y : B → ℝ) (d : Bool) (nw : ∀ b, 0 ≤ w b)
    (safe : ∀ b, -(1/2:ℝ) ≤ y b) {c : ℝ}
    (cost : |∑ b, w b * y b| + 2 * (∑ b, w b * (y b)^2) ≤ c) :
    -c ≤ ∑ b, w b * log (factor d (y b)) := by
  refine le_trans ?_ (sum_le_sum fun b _ =>
    mul_le_mul_of_nonneg_left (term d (safe b)) (nw b))
  simp only [mul_sub, sum_sub_distrib]
  have eq : ∑ b, w b * (2 * y b ^ 2) = 2 * ∑ b, w b * (y b)^2 := by
    rw [mul_sum]
    apply sum_congr rfl
    intro b _
    ring
  rw [eq]
  cases d
  · simp only [Bool.false_eq_true, if_false]
    linarith only [cost, neg_le_abs (∑ b, w b * y b)]
  · simp only [if_true, mul_neg, sum_neg_distrib]
    linarith only [cost, le_abs_self (∑ b, w b * y b)]

theorem retain (w : B → ℝ) (y : T → B → ℝ) (den : T → Bool) (c : T → ℝ)
    (nw : ∀ b, 0 ≤ w b) (norm : ∑ b, w b = 1)
    (safe : ∀ t b, -(1/2:ℝ) ≤ y t b)
    (cost : ∀ t, |∑ b, w b * y t b| + 2 * (∑ b, w b * (y t b)^2) ≤ c t) :
    exp (-(∑ t, c t)) ≤ ∑ b, w b * ∏ t, factor (den t) (y t b) := by
  let r (b : B) := ∏ t, factor (den t) (y t b)
  have pos (b : B) : 0 < r b := prod_pos fun t _ => positive _ (safe t b)
  have low : -(∑ t, c t) ≤ ∑ b, w b * log (r b) := by
    have lower := sum_le_sum (s := univ) fun t _ =>
      single w (y t) (den t) nw (safe t) (cost t)
    rw [sum_neg_distrib, sum_comm] at lower
    apply lower.trans
    apply sum_le_sum
    intro b _
    dsimp only [r]
    rw [log_prod univ (fun t => factor (den t) (y t b)) (fun t _ => (positive (den t) (safe t b)).ne'), mul_sum]
  let z := exp (-(∑ t, c t))
  have hz : 0 < z := exp_pos _
  have tang (b : B) : log (r b) + (∑ t, c t) + 1 ≤ r b / z := by
    have a := log_le_sub_one_of_pos (div_pos (pos b) hz)
    rw [log_div (pos b).ne' hz.ne', show log z = -(∑ t, c t) from log_exp _] at a
    linarith
  have total := sum_le_sum (s := univ) fun b _ =>
    mul_le_mul_of_nonneg_left (tang b) (nw b)
  simp only [mul_add, mul_one, sum_add_distrib, ← sum_mul, norm,
    one_mul, ← mul_div_assoc, div_eq_mul_inv, ← mul_assoc] at total
  change z ≤ ∑ b, w b * r b
  rw [← one_le_div hz, div_eq_mul_inv]
  linarith only [total, low]

#print axioms term
#print axioms single
#print axioms retain
end
end Retention
