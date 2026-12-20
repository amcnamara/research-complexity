import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

noncomputable section
namespace ValueNoisy
open Finset

/-- Transfer an event under a pointwise likelihood cap off a bad set.
The bad-set charge is under the fine-mask distribution. -/
theorem transfer {A : Type} (E bad : Finset A) [DecidableEq A]
    (p q : A → ℝ) (L : ℝ) (hl : 0 ≤ L)
    (hp : ∀ x, 0 ≤ p x) (hq : ∀ x, 0 ≤ q x)
    (bound : ∀ x ∈ E, x ∉ bad → p x ≤ L * q x) :
    ∑ x ∈ E, p x ≤ L * (∑ x ∈ E, q x) + ∑ x ∈ bad, p x := by
  have one (x : A) (hx : x ∈ E) :
      p x ≤ L * q x + if x ∈ bad then p x else 0 := by
    split
    · exact le_add_of_nonneg_left (mul_nonneg hl (hq x))
    · rw [add_zero]
      exact bound x hx (by assumption)
  have h := sum_le_sum one
  rw [sum_add_distrib, ← mul_sum, ← sum_filter] at h
  exact h.trans (add_le_add (le_refl _)
    (sum_le_sum_of_subset_of_nonneg
      (fun x hx => (mem_filter.mp hx).2) (fun x _ _ => hp x)))

/-- The two marginal guarantees have strictly positive surplus when
the true triggers dominate false alarms and individual coding losses. -/
theorem surplus (trigger pairLoss falseAlarm primaryLoss : ℝ)
    (h : 2*pairLoss + falseAlarm + primaryLoss < trigger) :
    1 - primaryLoss - pairLoss - falseAlarm + (trigger - pairLoss) > 1 := by
  linarith

#print axioms transfer
#print axioms surplus
end ValueNoisy
