import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace KnownZeroDepth
open Real

/-- Arithmetic only. The comparison hypotheses and the cost recurrence
which supply a uniform exponent multiplier C are external to this lemma. -/
theorem rate (r k : ℕ) (hr : 3 ≤ r) (hk : k = 3*r) (C : ℕ) :
    let s := ⌈√(k:ℝ)⌉₊
    let h := (7*k+s-1) / s
    1 ≤ s ∧ s ≤ k-2 ∧
    (k:ℝ)^(C * (s+h)) ≤ exp (36 * C * √(r:ℝ) * log (r+2)) := by
  intro s h
  have kr : (k:ℝ) = 3*r := by exact_mod_cast hk
  have r3 : (3:ℝ) ≤ r := by exact_mod_cast hr
  have k9 : (9:ℝ) ≤ k := by linarith
  have kp : (0:ℝ) < k := by linarith
  have sp : (0:ℝ) < s := lt_of_lt_of_le (sqrt_pos_of_pos kp) (Nat.le_ceil _)
  refine ⟨show 0 < s by exact_mod_cast sp, ?_, ?_⟩
  · apply Nat.ceil_le.mpr
    rw [Nat.cast_sub (by omega : 2 ≤ k), Nat.cast_ofNat]
    exact sqrt_le_iff.mpr ⟨by linarith, by nlinarith⟩
  have ss : √(k:ℝ) ≤ s := Nat.le_ceil _
  have su : (s:ℝ) < √(k:ℝ) + 1 := Nat.ceil_lt_add_one (sqrt_nonneg _)
  have prod : (h:ℝ)*s ≤ 7*k + s := by
    exact_mod_cast (Nat.div_mul_le_self (7*k+s-1) s).trans (Nat.sub_le _ _)
  have hu : (h:ℝ) ≤ 7 * √(k:ℝ) + 1 := by
    apply le_of_mul_le_mul_right _ sp
    nlinarith [sq_sqrt kp.le, mul_le_mul_of_nonneg_left ss (sqrt_nonneg (k:ℝ))]
  have sr : √(k:ℝ) ≤ 2 * √(r:ℝ) := by
    apply sqrt_le_iff.mpr
    exact ⟨by positivity, by nlinarith [sq_sqrt (show (0:ℝ) ≤ r by positivity)]⟩
  have r1 : 1 ≤ √(r:ℝ) := (le_sqrt (by norm_num) (by positivity)).mpr (by linarith)
  have sum : ((s+h:ℕ):ℝ) ≤ 18 * √(r:ℝ) := by push_cast; linarith
  have logs : log (k:ℝ) ≤ 2 * log (r+2) := by
    have hle : (k:ℝ) ≤ ((r:ℝ)+2)^2 := by nlinarith
    simpa using log_le_log kp hle
  calc
    _ = exp (log ((k:ℝ)^(C * (s+h)))) := (exp_log (by positivity)).symm
    _ ≤ _ := by
      rw [exp_le_exp, log_pow, Nat.cast_mul]
      have hl : 0 ≤ log (k:ℝ) := log_nonneg (by linarith)
      apply le_trans (mul_le_mul (mul_le_mul_of_nonneg_left sum
        (show (0:ℝ) ≤ C by positivity)) logs hl (by positivity))
      exact le_of_eq (by ring)

#print axioms rate
end KnownZeroDepth
