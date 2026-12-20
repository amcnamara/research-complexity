import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace UpperRank
open Finset

/-- A substochastic chain is allowed to die. The probability of first
hitting the outer states by a finite horizon, times the threshold,
is bounded by initial potential. -/
theorem crossing {ι : Type} [Fintype ι] (K : ι → ι → ℝ)
    (V : ι → ℝ) (p : ℕ → ι → ℝ) (H : ℝ)
    (hk : ∀ i j, 0 ≤ K i j) (hv : ∀ i, 0 ≤ V i)
    (drift : ∀ i, V i ≤ H → (∑ j, K i j * V j) ≤ V i)
    (hit : ∀ n i, H < V i → p n i = 1)
    (start : ∀ i, V i ≤ H → p 0 i = 0)
    (step : ∀ n i, V i ≤ H → p (n+1) i = ∑ j, K i j * p n j) :
    ∀ n i, H * p n i ≤ V i := by
  intro n
  induction n with
  | zero =>
    intro i
    rcases le_or_gt (V i) H with hi | hi
    · rw [start i hi, mul_zero]
      exact hv i
    · rw [hit 0 i hi, mul_one]
      exact hi.le
  | succ n ih =>
    intro i
    rcases le_or_gt (V i) H with hi | hi
    · rw [step n i hi, Finset.mul_sum]
      refine le_trans (Finset.sum_le_sum ?_) (drift i hi)
      intro j _
      rw [mul_left_comm]
      exact mul_le_mul_of_nonneg_left (ih j) (hk i j)
    · rw [hit (n+1) i hi, mul_one]
      exact hi.le

#print axioms crossing
end UpperRank
