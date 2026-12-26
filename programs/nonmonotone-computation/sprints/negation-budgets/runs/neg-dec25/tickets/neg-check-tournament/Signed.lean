import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

/- Finite signed sums. Delete atoms having a winner, then apply the *same*
   remaining law to every surviving column of the exact identity. -/
noncomputable section
namespace TournamentCheck
open Finset
variable {X V C : Type} [Fintype X] [Fintype V] [Fintype C]

def value (μ f : X → ℝ) := ∑ x, μ x * f x

def keep (μ : X → ℝ) (star : V → X → Prop) (x : X) : ℝ := by
  classical
  exact if ∃ v, star v x then 0 else μ x

def meetStar (f : X → ℝ) (star : V → X → Prop) (v : V) (x : X) : ℝ := by
  classical
  exact if star v x then f x else 0

variable (μ : X → ℝ) (star : V → X → Prop)
    (exclusive : ∀ x v w, star v x → star w x → v = w)

include exclusive in
theorem delete (f : X → ℝ) :
    value (keep μ star) f = value μ f - ∑ v, value μ (meetStar f star v) := by
  classical
  unfold value
  rw [sum_comm (s := (univ : Finset V)), ← sum_sub_distrib]
  apply sum_congr rfl
  intro x _
  by_cases yes : ∃ v, star v x
  · obtain ⟨v, hv⟩ := yes
    have atMost (w : V) (_ : w ∈ univ) (ne : w ≠ v) :
        μ x * meetStar f star w x = 0 := by
      have no : ¬star w x := fun h => ne (exclusive x w v h hv)
      simp [meetStar, no]
    rw [sum_eq_single_of_mem v (mem_univ v) atMost]
    simp [keep, show ∃ w, star w x from ⟨v,hv⟩, meetStar, hv]
  · have no (v : V) : ¬star v x := fun h => yes ⟨v,h⟩
    simp [keep, yes, meetStar, no]

include exclusive in
theorem normalized (unit : value μ (fun _ => 1) = 1)
    (zero : ∀ v, value μ (meetStar (fun _ => 1) star v) = 0) :
    value (keep μ star) (fun _ => 1) = 1 := by
  rw [delete μ star exclusive]
  simp [zero, unit]

theorem star_refinement (f : X → ℝ) (forces : ∀ x, f x ≠ 0 → ∃ v, star v x) :
    value (keep μ star) f = 0 := by
  classical
  apply sum_eq_zero
  intro x _
  by_cases h : f x = 0
  · rw [h, mul_zero]
  · simp [keep, forces x h]

include exclusive in
theorem triangle_refinement (f : X → ℝ) (vanish : value μ f = 0)
    (extra : ∀ v, value μ (meetStar f star v) = 0) :
    value (keep μ star) f = 0 := by
  rw [delete μ star exclusive]
  simp [vanish, extra]

/-- The mass bound uses the full-domain column cap for one signed law.
    The pointwise identity may use real coefficients of either sign. -/
theorem mass (unit : value μ (fun _ => 1) = 1)
    (c : C → ℝ) (f : C → X → ℝ) (exactness : ∀ x, ∑ i, c i * f i x = 1)
    (cap : ℝ) (column : ∀ i, |value μ (f i)| ≤ cap) :
    1 ≤ (∑ i, |c i|)*cap := by
  have signedOne : ∑ i, c i * value μ (f i) = 1 := by
    calc
      _ = ∑ x, μ x * ∑ i, c i * f i x := by
        simp only [value, mul_sum]
        rw [sum_comm]
        apply sum_congr rfl
        intro x _
        apply sum_congr rfl
        intro i _
        ring
      _ = _ := by simpa [value, exactness] using unit
  calc
    _ = |∑ i, c i * value μ (f i)| := by rw [signedOne, abs_one]
    _ ≤ ∑ i, |c i * value μ (f i)| := abs_sum_le_sum_abs _ _
    _ ≤ _ := by
      rw [sum_mul]
      apply sum_le_sum
      intro i _
      rw [abs_mul]
      exact mul_le_mul_of_nonneg_left (column i) (abs_nonneg _)

#print axioms delete
#print axioms normalized
#print axioms star_refinement
#print axioms triangle_refinement
#print axioms mass
end TournamentCheck
