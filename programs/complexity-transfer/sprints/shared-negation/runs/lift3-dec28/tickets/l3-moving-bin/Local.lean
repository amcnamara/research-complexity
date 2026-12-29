import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Ring

open Finset

namespace MovingBin
variable {V I : Type} [Fintype V] [Fintype I]

/-- A noninteracting pair cancels by flipping one of its coordinates. -/
theorem swapCancel (f g : V → ℤ) (swap : V ≃ V)
    (anti : ∀ x, f (swap x) = -f x)
    (keep : ∀ x, g (swap x) = g x) :
    ∑ x, f x * g x = 0 := by
  have e : ∑ x, f (swap x) * g (swap x) = ∑ x, f x * g x :=
    Equiv.sum_comp swap (fun x => f x * g x)
  simp only [anti, keep, neg_mul, sum_neg_distrib] at e
  omega

/-- Use an oriented edge value per index and endpoint. The budget counts
ordered interacting pairs, including the diagonal, on the uniform cube. -/
theorem localBound (s : I → V → ℤ) (f : V → ℤ) (p : I → I → ℤ)
    (corr : ∀ i j, ∑ x, s i x * s j x ≤ p i j * (Fintype.card V : ℤ))
    (sign : ∀ x, (f x)^2 = 1) :
    (∑ i, ∑ x, s i x * f x)^2 ≤
      (∑ i, ∑ j, p i j) * (Fintype.card V : ℤ) ^ 2 := by
  have square : ∑ x, (∑ i, s i x)^2 ≤
      (∑ i, ∑ j, p i j) * (Fintype.card V : ℤ) := by
    simp only [sq, sum_mul, mul_sum]
    rw [sum_comm]
    apply sum_le_sum
    intro i _
    rw [sum_comm]
    apply sum_le_sum
    intro j _
    simp only [mul_comm (s j _)]
    exact corr i j
  have hf : ∑ x, (f x)^2 = (Fintype.card V : ℤ) := by simp [sign]
  have h := sum_mul_sq_le_sq_mul_sq univ (fun x => ∑ i, s i x) f
  rw [hf] at h
  simp only [sum_mul] at h
  rw [sum_comm]
  apply le_trans h
  rw [sq, ← mul_assoc, ← sum_mul]
  exact mul_le_mul_of_nonneg_right square (Int.natCast_nonneg _)

#print axioms swapCancel
#print axioms localBound
end MovingBin
