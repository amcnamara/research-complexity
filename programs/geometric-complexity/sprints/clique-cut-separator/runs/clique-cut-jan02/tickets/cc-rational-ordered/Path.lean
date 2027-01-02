import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OrderedPath
open Finset

/-- Subtracting two one-hit requirements gives a bound on the error
    in the mass of a label versus the sum over its refinements. -/
theorem restriction (mass refinements other e : ℝ)
    (ha : |mass + other - 1| ≤ e)
    (hb : |refinements + other - 1| ≤ e) :
    |mass - refinements| ≤ 2*e := by
  simp only [abs_le] at *
  constructor <;> linarith

/-- Two distinct positive refinements permit one halving with error. -/
theorem split (mass a b rest e : ℝ)
    (ha : 0 < a) (hb : 0 < b) (hr : 0 ≤ rest)
    (close : |mass - (a+b+rest)| ≤ 2*e) :
    (0 < a ∧ 2*a ≤ mass + 2*e) ∨ (0 < b ∧ 2*b ≤ mass + 2*e) := by
  rcases le_total a b with ab | ba
  · exact Or.inl ⟨ha, by linarith [(abs_le.mp close).1]⟩
  · exact Or.inr ⟨hb, by linarith [(abs_le.mp close).1]⟩

/-- A path of repeated splits cannot maintain the singleton floor. -/
theorem stop (mass : ℕ → ℝ) (n : ℕ) (e u : ℝ)
    (init : mass 0 ≤ 1) (pos : 0 ≤ e)
    (next : ∀ i < n, 2*mass (i+1) ≤ mass i + 2*e)
    (budget : 1 < (2:ℝ)^n * (u - 2*e)) :
    mass n < u := by
  have step (j : ℕ) (hj : j ≤ n) : (2:ℝ)^j * (mass j - 2*e) ≤ 1 := by
    induction j with
    | zero => rw [pow_zero, one_mul]; linarith
    | succ j ih =>
      rw [pow_succ, mul_assoc]
      apply le_trans _ (ih (Nat.le_of_succ_le hj))
      apply mul_le_mul_of_nonneg_left _ (pow_nonneg (by norm_num) _)
      linarith [next j hj]
  by_contra! bad
  have lower := mul_le_mul_of_nonneg_left (sub_le_sub_right bad (2*e))
    (pow_nonneg (show (0:ℝ) ≤ 2 by norm_num) n)
  linarith [step n le_rfl]

#print axioms restriction
#print axioms split
#print axioms stop
end OrderedPath
