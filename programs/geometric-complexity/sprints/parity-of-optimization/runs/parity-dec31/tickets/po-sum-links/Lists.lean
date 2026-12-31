import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith

namespace WordLists
open Finset
variable {I W A : Type*} [Fintype I]

def visible (r : ℝ) (S : Set W) : Set W := if 0 < r then S else ∅

theorem induced (r : I → ℝ) (c : I → W → ℝ) (w : W)
    (hr : ∀ i, 0 ≤ r i) (hc : ∀ i, 0 ≤ c i w) :
    (0 < ∑ i, c i w * r i) ↔ ∃ i, w ∈ visible (r i) {x | 0 < c i x} := by
  constructor
  · intro h
    by_contra h'
    have hz : ∑ i, c i w * r i = 0 := by
      apply sum_eq_zero
      intro i _
      rcases (hr i).eq_or_lt with hi|hi
      · rw [← hi, mul_zero]
      rw [show c i w = 0 from le_antisymm (le_of_not_gt (fun hp => h' ⟨i,by
        simp [visible, hi, hp]⟩)) (hc i),zero_mul]
    linarith
  · rintro ⟨i, hi⟩
    by_cases hp : 0 < r i
    · have hw : 0 < c i w := by simpa [visible,hp] using hi
      exact sum_pos' (fun j _ => mul_nonneg (hc j) (hr j))
        ⟨i,mem_univ i,mul_pos hw hp⟩
    · simp [visible,hp] at hi

theorem width [Fintype A] [DecidableEq (Set W)] (r : A → ℝ) (S : A → Set W) :
    (univ.image (fun a => visible (r a) (S a))).card ≤ (univ.image S).card + 1 := by
  apply le_trans _ (card_insert_le ∅ (univ.image S))
  apply card_le_card
  intro b hb
  obtain ⟨a,ha,rfl⟩ := mem_image.mp hb
  by_cases h : 0 < r a
  · exact mem_insert.mpr (Or.inr (mem_image.mpr ⟨a,ha,by simp [visible,h]⟩))
  · simp [visible,h]

/-- Arbitrary overlaps are allowed. This is a simultaneous choice of
    coefficients for one word on one code, before multiplication by eta. -/
theorem splitMass (S : I → Set W) (w : W) (m : ℝ) (u : I → ℝ)
    (hu : ∀ i, 0 < u i) (hm : 0 ≤ m) (he : 0 < m ↔ ∃ i, w ∈ S i) :
    ∃ c : I → ℝ, (∀ i, 0 ≤ c i) ∧ (∀ i, 0 < c i ↔ w ∈ S i) ∧
        (∑ i, c i * u i) = m := by
  classical
  rcases hm.eq_or_lt with hz | hp
  · refine ⟨fun _ => 0, fun _ => le_rfl, ?_, by simp [← hz]⟩
    intro i
    exact ⟨fun h => False.elim (lt_irrefl _ h),
      fun h => False.elim ((ne_of_lt (he.mpr ⟨i,h⟩)) hz)⟩
  let f := fun i => if w ∈ S i then u i else 0
  have hf (i : I) : 0 ≤ f i := by
    dsimp [f]
    split
    · exact (hu i).le
    · exact le_rfl
  obtain ⟨j,hj⟩ := he.mp hp
  have ht : 0 < ∑ i, f i :=
    sum_pos' (fun i _ => hf i) ⟨j, mem_univ _, by simpa [f,hj] using hu j⟩
  let v := m / ∑ i, f i
  have hv : 0 < v := div_pos hp ht
  refine ⟨fun i => if w ∈ S i then v else 0, ?_, ?_, ?_⟩
  · intro i
    dsimp only
    split
    · exact hv.le
    · exact le_rfl
  · intro i
    by_cases h : w ∈ S i <;> simp [h,hv]
  · have hr (i : I) : (if w ∈ S i then v else 0) * u i = v * f i := by
      by_cases h : w ∈ S i <;> simp [f,h]
    simp_rw [hr, ← mul_sum]
    exact div_mul_cancel₀ _ ht.ne'

#print axioms induced
#print axioms width
#print axioms splitMass
end WordLists
