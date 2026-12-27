import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Two-column rearrangement after removing the shared labels.
Each old and each new column individually hits the same demand. -/
namespace Recolor
open Finset

/-- A demand split in two ways has witnesses opposite in both colorings.
The predicates encode the two colorings of its available labels. -/
theorem witnesses {I : Type} (p q : I → Prop)
    (a : ∃ i, p i) (b : ∃ i, ¬p i) (c : ∃ i, q i) (d : ∃ i, ¬q i) :
    ∃ i j, p i ∧ ¬p j ∧ (q i ↔ ¬q j) := by
  classical
  obtain ⟨i, hi⟩ := a
  obtain ⟨j, hj⟩ := b
  obtain ⟨u, hu⟩ := c
  obtain ⟨v, hv⟩ := d
  by_cases x : q i <;> by_cases y : q j
  · by_cases z : p v
    · exact ⟨v, j, z, hj, by simp [hv, y]⟩
    · exact ⟨i, v, hi, z, by simp [x, hv]⟩
  · exact ⟨i, j, hi, hj, by simp [x, y]⟩
  · exact ⟨i, j, hi, hj, by simp [x, y]⟩
  · by_cases z : p u
    · exact ⟨u, j, z, hj, by simp [hu, y]⟩
    · exact ⟨i, u, hi, z, by simp [x, hu]⟩

/-- A simultaneous switch at a maximum of the total squared trace sizes. -/
theorem cut {C : Type} [Fintype C] (a b v : C → ℤ)
    (optimal : ∑ i, ((a i - v i)^2 + (b i + v i)^2) ≤ ∑ i, ((a i)^2 + (b i)^2)) :
    0 ≤ ∑ i, v i * (a i - b i - v i) := by
  have aux : (∑ i, ((a i)^2 + (b i)^2)) -
      (∑ i, ((a i - v i)^2 + (b i + v i)^2)) =
      2 * ∑ i, v i * (a i - b i - v i) := by
    rw [← sum_sub_distrib, mul_sum]
    apply sum_congr rfl
    intro i _
    ring
  linarith

/-- When all selected sizes agree, each selected imbalance vanishes. -/
theorem balance {C : Type} [Fintype C] (v : C → ℤ)
    (ineq : 0 ≤ ∑ i, v i * (0 - v i)) (j : C) : v j = 0 := by
  have nonpos : ∀ i, v i * (0 - v i) ≤ 0 := fun i => by nlinarith [sq_nonneg (v i)]
  have single := single_le_sum (s := univ) (f := fun i => -(v i * (0 - v i)))
    (fun i _ => neg_nonneg.mpr (nonpos i)) (mem_univ j)
  rw [sum_neg_distrib] at single
  by_contra h
  have bound : -(v j * (0 - v j)) ≤ 0 := le_trans single (neg_nonpos.mpr ineq)
  nlinarith only [bound, sq_pos_of_ne_zero h]

#print axioms witnesses
#print axioms cut
#print axioms balance
end Recolor
