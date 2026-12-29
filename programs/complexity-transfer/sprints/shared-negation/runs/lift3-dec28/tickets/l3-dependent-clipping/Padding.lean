import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith

namespace DependentClipping

theorem compensate (a k y : ℕ) (hy : y ≤ 1) (test : Prop)
    (onSlice : a = k → (test ↔ y = 0)) :
    k + 1 ≤ a + 1 - y ↔ (k + 1 ≤ a ∨ (k ≤ a ∧ test)) := by
  by_cases h : a = k
  · rw [onSlice h]
    omega
  omega

/-- Integer sums allow cancellation. Nonnegativity of the supplied padding
is verified separately from the count identity. -/
theorem padded {ι : Type} (args : Finset ι) (weights values : ι → ℤ)
    (outside total shift : ℤ)
    (budget : outside + ∑ i ∈ args, weights i = total) :
    (∑ i ∈ args, values i) + shift +
      (∑ i ∈ args, (weights i + 1 - values i)) + outside =
      total + args.card + shift := by
  rw [Finset.sum_sub_distrib, Finset.sum_add_distrib]
  simp only [Finset.sum_const, nsmul_eq_mul, mul_one]
  linarith

theorem binRead (count width bin offset y : ℕ) (hy : y ≤ 1)
    (lo : bin * width ≤ count) (hi : count < (bin + 1) * width) :
    ((bin + 1) * width + offset ≤ count + offset + width * y) ↔ y = 1 := by
  rw [Nat.add_mul, one_mul] at hi ⊢
  have cases : y = 0 ∨ y = 1 := by omega
  rcases cases with rfl | rfl <;> simp <;> omega

#print axioms compensate
#print axioms padded
#print axioms binRead
end DependentClipping
