import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SurvivingJumps

/-- On a line from the minus cell to the plus cell, the two gradients
    of a gated comparison differ by a routed change and a local source. -/
theorem source (a b u v : ℝ) :
    b*v - a*u = b*(v-u) + (b-a)*u := by ring

/-- Combine every downstream path before charging a jump. The caller
    supplies the forward derivative changes and the backward adjoints. -/
theorem routed {ι : Type} [Fintype ι]
    (delta localTerm adj cost : ι → ℝ) (coeff : ι → ι → ℝ)
    (forward : ∀ i, delta i = localTerm i + ∑ j, coeff i j * delta j)
    (backward : ∀ j, adj j = cost j + ∑ i, adj i * coeff i j) :
    ∑ j, cost j * delta j = ∑ i, adj i * localTerm i := by
  have h : (∑ j, adj j * delta j) =
      (∑ j, cost j * delta j) + ∑ i, ∑ j, adj i * coeff i j * delta j := by
    rw [Finset.sum_comm (f := fun i j => adj i * coeff i j * delta j),
      ← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro j _
    rw [backward j, add_mul, Finset.sum_mul]
  have k : (∑ i, adj i * delta i) =
      (∑ i, adj i * localTerm i) + ∑ i, ∑ j, adj i * coeff i j * delta j := by
    rw [← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro i _
    conv => lhs; rw [forward i, mul_add, Finset.mul_sum]
    simp only [mul_assoc]
  exact add_right_cancel (h.symm.trans k)

theorem positive {ι : Type} [Fintype ι] (weight : ι → ℝ)
    (jump : 0 < ∑ i, weight i) : ∃ i, 0 < weight i := by
  by_contra h
  have h' : ∀ i, weight i ≤ 0 := fun i => le_of_not_gt (fun hp => h ⟨i, hp⟩)
  exact (not_le.mpr jump) (Finset.sum_nonpos (fun i _ => h' i))

#print axioms source
#print axioms routed
#print axioms positive

end SurvivingJumps
