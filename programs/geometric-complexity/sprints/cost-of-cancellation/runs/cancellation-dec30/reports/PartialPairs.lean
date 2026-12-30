import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PartialPairs

/-- A change of state on only one side has to be paid for by one
    previous state difference or one input difference. -/
theorem payment {α β : Type*} [DecidableEq α] [DecidableEq β]
    (step : α → β → α) (u v : α) (a b : β) :
    (if step u a = step v b then 0 else 1 : ℕ) ≤
    (if u = v then 0 else 1 : ℕ) + (if a = b then 0 else 1 : ℕ) := by
  by_cases h : u = v <;> by_cases k : a = b <;> simp [h, k] <;> split <;> decide

/-- The sum of the local charges, including both boundary states. -/
theorem telescope {m : ℕ} (d : ℕ → ℝ) (cost : ℕ → ℝ) :
    ∑ i ∈ Finset.range m, (d i + cost i - d (i+1)) =
      d 0 + (∑ i ∈ Finset.range m, cost i) - d m := by
  induction m with
  | zero => simp
  | succ n ih => rw [Finset.sum_range_succ, Finset.sum_range_succ, ih]; ring

/-- One bounded product with a baseline that also works at saturation. -/
theorem boundedProduct (x y b : ℝ) (hx : |x| ≤ b) (hy : |y| ≤ 1) :
    0 ≤ b+x ∧ 0 ≤ b-x ∧ 0 ≤ 1+y ∧ 0 ≤ 1-y ∧
    ((b+x)*(1+y)+(b-x)*(1-y))/2 = b+x*y := by
  rw [abs_le] at hx hy
  refine ⟨by linarith [hx.1], by linarith [hx.2], by linarith [hy.1],
    by linarith [hy.2], ?_⟩
  ring

/-- Orthogonal signs on extra rows cancel the extra signed term without
    conditioning on a row of the table. -/
theorem copyAverage (d r u extra : ℝ) :
    ((2*d+r*(u+extra))+(2*d+r*(u-extra)))/4 = d+(r/2)*u := by ring

/-- After the concentration test, each label admits disjoint copies. -/
theorem copies (total active mean : ℝ)
    (ht : 3*mean/4 ≤ total) (ha : active ≤ 3*mean/8) :
    active ≤ total-active := by linarith

#print axioms payment
#print axioms telescope
#print axioms boundedProduct
#print axioms copyAverage
#print axioms copies

end PartialPairs
