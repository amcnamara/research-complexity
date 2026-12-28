import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace AxisBits
open Finset
variable {ι κ τ : Type} [Fintype ι] [Fintype κ] [Fintype τ]

/-- Positions are ranks only in the observed first-column order.
A wrap lands at zero. A nonwrap may initially jump. -/
def dropAt (i j a : ℕ) : ℤ :=
  (if j = 0 then 1 else 0) + (if i ≤ a then 1 else 0) -
  (if j ≤ a then 1 else 0)

theorem bit (i j a : ℕ) (move : j = 0 ∨ i < j) :
    (dropAt i j a = 0 ∨ dropAt i j a = 1) ∧
    (dropAt i j a = 1 ↔ i ≤ a ∧ (j = 0 ∨ a < j)) := by
  unfold dropAt
  split_ifs <;> omega

/-- A second positive drop is incompatible with unit mass.
Here i ranges over candidate representative names after conditioning. -/
theorem representative (inCut before after hit : ι → ℝ)
    (edge : ∀ i, hit i = inCut i + before i - after i)
    (balance : ∑ i, before i = ∑ i, after i)
    (corner : ∑ i, inCut i = 1)
    (pos : ∀ i, 0 ≤ hit i) :
    (∑ i, hit i = 1) ∧
    (∀ a, hit a = 1 → ∀ b, b ≠ a → hit b = 0) := by
  have one : ∑ i, hit i = 1 := by
    simp only [edge, sum_sub_distrib, sum_add_distrib, balance, corner, add_sub_cancel_right]
  refine ⟨one, ?_⟩
  intro a ha b hba
  classical
  have rest := sum_erase_add univ hit (mem_univ a)
  rw [one, ha, add_eq_right] at rest
  have le := single_le_sum (f := hit) (s := univ.erase a)
    (fun i _ => pos i) (mem_erase.mpr ⟨hba, mem_univ _⟩)
  exact le_antisymm (le.trans rest.le) (pos b)

/-- No anchored observation may lie in the interior of an edge,
including beyond a proposed wrap source. -/
theorem adjacent (i j a : ℕ) (move : j = 0 ∨ i < j)
    (unique : dropAt i j a = 1 → i = a) (lt : i < a) :
    0 < j ∧ j ≤ a := by
  have same := (bit i j a move).2
  omega

/-- Extend each finer atom by a representative, then discard the extra
fields. No independence is used between the retained and deleted fields.
The index i can already include all other chosen representatives. -/
theorem forget (coarse : ι → ℝ) (fine : ι → κ → ℝ) (w : ι → κ → τ → ℝ)
    (project : ∀ i, ∑ b, fine i b = coarse i)
    (unit : ∀ i b, ∑ z, w i b z = fine i b) :
    (∑ i, ∑ z, ∑ b, w i b z) = ∑ i, coarse i := by
  refine sum_congr rfl ?_
  intro i _
  rw [sum_comm]
  simp only [unit, project]

#print axioms bit
#print axioms representative
#print axioms adjacent
#print axioms forget
end AxisBits
