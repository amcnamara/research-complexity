import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OrderedEndpoints
open Finset

/-- A prescribed child of a split loses at least the floor less the
    refinement error. No minimality of that child is assumed. -/
theorem paid (parent child sibling rest u e : ℝ) (hr : 0 ≤ rest)
    (hs : u ≤ sibling)
    (ha : |parent - (child+sibling+rest)| ≤ e) :
    child ≤ parent - (u-e) := by
  linarith [(abs_le.mp ha).1]

/-- Even if the heavier child is always prescribed, b splits cannot persist. -/
theorem forced (mass : ℕ → ℝ) (u e : ℝ) (b : ℕ)
    (initial : mass 0 ≤ 1)
    (step : ∀ i < b, mass (i+1) ≤ mass i - (u-e))
    (budget : 1 - (b : ℝ) * (u-e) < u) : mass b < u := by
  have h (i : ℕ) (hi : i ≤ b) : mass i ≤ 1 - (i : ℝ) * (u-e) := by
    induction i with
    | zero => simpa using initial
    | succ i ih =>
      rw [Nat.cast_succ, add_mul]
      linarith [step i hi, ih (Nat.le_of_succ_le hi)]
  exact lt_of_le_of_lt (h b le_rfl) budget

/-- Under the uniform measure the endpoint product test has mean one
    once all its nonconstant terms have zero mean. -/
theorem product_mean {ι Ω : Type*} [Fintype ι] [Fintype Ω]
    (x : ι → Ω → ℝ)
    (kill : ∀ s : Finset ι, s.Nonempty → ∑ w : Ω, ∏ i ∈ s, x i w = 0) :
    ∑ w : Ω, ∏ i : ι, (1+x i w) = (Fintype.card Ω : ℝ) := by
  classical
  have eq (w : Ω) :
      ∏ i : ι, (1+x i w) = ∑ s ∈ (univ : Finset ι).powerset, ∏ i ∈ s, x i w := by
    simpa [add_comm] using Finset.prod_add_one (s := univ) (f := fun i => x i w)
  simp_rw [eq]
  rw [sum_comm, sum_eq_single_of_mem ∅ (by simp)]
  · simp
  · intro s _ hs
    exact kill s (nonempty_iff_ne_empty.mpr hs)

#print axioms paid
#print axioms forced
#print axioms product_mean
end OrderedEndpoints
