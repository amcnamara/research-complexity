import Mathlib.Data.Finset.Prod
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset

/- Remove words which, at some boundary chosen later, have no other
   suffix in the original class disagreeing in all remaining positions.
   The suffix in the other class is allowed to survive a different message. -/
namespace Trim
open Finset
variable {Q : Type} [Fintype Q] {k : ℕ}

abbrev Word (k : ℕ) (Q : Type) := Fin k → Q

def front (j : ℕ) (x : Word k Q) (i : Fin k) : Option Q :=
  if i.val < j then some (x i) else none

def mate (C : Finset (Word k Q)) (j : ℕ) (x : Word k Q) :=
  ∃ y ∈ C, front j x = front j y ∧ ∀ i : Fin k, j ≤ i.val → x i ≠ y i

open Classical in
noncomputable def bad (C : Finset (Word k Q)) (j : ℕ) :=
  C.filter fun x => ¬mate C j x

theorem price (C : Finset (Word k Q)) (j : ℕ) :
    (bad C j).card * Fintype.card Q ≤ k * Fintype.card (Word k Q) := by
  classical
  let B := bad C j
  let R := B.image (front j)
  have rep (h : ↥R) : ∃ u ∈ B, front j u = h.val := mem_image.mp h.property
  choose leader member same using rep
  let T (i : Fin k) := B.filter fun x => j ≤ i.val ∧
    ∃ h : ↥R, front j x = h.val ∧ x i = leader h i
  have cover : B ⊆ univ.biUnion T := by
    intro x hx
    let h : ↥R := ⟨front j x,mem_image_of_mem _ hx⟩
    have no := (mem_filter.mp (member h)).2
    have he : ∃ i : Fin k, j ≤ i.val ∧ x i = leader h i := by
      by_contra hn
      exact no ⟨x,(mem_filter.mp hx).1,same h,fun i hi e => hn ⟨i,hi,e.symm⟩⟩
    obtain ⟨i,hi,eq⟩ := he
    exact mem_biUnion.mpr ⟨i,mem_univ _,mem_filter.mpr ⟨hx,hi,h,rfl,eq⟩⟩
  have slice (i : Fin k) : (T i).card * Fintype.card Q ≤ Fintype.card (Word k Q) := by
    rw [← card_univ,← card_univ,← card_product]
    refine card_le_card_of_injOn (fun w => Function.update w.1 i w.2)
      (fun _ _ => mem_univ _) ?_
    rintro ⟨x,a⟩ hx ⟨y,b⟩ hy eq
    obtain ⟨hi,v,hv,ex⟩ := (mem_filter.mp (mem_product.mp hx).1).2
    obtain ⟨_,w,hw,ey⟩ := (mem_filter.mp (mem_product.mp hy).1).2
    change Function.update x i a = Function.update y i b at eq
    have outside (t : Fin k) (ne : t ≠ i) : x t = y t := by
      simpa [Function.update_of_ne ne] using congrFun eq t
    have key : v = w := by
      apply Subtype.ext
      rw [← hv,← hw]
      funext t
      by_cases e : t = i
      · subst t
        simp [front,Nat.not_lt.mpr hi]
      · simp [front,outside t e]
    subst w
    apply Prod.ext
    · change x = y
      funext t
      by_cases e : t = i
      · subst t
        exact ex.trans ey.symm
      · exact outside t e
    · simpa using congrFun eq i
  calc
    _ ≤ (∑ i, (T i).card) * Fintype.card Q :=
      Nat.mul_le_mul_right _ ((card_le_card cover).trans card_biUnion_le)
    _ ≤ ∑ _ : Fin k, Fintype.card (Word k Q) := by
      rw [sum_mul]
      exact sum_le_sum fun i _ => slice i
    _ = _ := by simp

theorem all_boundaries (C : Finset (Word k Q)) :
    ∃ A ⊆ C, (C.card - A.card) * Fintype.card Q ≤
      (k+1) * (k * Fintype.card (Word k Q)) ∧
      ∀ x ∈ A, ∀ j ≤ k, mate C j x := by
  classical
  let U := (range (k+1)).biUnion (bad C)
  refine ⟨C \ U,sdiff_subset,?_,?_⟩
  · have sub : C.card - (C \ U).card ≤ U.card := by
      have ins : U ⊆ C := by
        intro x hx
        obtain ⟨j,_,h⟩ := mem_biUnion.mp hx
        exact (mem_filter.mp h).1
      rw [card_sdiff ins]
      omega
    calc
      _ ≤ (∑ j ∈ range (k+1), (bad C j).card) * Fintype.card Q :=
        Nat.mul_le_mul_right _ (sub.trans card_biUnion_le)
      _ ≤ ∑ _j ∈ range (k+1), k * Fintype.card (Word k Q) := by
        rw [sum_mul]
        exact sum_le_sum fun j _ => price C j
      _ = _ := by simp
  · intro x hx j hj
    obtain ⟨mem,notmem⟩ := mem_sdiff.mp hx
    apply Classical.byContradiction
    intro noMate
    have hx : x ∈ bad C j := mem_filter.mpr ⟨mem,noMate⟩
    exact notmem (mem_biUnion.mpr ⟨j,mem_range.mpr (by omega),hx⟩)

#print axioms price
#print axioms all_boundaries
end Trim
