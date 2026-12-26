import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith

/- The loss per stage and its accumulated effect on the size of the
   board chosen after the budget schedule. All logarithms are natural. -/
namespace BudgetLadder
open Real

theorem step (L M U D E ρ : ℝ) (hL : 0 < L) (hM : 0 < M)
    (hU : 0 < U) (hE : 0 ≤ E) (growth : M ≤ U * L)
    (loss : E * (log U + log L) = ρ * (D * log L)) :
    E * log M ≤ ρ * (D * log L) := by
  rw [← loss, ← log_mul hU.ne' hL.ne']
  exact mul_le_mul_of_nonneg_left (log_le_log hM growth) hE

/-- D i is L i divided by the cumulative product of the amplified
    branching factors. This bound prevents overshoot at the last level. -/
theorem control (L U D : ℕ → ℝ) (ρ : ℝ) (hr : 0 ≤ ρ)
    (hl : ∀ i, 0 < L i) (hu : ∀ i, 0 < U i) (hd : ∀ i, 0 < D i)
    (growth : ∀ i, L (i+1) ≤ U i * L i)
    (loss : ∀ i, D (i+1) * (log (U i) + log (L i)) = ρ * (D i * log (L i)))
    (r : ℕ) : D r * log (L r) ≤ ρ^r * (D 0 * log (L 0)) := by
  induction r with
  | zero => simp
  | succ i ih =>
    have next := step _ _ _ _ _ _ (hl i) (hl (i+1)) (hu i)
      (hd (i+1)).le (growth i) (loss i)
    rw [pow_succ', mul_assoc]
    exact next.trans (mul_le_mul_of_nonneg_left ih hr)

/-- All clips at the first affordable level meet the chosen cap.
    The maximal parent can differ completely from earlier maximizers. -/
theorem crossing (C L : ℕ → ℝ) (r : ℕ) (start : C 0 ≤ L 0)
    (finish : L r < C r) :
    ∃ i, i < r ∧ C i ≤ L i ∧ L (i+1) < C (i+1) := by
  induction r with
  | zero => exact False.elim ((not_lt_of_ge start) finish)
  | succ i ih =>
    by_cases h : C i ≤ L i
    · exact ⟨i, Nat.lt_succ_self _, h, finish⟩
    · obtain ⟨j, hj, a, b⟩ := ih (lt_of_not_ge h)
      exact ⟨j, Nat.lt_succ_of_lt hj, a, b⟩

theorem capacity (budget copies : ℕ) (pos : 0 < copies) :
    copies * (budget / copies) ≤ budget ∧
      budget < copies * (budget / copies + 1) := by
  exact ⟨Nat.mul_div_le _ _, by
    rw [Nat.mul_comm]
    exact (Nat.div_lt_iff_lt_mul pos).mp (Nat.lt_succ_self _)⟩

#print axioms control
#print axioms crossing
#print axioms capacity
end BudgetLadder
