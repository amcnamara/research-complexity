import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

/- Tests the published max-versus-sum comparison.
   Indices are all the coordinates except the anchor singleton. -/
namespace AnchorPatches
open Finset

variable {ι : Type} [Fintype ι] [DecidableEq ι]
variable (w : ι → ℝ)

private lemma mask (S : Finset ι) :
    ∑ i ∈ S, w i = ∑ i, if i ∈ S then w i else 0 := by
  rw [← sum_filter]
  simp

lemma bound (S : Finset ι) :
    ∑ i ∈ S, w i ≤ ∑ i, max 0 (w i) := by
  rw [mask w S]
  apply sum_le_sum
  intro i _
  split
  · exact le_max_right _ _
  · exact le_max_left _ _

theorem exactPatch (S : Finset ι)
    (pos : ∀ i ∈ S, 0 < w i) (neg : ∀ i ∉ S, w i < 0) :
    ∑ i, max 0 (w i) = ∑ i ∈ S, w i := by
  rw [mask w S]
  apply sum_congr rfl
  intro i _
  split
  · exact max_eq_right (pos _ ‹_›).le
  · exact max_eq_left (neg _ ‹_›).le

theorem uniqueOther (S T : Finset ι)
    (pos : ∀ i ∈ S, 0 < w i) (neg : ∀ i ∉ S, w i < 0)
    (diff : T ≠ S) :
    ∑ i ∈ T, w i < ∑ i ∈ S, w i := by
  rw [mask, mask w S]
  apply sum_lt_sum
  · intro i _
    by_cases h : i ∈ T <;> by_cases h' : i ∈ S <;> simp only [h,h',if_true,if_false]
    · exact le_rfl
    · exact (neg _ h').le
    · exact (pos _ h').le
    · exact le_rfl
  · obtain ⟨i,hi⟩ := Classical.not_forall.mp (mt Finset.ext diff)
    refine ⟨i,mem_univ i,?_⟩
    by_cases h : i ∈ T
    · have h' : i ∉ S := fun his => hi (iff_of_true h his)
      simpa [h,h'] using neg i h'
    · have h' : i ∈ S := by
        by_contra his
        exact hi (iff_of_false h his)
      simpa [h,h'] using pos i h'

/-- A vertex containing the anchor and any other bit contains a penalized pair.
    No restriction on the anchor coordinate a is needed. -/
theorem anchorLoss (T : Finset ι) (a : ℝ) (i : ι)
    (hi : i ∈ T) (pen : w i < -(∑ j, max 0 (w j))) :
    a + (∑ j ∈ T, w j) < a := by
  linarith [bound w (T.erase i), sum_erase_add T w hi]

/-- One exceptional coordinate can shift the terminal comparison by one.
    'u' is the price and 'v' the target support indicator. -/
theorem exception (u : ι → ℝ) (v : ι → ℝ) (i : ι)
    (off : ∀ j, j ≠ i → max 0 (u j) = v j * u j)
    (on : max 0 (u i) = v i * u i + 1) :
    ∑ j, max 0 (u j) = (∑ j, v j * u j) + 1 := by
  have same : ∑ j ∈ univ.erase i, max 0 (u j) = ∑ j ∈ univ.erase i, v j * u j :=
    sum_congr rfl (fun j hj => off j (mem_erase.mp hj).1)
  rw [← sum_erase_add univ (fun j => max 0 (u j)) (mem_univ i),
      ← sum_erase_add univ (fun j => v j * u j) (mem_univ i), same, on, add_assoc]

#print axioms exactPatch
#print axioms uniqueOther
#print axioms anchorLoss
#print axioms exception
end AnchorPatches
