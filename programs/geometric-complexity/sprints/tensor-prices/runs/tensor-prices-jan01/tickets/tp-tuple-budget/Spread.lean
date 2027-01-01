import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local algebra used in spread.md, girth.md and dual.md. -/
namespace Spread
open Finset
open scoped Classical
noncomputable section

variable {I P : Type} [Fintype I] [Fintype P]

/-- Binary sum from the indicator values, centered by any common mass.
The inputs and outputs are in one signed list of coefficients. -/
theorem center (c : I → ℝ) (f : I → P → ℝ) (w : P → ℝ) (M : ℝ)
    (balance : ∑ i, c i = 0) (valid : ∀ p, ∑ i, c i * f i p = 0) :
    ∑ i, c i * ((∑ p, f i p * w p) - M/2) = 0 := by
  simp only [mul_sub, sum_sub_distrib, ← sum_mul, balance, zero_mul, sub_zero]
  simp only [mul_sum, ← mul_assoc]
  rw [sum_comm]
  simp only [← sum_mul, valid, zero_mul, sum_const_zero]

/-- The two partition residuals used by the dual test. -/
theorem residual (c pos neg : I → ℝ) (f : I → P → ℝ) (w : P → ℝ) (ref : ℝ)
    (balance : ∑ i, c i = 0) (valid : ∀ p, ∑ i, c i * f i p = 0) :
    ∑ i, c i * (pos i - neg i) =
    ∑ i, c i * ((pos i + neg i - ref) - 2*(neg i + (∑ p, f i p*w p) - ref)) := by
  have he := center c f w ref balance valid
  rw [← sub_eq_zero, ← sum_sub_distrib]
  calc
    _ = 2 * ∑ i, c i * ((∑ p, f i p * w p) - ref/2) := by
      rw [mul_sum]
      exact sum_congr rfl fun _ _ => by ring
    _ = 0 := by rw [he, mul_zero]

/-- A nonzero coefficient forbids simultaneous success of both signs. -/
theorem sign (x y : ℝ) (h : x ≠ 0) : ¬ (x+y=0 ∧ -x+y=0) := by
  rintro ⟨a,b⟩
  apply h
  linarith

/-- The level count can terminate early whenever it meets the target. -/
theorem propagate (s : ℕ → ℕ) (k n T : ℕ) (base : 1 ≤ s 0)
    (step : ∀ i, i < n → s i < T → k * s i ≤ s (i+1))
    (target : T ≤ k^n) : ∃ i, i ≤ n ∧ T ≤ s i := by
  by_contra fail
  have small (i : ℕ) (hi : i ≤ n) : s i < T :=
    lt_of_not_ge (fun h => fail ⟨i, hi, h⟩)
  have grow (i : ℕ) (hi : i ≤ n) : k^i ≤ s i := by
    induction i with
    | zero => simpa using base
    | succ i ih =>
      have le := Nat.le_of_succ_le hi
      rw [pow_succ']
      exact (Nat.mul_le_mul_left k (ih le)).trans (step i hi (small i le))
  exact not_le.mpr (small n le_rfl) (target.trans (grow n le_rfl))

/-- Erasing one coordinate using a dependency invisible to the retained tests.
Both equations and readings may be stacked as the output rows. -/
theorem remove {R : Type} (F : R → I → ℝ) (v x : I → ℝ) (j : I)
    (pivot : v j ≠ 0) (invisible : ∀ r, ∑ i, F r i * v i = 0) :
    ∃ y : I → ℝ, y j = 0 ∧ (∀ i, v i = 0 → y i = x i) ∧
      ∀ r, ∑ i, F r i * y i = ∑ i, F r i * x i := by
  refine ⟨fun i => x i - (x j / v j) * v i, ?_, ?_, ?_⟩
  · simp only [div_mul_cancel₀ _ pivot, sub_self]
  · intro i hi
    simp only [hi, mul_zero, sub_zero]
  · intro r
    simp only [mul_sub, sum_sub_distrib]
    have eq : ∑ i, F r i * (x j / v j * v i) = x j / v j * ∑ i, F r i * v i := by
      rw [mul_sum]
      exact sum_congr rfl fun _ _ => by ring
    rw [eq, invisible, mul_zero, sub_zero]

#print axioms center
#print axioms residual
#print axioms sign
#print axioms propagate
#print axioms remove
end
end Spread
