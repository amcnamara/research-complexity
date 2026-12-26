import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Tactic

/-! A cell has its active unmatched set D and a nonnegative charge w.
The charge budget is for each fixed D separately. Take b = 1 on signs
and b = 0 on a mismatch that vanishes when D is empty. -/

namespace CountCells
open Finset

variable {Ω I : Type*} [Fintype Ω] [Fintype I]

theorem grouped [DecidableEq I] (D : Ω → Finset I) (term w : Ω → ℝ) (b δ : ℝ)
    (hb : 0 ≤ b) (hd : 0 ≤ δ) (hw : ∀ r, 0 ≤ w r)
    (budget : ∀ d, (∑ r, if D r = d then w r else 0) ≤ 1)
    (empty : ∀ r, D r = ∅ → |term r| ≤ b * w r)
    (other : ∀ r, D r ≠ ∅ → |term r| ≤ δ * w r) :
    |∑ r, term r| ≤ b + (2:ℝ)^Fintype.card I * δ := by
  let cost := fun d : Finset I => (if d = ∅ then b else 0) + δ
  have h : ∀ d : Finset I, (∑ r, if D r = d then |term r| else 0) ≤ cost d := by
    intro d
    have hn : 0 ≤ cost d := by
      dsimp [cost]
      split <;> positivity
    refine le_trans ?_ (mul_le_of_le_one_right hn (budget d))
    rw [mul_sum]
    refine sum_le_sum fun r _ => ?_
    by_cases he : D r = d
    · rw [if_pos he, if_pos he, ← he]
      by_cases hz : D r = ∅
      · refine (empty r hz).trans (mul_le_mul_of_nonneg_right ?_ (hw r))
        simp [cost, hz, hd]
      · simpa [cost, hz] using other r hz
    · simp [he]
  calc
    _ ≤ ∑ r, |term r| := abs_sum_le_sum_abs _ _
    _ = ∑ d : Finset I, ∑ r, if D r = d then |term r| else 0 := by
      rw [sum_comm]
      simp
    _ ≤ ∑ d, cost d := sum_le_sum fun d _ => h d
    _ = _ := by
      simp [cost, sum_add_distrib, Fintype.card_finset]

theorem within {k n : ℕ} (h : k ≤ n) :
    1 + (2:ℝ)^k * (1/2^n) ≤ 2 := by
  have hp := pow_le_pow_right₀ (by norm_num : (1:ℝ) ≤ 2) h
  have he : (2:ℝ)^k / 2^n ≤ 1 := (div_le_one (by positivity)).mpr hp
  rw [← mul_div_assoc, mul_one]
  linarith

theorem signAverage (g : Finset I → ℝ) (h : ∀ d, |g d| ≤ 2) :
    |(∑ d, g d) / (2:ℝ)^Fintype.card I| ≤ 2 := by
  rw [abs_div, abs_of_pos (by positivity : 0 < (2:ℝ)^Fintype.card I),
    div_le_iff₀ (by positivity)]
  refine (abs_sum_le_sum_abs _ _).trans ?_
  refine (sum_le_sum (s := univ) (fun d _ => h d)).trans ?_
  simp [Fintype.card_finset, mul_comm]

theorem twoRanges (x : ℝ) (k n : ℕ) (small : k ≤ n → |x| ≤ 0 + 2^k * (1/2^n))
    (avg : |x| ≤ 2) : |x| * 2^n ≤ 2^k := by
  rcases le_or_gt k n with h | h
  · have hs := small h
    rw [zero_add, ← mul_div_assoc, mul_one] at hs
    exact (le_div_iff₀ (by positivity)).mp hs
  · calc
      _ ≤ 2 * (2:ℝ)^n := mul_le_mul_of_nonneg_right avg (by positivity)
      _ = (2:ℝ)^(n+1) := by rw [pow_succ, mul_comm]
      _ ≤ _ := pow_le_pow_right₀ (by norm_num) h

#print axioms grouped
#print axioms within
#print axioms signAverage
#print axioms twoRanges

end CountCells
