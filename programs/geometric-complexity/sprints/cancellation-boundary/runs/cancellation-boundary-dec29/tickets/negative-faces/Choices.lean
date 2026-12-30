import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SignedChoices

/-- The same shift serves all slots of a support gate, including
    slots which never use this particular input. -/
theorem shift (l u c x y : ℝ) (hl : -l ≤ c) (hu : c ≤ u) :
    0 ≤ l+c ∧ 0 ≤ u-c ∧
    (l+c)*x+(u-c)*y = c*(x-y)+(l*x+u*y) := by
  refine ⟨by linarith, by linarith, ?_⟩
  ring

/-- Every optimizer and every suboptimality gap survive the shift. -/
theorem ties (f g p q b : ℝ) (hf : p = f+b) (hg : q = g+b) :
    p-q = f-g ∧ (p = q ↔ f = g) := by
  constructor
  · linarith
  · constructor <;> intro h <;> linarith

/-- Telescoping the perspective inequalities. mass is total demand,
    src the demand at the output, a i j is routed to producer j by gate i. -/
theorem telescope {ι : Type} [Fintype ι]
    (mass src value delivered : ι → ℝ) (a : ι → ι → ℝ)
    (balance : ∀ j, mass j = src j + ∑ i, a i j) :
    (∑ i, (mass i * value i - delivered i - ∑ j, a i j * value j)) =
      (∑ j, src j * value j) - ∑ i, delivered i := by
  rw [Finset.sum_sub_distrib, Finset.sum_sub_distrib]
  have h : (∑ j, mass j * value j) =
      (∑ j, src j * value j) + ∑ i, ∑ j, a i j * value j := by
    rw [Finset.sum_comm (f := fun i j => a i j * value j), ← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro j _
    rw [balance, add_mul, Finset.sum_mul]
  rw [h]
  ring

#print axioms shift
#print axioms ties
#print axioms telescope

end SignedChoices
