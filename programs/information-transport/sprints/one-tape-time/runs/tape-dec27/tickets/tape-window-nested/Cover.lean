import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Card

/-! An actual covering pool, allowing a different column for each box. -/
namespace WindowBoxes

open Finset Fintype

variable {α ι β : Type} [Fintype ι] [Fintype β]

/-- Index all trial boxes by ι and encode a column's restriction on
one box by a value in β. Some column has a covering pool of other
columns of size at most the number of boxes. -/
theorem cover (A : Finset α) (code : ι → α → β)
    (many : Fintype.card ι * Fintype.card β < #A) :
    ∃ x ∈ A, ∃ B : Finset α, B ⊆ A ∧ x ∉ B ∧ #B ≤ Fintype.card ι ∧
    ∀ i, ∃ y ∈ B, code i y = code i x := by
  classical
  have dup : ∃ x : ↥A, ∀ i, ∃ y : ↥A, y ≠ x ∧ code i y = code i x := by
    by_contra! unique
    choose idx good using unique
    let tag := fun x : ↥A => (idx x, code (idx x) x)
    have inj : Function.Injective tag := by
      intro x y eq
      by_contra ne
      have coord : idx x = idx y := congrArg Prod.fst eq
      have same : code (idx x) x = code (idx y) y := congrArg Prod.snd eq
      rw [← coord] at same
      exact good x y (Ne.symm ne) same.symm
    apply Nat.not_le_of_lt many
    simpa only [Fintype.card_coe, Fintype.card_prod] using Fintype.card_le_of_injective tag inj
  obtain ⟨x, alt⟩ := dup
  choose other diff eq using alt
  let f := fun i => (other i).val
  refine ⟨x.val, x.property, univ.image f, ?_, ?_, ?_, ?_⟩
  · intro y hy
    obtain ⟨i, _, rfl⟩ := mem_image.mp hy
    exact (other i).property
  · intro hx
    obtain ⟨i, _, h⟩ := mem_image.mp hx
    exact diff i (Subtype.ext h)
  · exact card_image_le.trans_eq card_univ
  · intro i
    exact ⟨f i, mem_image_of_mem f (mem_univ i), eq i⟩

#print axioms cover
end WindowBoxes
