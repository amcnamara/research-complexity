import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith

/-! Deterministic estimates for doubling returns and choosing the gain.
The probability inequality for joining two path events is a hypothesis. -/
namespace GainCosts
open Real

theorem doubling (u : ℕ → ℝ) (cost : ∀ i, 0 ≤ u i)
    (join : ∀ i, u (i+1) ≤ 2 * u i + log (3 + 4 * u i)) (i : ℕ) :
    u i + log (1 + u 0) + (i + 2 : ℝ) * log 4 ≤
      2^i * (u 0 + log (1 + u 0) + 2 * log 4) := by
  have aux (n : ℕ) : 1 + u n ≤ 4^n * (1 + u 0) := by
    induction n with
    | zero => simp
    | succ n ih =>
      have hu := cost n
      have half := log_le_sub_one_of_pos (show 0 < (3 + 4 * u n) / 2 by linarith)
      rw [log_div (by linarith) (by norm_num)] at half
      have two := log_le_sub_one_of_pos (by norm_num : (0:ℝ) < 2)
      rw [pow_succ]
      linarith [join n]
  induction i with
  | zero => simp
  | succ i ih =>
    have hi := cost i
    have small : 3 + 4 * u i ≤ 4^(i+1) * (1 + u 0) := by
      rw [pow_succ]
      linarith [aux i]
    have bound := log_le_log (by linarith : 0 < 3 + 4 * u i) small
    have h0 := cost 0
    rw [log_mul (pow_ne_zero _ (by norm_num)) (by linarith), log_pow] at bound
    rw [pow_succ]
    push_cast at bound ⊢
    linarith [join i]

/-- A single choice works even at rate zero. The unit log cap saves
one factor of two per level in the count of binary intervals. -/
theorem margins (rate : ℝ) (nonneg : 0 ≤ rate) :
    let h := 1 / (rate + log 2 / 2)
    let η := log 2 / 4
    let ε := h * log 2 / 16
    0 < h ∧ 0 < η ∧ 0 < ε ∧ ε ≤ 1/8 ∧
      h * (rate + η) = 1 - 4 * ε ∧
      1 + 4 * ε ≤ h * (max 0 (rate - η) + log 2) := by
  intro h η ε
  have hl := log_pos (by norm_num : (1:ℝ) < 2)
  have pos : 0 < rate + log 2 / 2 := by linarith
  have hp : 0 < h := div_pos one_pos pos
  have eq : h * (rate + log 2 / 2) = 1 := one_div_mul_cancel pos.ne'
  have a := mul_nonneg hp.le nonneg
  have b := mul_le_mul_of_nonneg_left (le_max_right 0 (rate - η)) hp.le
  refine ⟨hp, by unfold η; linarith, div_pos (mul_pos hp hl) (by norm_num), ?_, ?_, ?_⟩
  all_goals
    unfold ε η at *
    linarith

#print axioms doubling
#print axioms margins
end GainCosts
