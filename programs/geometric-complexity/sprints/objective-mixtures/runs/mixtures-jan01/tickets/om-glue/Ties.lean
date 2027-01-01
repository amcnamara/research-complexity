import Mathlib.LinearAlgebra.Dimension.Finrank
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Powerset

open Finset Module
namespace MixtureTies

/-- The left and right positions a,b are numbered starting at one.
    The selector contributes if and only if a is later than b.
    The right bank shows the complement of the prefix. -/
def hits (a b t : ℕ) : ℕ :=
  (if b < a then 1 else 0) + (if a ≤ t then 1 else 0) + (if t < b then 1 else 0)

theorem prefix_hits (a b t : ℕ) : hits a b t = 1 ∨ hits a b t = 2 := by
  unfold hits
  split_ifs <;> omega

theorem opposite (a b t : ℕ) (h : (a ≤ t ∧ t < b) ∨ (b ≤ t ∧ t < a)) :
    (if a < b then 1 else 0) + (if a ≤ t then 1 else 0) +
      (if t < b then 1 else 0) = (if a < b then (3 : ℕ) else 0) := by
  split_ifs <;> omega

variable {X I : Type} [Fintype I] [Fintype X] [DecidableEq I]
variable (u v : I → X → ℝ)
noncomputable def supp (x : X) : Finset I := univ.filter fun i => 0 < u i x
noncomputable def scope (x : X) := Submodule.span ℝ (v '' (supp u x : Set I))

/-- A basis of the opposite profiles from the paying set still
    distinguishes the price against every other price. -/
theorem basis_code
    (hu : ∀ i x, 0 ≤ u i x) (hv : ∀ i x, 0 ≤ v i x)
    (diag : ∀ x, ∑ i, u i x * v i x = 0)
    (off : ∀ x y, x ≠ y → 0 < ∑ i, u i x * v i y) (x : X) :
    ∃ J : Finset I, J ⊆ supp u x ∧ J.card ≤ finrank ℝ (scope u v x) ∧
      ∀ y, (∀ i ∈ J, v i y = 0) ↔ x = y := by
  classical
  let w : {i // i ∈ supp u x} → X → ℝ := fun i => v i.1
  obtain ⟨κ, a, ha, he, hlin⟩ := exists_linearIndependent' ℝ w
  letI := Fintype.ofInjective a ha
  let f : κ → I := fun k => (a k).1
  have sub : univ.image f ⊆ supp u x := by
    intro i hi
    obtain ⟨k, _, rfl⟩ := mem_image.mp hi
    exact (a k).2
  refine ⟨univ.image f, sub, ?_, ?_⟩
  · refine card_image_le.trans ?_
    rw [card_univ, ← finrank_span_eq_card hlin]
    apply Submodule.finrank_mono
    apply Submodule.span_mono
    rintro _ ⟨k, rfl⟩
    exact ⟨(a k).1, (a k).2, rfl⟩
  intro y
  constructor
  · intro zero
    by_contra ne
    apply (ne_of_gt (off x y ne))
    apply sum_eq_zero
    intro i _
    by_cases hp : 0 < u i x
    · have hm : v i ∈ Submodule.span ℝ (Set.range (w ∘ a)) := by
        rw [he]
        exact Submodule.subset_span ⟨⟨i, mem_filter.mpr ⟨mem_univ i, hp⟩⟩, rfl⟩
      have hz : v i y = 0 := by
        refine Submodule.span_induction (p := fun l _ => l y = 0) ?_ ?_ ?_ ?_ hm
        · rintro _ ⟨k, rfl⟩
          exact zero (f k) (mem_image.mpr ⟨k, mem_univ k, rfl⟩)
        · rfl
        · intro l m _ _ hl hm'
          simp [hl, hm']
        · intro c l _ hl
          simp [hl]
      rw [hz, mul_zero]
    · rw [le_antisymm (le_of_not_gt hp) (hu i x), zero_mul]
  · rintro rfl i hi
    have hp := (mem_filter.mp (sub hi)).2
    have bound := single_le_sum (f := fun j => u j x * v j x)
      (fun j _ => mul_nonneg (hu j x) (hv j x)) (mem_univ i)
    rw [diag x] at bound
    exact le_antisymm (le_of_not_gt fun h => (not_lt_of_ge bound) (mul_pos hp h)) (hv i x)

/-- No genericity or uniqueness of representations is required. -/
theorem few
    (hu : ∀ i x, 0 ≤ u i x) (hv : ∀ i x, 0 ≤ v i x)
    (diag : ∀ x, ∑ i, u i x * v i x = 0)
    (off : ∀ x y, x ≠ y → 0 < ∑ i, u i x * v i y) (s : ℕ) :
    (univ.filter fun x => finrank ℝ (scope u v x) ≤ s).card ≤
      ∑ j ∈ range (s+1), (Fintype.card I).choose j := by
  classical
  choose code _ size char using basis_code u v hu hv diag off
  let B := (range (s+1)).biUnion fun j => powersetCard j (univ : Finset I)
  refine le_trans (b := B.card) (card_le_card_of_injOn code ?_ ?_) ?_
  · intro x hx
    have hs := (size x).trans (mem_filter.mp hx).2
    exact mem_biUnion.mpr ⟨_, mem_range.mpr (Nat.lt_succ_of_le hs),
      mem_powersetCard.mpr ⟨subset_univ _, rfl⟩⟩
  · intro x _ y _ h
    apply (char x y).mp
    rw [h]
    exact (char y y).mpr rfl
  · unfold B
    refine card_biUnion_le.trans ?_
    simp only [card_powersetCard, card_univ, le_refl]

#print axioms prefix_hits
#print axioms opposite
#print axioms basis_code
#print axioms few
end MixtureTies
