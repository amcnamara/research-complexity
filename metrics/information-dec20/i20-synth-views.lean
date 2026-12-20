import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace PrefixViews
open Finset

/-- One output column. The hidden residual supplies its own sign test.
The measurable term only needs to control correlations of the empirical
residual with bounded prefix tests from the chosen family. -/
theorem transfer {ι : Type*} [Fintype ι] (f actual fit emp : ι → ℝ)
    (witness : ∀ i, f i * fit i = |fit i|)
    (bounded : ∀ i, |f i| ≤ 1)
    (cap : ℝ) (estimate : (∑ i, f i * emp i) ≤ cap) :
    ∑ i, |actual i| ≤ cap + ∑ i, (|actual i - fit i| + |fit i - emp i|) := by
  have point (i : ι) :
      |actual i| ≤ f i * emp i + (|actual i - fit i| + |fit i - emp i|) := by
    have h : f i * (fit i - emp i) ≤ |fit i - emp i| := by
      apply (le_abs_self _).trans
      rw [abs_mul]
      exact mul_le_of_le_one_left (abs_nonneg _) (bounded i)
    rw [mul_sub, witness] at h
    have t := abs_add_le (actual i - fit i) (fit i)
    rw [sub_add_cancel] at t
    linarith
  have total := sum_le_sum (s := univ) (fun i _ => point i)
  rw [sum_add_distrib] at total
  exact total.trans (add_le_add_right estimate _)

#print axioms transfer
end PrefixViews
