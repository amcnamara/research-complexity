import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace Level

open Finset

/-- At a word all incident edges with their first change at this level
    change the same reached guard. Any certificate must meet each flip. -/
theorem cover {X E : Type} (x : X) (flip : E → X → X)
    (g : X → Bool) (C A : Finset E)
    (cert : ∀ e, e ∉ C → g (flip e x) = g x)
    (charged : ∀ e ∈ A, g (flip e x) ≠ g x) :
    A ⊆ C := by
  intro e he
  by_contra hn
  exact charged e he (cert e hn)

/-- General finite weighted edge bound. Each direction has its own
    endpoint-exchanging permutation. Only one endpoint needs a certificate. -/
theorem levelBound {X E : Type} [Fintype X] [Fintype E] [DecidableEq E]
    (flip : E → Equiv.Perm X) (mu : X → ℝ) (C A : X → Finset E)
    (w : ℕ) (pos : ∀ x, 0 ≤ mu x) (mass : ∑ x, mu x = 1)
    (small : ∀ x, (C x).card ≤ w) (inside : ∀ x, A x ⊆ C x)
    (paired : ∀ e x, e ∈ A (flip e x) → mu x ≤ 7 * mu (flip e x)) :
    ∑ e, ∑ x, ((if e ∈ A x then mu x else 0) +
      (if e ∈ A (flip e x) then mu x else 0)) ≤ 8 * (w : ℝ) := by
  let cost : E → X → ℝ := fun e x => if e ∈ A x then mu x else 0
  have one (e : E) : (∑ x, (cost e x +
        (if e ∈ A (flip e x) then mu x else 0))) ≤ 8 * ∑ x, cost e x := by
    calc
      _ ≤ ∑ x, (cost e x + 7 * cost e (flip e x)) := by
        refine sum_le_sum fun x _ => add_le_add_left ?_ _
        by_cases h : e ∈ A (flip e x)
        · simpa [cost, h] using paired e x h
        · simp [cost, h]
      _ = _ := by
        rw [sum_add_distrib, ← mul_sum, Equiv.sum_comp (flip e) (cost e)]
        linarith
  have word (x : X) : ∑ e, cost e x ≤ (w : ℝ)*mu x := by
    have h : ((A x).card : ℝ) ≤ w := Nat.cast_le.mpr
      ((card_le_card (inside x)).trans (small x))
    simpa [cost, ← sum_filter] using mul_le_mul_of_nonneg_right h (pos x)
  calc
    _ ≤ ∑ e, (8 * ∑ x, cost e x) := sum_le_sum fun e _ => one e
    _ = 8 * ∑ x, ∑ e, cost e x := by rw [← mul_sum, sum_comm]
    _ ≤ 8 * ∑ x, (w : ℝ)*mu x :=
      mul_le_mul_of_nonneg_left (sum_le_sum fun x _ => word x) (by norm_num)
    _ = _ := by rw [← mul_sum, mass, mul_one]

#print axioms cover
#print axioms levelBound

end Level
