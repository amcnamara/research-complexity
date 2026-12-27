import Mathlib.Data.Complex.ExponentialBounds
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Core membership, finite incidence cancellation and real rate bounds.
No distributional independence is assumed by the incidence identity. -/

namespace Strip
open Finset Real
noncomputable section

/-- An extended layer may drop any of its incident exclusions.
The same extension works in all the selected directions. -/
theorem serve {I : Type*} (x : I) (A E F : Set I) (core special : Prop)
    [Decidable special] (cover : x ∈ A ∨ (core ∧ x ∈ E))
    (selected : core → special) (excluded : special → x ∉ F) :
    x ∈ (if special then (A \ F) ∪ E else A) := by
  split
  next h =>
    rcases cover with ha | ⟨_, he⟩
    · exact Or.inl ⟨ha, excluded h⟩
    · exact Or.inr he
  next h =>
    rcases cover with ha | ⟨hc, _⟩
    · exact ha
    · exact (h (selected hc)).elim

/-- Every selected strip meets D active verticals. Sum the strip costs
and the residual vertical costs before rounding and name overhead. -/
theorem incidence {T V : Type*} [Fintype T] [Fintype V]
    (hit : T → V → ℝ) (D J L : ℝ) (rows : ∀ t, ∑ v, hit t v = D) :
    (∑ _t : T, D^2 * J) + (∑ v, D * (L - (∑ t, hit t v) * J)) =
      Fintype.card V * D * L := by
  have tot : (∑ v, ∑ t, hit t v) = Fintype.card T * D := by
    rw [sum_comm]
    simp only [rows, sum_const, card_univ, nsmul_eq_mul]
  simp only [sum_const, card_univ, nsmul_eq_mul]
  rw [← mul_sum, sum_sub_distrib, ← sum_mul, tot]
  simp only [sum_const, card_univ, nsmul_eq_mul]
  ring

def d : ℝ := 55199 / 100000
def p : ℝ := 5822 / 100000
def t : ℝ := 40017 / 100000
def b : ℝ := 16645 / 100000
def c : ℝ := 3*p^2/4
def a : ℝ := 3*p-3*p^2+c
def L : ℝ := -log d / log 2
def B : ℝ := log (7/6) / log 2

theorem cover_margins :
    2/3 + 5/1000000 < 1 - t*(1-a) ∧
    2/3 + 5/1000000 < 1 - 2/3*(1-t)*(1-b) := by
  norm_num [a, c, p, b, t]

theorem feasibility :
    0 < d ∧ d < (5/6)^3 ∧ d*(7/6) < 1 ∧ d*(5/6)+d/6 = d := by
  norm_num [d]

/-- Compare logs near one, using two integer powers with small residuals. -/
theorem cost_log : 6/7 < L ∧ L < 8572861/10000000 := by
  let x := (2:ℝ)^6*d^7
  have hd : d ≠ 0 := ne_of_gt feasibility.1
  have hx : 0 < x := by norm_num [x, d]
  have small : x < 1 := by norm_num [x, d]
  have rel : log x = 6*log 2 + 7*log d := by
    unfold x
    rw [log_mul (by norm_num) (pow_ne_zero _ hd), log_pow, log_pow]
    norm_num
  have z : 0 < log 2 := by linarith [log_two_gt_d9]
  unfold L
  rw [lt_div_iff₀ z, div_lt_iff₀ z]
  constructor
  · linarith only [rel, log_neg hx small]
  · have upper : x⁻¹ - 1 < 695/1000000 := by norm_num [x, d]
    linarith only [rel, one_sub_inv_le_log_of_pos hx, upper, log_two_gt_d9]

theorem saving_log : 222392/1000000 < B := by
  let x := (7/6 : ℝ)^9 / 2^2
  have hx : 0 < x := by norm_num [x]
  have rel : log x = 9*log (7/6) - 2*log 2 := by
    unfold x
    rw [log_div (by norm_num) (by norm_num), log_pow, log_pow]
    norm_num
  have lower : (106/100000 : ℝ) < 1 - x⁻¹ := by norm_num [x]
  unfold B
  rw [lt_div_iff₀ (show 0 < log 2 by linarith [log_two_gt_d9])]
  linarith only [rel, lower, one_sub_inv_le_log_of_pos hx, log_two_lt_d9]

theorem both_budgets :
    (1+a)*L - c*B < 999917/1000000 ∧ (1+b)*L < 999982/1000000 := by
  unfold a c p b
  constructor <;> linarith only [cost_log.2, saving_log]

theorem beat : d < (2 : ℝ)^(-(6/7 : ℝ)) := by
  have z : 0 < log 2 := by linarith [log_two_gt_d9]
  have low := cost_log.1
  unfold L at low
  rw [lt_div_iff₀ z] at low
  rw [← log_lt_log_iff feasibility.1 (rpow_pos_of_pos (by norm_num) _),
    log_rpow (by norm_num)]
  linarith only [low]

#print axioms serve
#print axioms incidence
#print axioms cover_margins
#print axioms feasibility
#print axioms cost_log
#print axioms saving_log
#print axioms both_budgets
#print axioms beat
end
end Strip
