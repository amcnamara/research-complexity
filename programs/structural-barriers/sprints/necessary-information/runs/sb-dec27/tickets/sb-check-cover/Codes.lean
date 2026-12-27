import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.Fintype.Prod

/-! Count the alphabet of a second separate message without appealing to
the chain lower bound. The row is fixed, and the same reader handles all
supplier words. A comparison label is immaterial to rectangle membership. -/

namespace ReportAudit
open Finset
variable {U I V M H : Type}

/-- The singleton rectangles indexed by a row and its supplier symbol. -/
theorem singletons [Fintype U] [Fintype I] :
    Fintype.card (U × I) = Fintype.card U * Fintype.card I ∧
    ∀ (x : U → I) v (S : Finset I),
      (x v ∉ S ↔ ∃ a : U × I, (x a.1 = a.2) ∧ (v = a.1 ∧ a.2 ∉ S)) := by
  refine ⟨Fintype.card_prod U I, ?_⟩
  intro x v S
  constructor
  · exact fun good => ⟨(v, x v), rfl, rfl, good⟩
  · rintro ⟨a, e, rfl, good⟩
    rwa [e]

variable [Fintype I] [Fintype V] [Fintype H]

open scoped Classical in
/-- With a fixed row u the messages for any d+1 constant supplier
words, one for each of d+1 distinct symbols, identify the table. -/
theorem separate_count (d : ℕ) (hn : d+1 ≤ Fintype.card I)
    (entry : V → I → M)
    (spaced : ∀ v w, v ≠ w → #(univ.filter fun i => entry v i = entry w i) ≤ d)
    (u : U) (send : (U → I) → U → V → H)
    (readBit : H → U → Finset I → V → Prop)
    (ok : ∀ x v S g, #S ≤ d → x u ∉ S →
      (v = g ∨ ∀ i ∉ S, entry v i ≠ entry g i) →
      (readBit (send x u v) u S g ↔ v = g)) :
    Fintype.card V ≤ (Fintype.card H)^(d+1) := by
  classical
  obtain ⟨index⟩ : Nonempty (Fin (d+1) ↪ I) :=
    Function.Embedding.nonempty_of_card_le (by simpa using hn)
  let pack (v : V) (i : Fin (d+1)) := send (fun _ => index i) u v
  have inj : Function.Injective pack := by
    intro v w eq
    by_contra ne
    let S := univ.filter fun i => entry v i = entry w i
    have size : #S ≤ d := spaced v w ne
    have diff : ∀ i ∉ S, entry v i ≠ entry w i :=
      fun i h e => h (mem_filter.mpr ⟨mem_univ i, e⟩)
    have incl : univ.image index ⊆ S := by
      intro i hi
      obtain ⟨j, _, rfl⟩ := mem_image.mp hi
      by_contra out
      have pos := (ok (fun _ => index j) w S w size out (Or.inl rfl)).mpr rfl
      have neg := (ok (fun _ => index j) v S w size out (Or.inr diff)).mp
      have same : send (fun _ => index j) u w = send (fun _ => index j) u v :=
        (congrFun eq j).symm
      rw [same] at pos
      exact ne (neg pos)
    have too := (card_le_card incl).trans size
    rw [card_image_of_injective _ index.injective, card_univ, Fintype.card_fin] at too
    omega
  simpa only [Fintype.card_fun, Fintype.card_fin] using Fintype.card_le_of_injective pack inj

#print axioms singletons
#print axioms separate_count
end ReportAudit
