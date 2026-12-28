import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Two steps in the short-length certificate for three probabilities. -/
namespace ThreeTails
open Finset

/-- Finite summation by parts with tail W starting at index 0.
Here δ i is the increase from state i to state i+1. -/
theorem tails (W δ : ℕ → ℝ) (n : ℕ) :
    (∑ j ∈ range n, (W j - W (j+1)) * ∑ i ∈ range (j+1), δ i) =
    (∑ i ∈ range n, W i * δ i) - W n * ∑ i ∈ range n, δ i := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, ih, sum_range_succ (f := fun i ↦ W i * δ i),
      sum_range_succ (f := δ)]
    ring

theorem weighted (U W δ : ℕ → ℝ) (n : ℕ)
    (d : ∀ i, 0 ≤ δ i) (le : ∀ i, U i ≤ W i) (u : U n = 0) (w : W n = 0) :
    (∑ j ∈ range n, (U j - U (j+1)) * ∑ i ∈ range (j+1), δ i) ≤
    ∑ j ∈ range n, (W j - W (j+1)) * ∑ i ∈ range (j+1), δ i := by
  rw [tails, tails, u, w, zero_mul, sub_zero, sub_zero]
  exact sum_le_sum fun i _ ↦ mul_le_mul_of_nonneg_right (le i) (d i)

variable {I : Type}

/-- Simultaneous comparisons for unbounded multiplicities, starting at any cutoff a.
The three supersolution inequalities are precisely the targets of triangular back substitution. -/
theorem multiplicities (T : (I → ℝ) → I → ℝ)
    (mono : ∀ x y, (∀ i, x i ≤ y i) → ∀ i, T x i ≤ T y i)
    (scale : ∀ (c : ℝ) x i, T (fun j ↦ c * x j) i = c * T x i)
    (v : ℕ → I → ℝ) (step : ∀ n, v (n+1) = T (v n))
    (V L Q : I → ℝ) (a : ℕ)
    (start : ∀ i, v 0 i ≤ V i ∧ a * v 0 i ≤ L i ∧ (a:ℝ) * (a-1) * v 0 i ≤ Q i)
    (hv : ∀ i, T V i ≤ V i) (hl : ∀ i, T (fun j ↦ L j + V j) i ≤ L i)
    (hq : ∀ i, T (fun j ↦ Q j + 2 * L j) i ≤ Q i) (n : ℕ) :
    ∀ i, v n i ≤ V i ∧ ((a:ℝ)+n) * v n i ≤ L i ∧
      ((a:ℝ)+n) * (a+n-1) * v n i ≤ Q i := by
  induction n with
  | zero => simpa using start
  | succ n ih =>
    intro i
    rw [step, Nat.cast_succ]
    refine ⟨(mono _ V (fun j ↦ (ih j).1) i).trans (hv i), ?_, ?_⟩
    · rw [← scale]
      apply le_trans _ (hl i)
      apply mono
      intro j
      linarith only [(ih j).1, (ih j).2.1]
    · rw [← scale]
      apply le_trans _ (hq i)
      apply mono
      intro j
      linarith only [(ih j).2.1, (ih j).2.2]

#print axioms tails
#print axioms weighted
#print axioms multiplicities
end ThreeTails
