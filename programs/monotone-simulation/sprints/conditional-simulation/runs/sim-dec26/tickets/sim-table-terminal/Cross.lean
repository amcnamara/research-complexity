import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Prod
import Mathlib.Data.Fintype.Card

namespace Terminal
open Finset

variable {E : Type} [DecidableEq E]

/-- The mixed word can be deficient. Restore exactly the requested upper
    weight while leaving the missing pair empty and the paid zeros clear. -/
theorem extend (U X T P : Finset E) (r g : ℕ)
    (inside : X ⊆ U) (short : X.card ≤ r)
    (room : r + g + T.card + P.card ≤ U.card)
    (clear : Disjoint X T) (hole : Disjoint X P) :
    ∃ Z, X ⊆ Z ∧ Z ⊆ U ∧ Z.card = r + g ∧ Disjoint Z T ∧ Disjoint Z P := by
  have h : U ⊆ (U \ (X ∪ (T ∪ P))) ∪ (X ∪ (T ∪ P)) := by
    intro i hi
    by_cases hm : i ∈ X ∪ (T ∪ P)
    · exact mem_union_right _ hm
    · exact mem_union_left _ (mem_sdiff.mpr ⟨hi, hm⟩)
  have avail : r + g - X.card ≤ (U \ (X ∪ (T ∪ P))).card := by
    have := (card_le_card h).trans (card_union_le _ _)
    have := card_union_le X (T ∪ P)
    have := card_union_le T P
    omega
  obtain ⟨D, sub, amount⟩ := exists_subset_card_eq avail
  have d : Disjoint D (X ∪ (T ∪ P)) := by
    exact disjoint_left.mpr fun _ hd => (mem_sdiff.mp (sub hd)).2
  rw [disjoint_union_right, disjoint_union_right] at d
  refine ⟨X ∪ D, subset_union_left, union_subset inside (sub.trans sdiff_subset), ?_,
    disjoint_union_left.mpr ⟨clear, d.2.1⟩, disjoint_union_left.mpr ⟨hole, d.2.2⟩⟩
  rw [card_union_of_disjoint d.1.symm, amount]
  omega

variable {I : Type} [DecidableEq I]

def side (b : Bool) (X : Finset I) := X.image (fun i => (i, b))

@[simp] theorem mem_side {b c : Bool} {X : Finset I} {i : I} :
    (i, b) ∈ side c X ↔ i ∈ X ∧ b = c := by
  simp [side, eq_comm]

@[simp] theorem side_size (b : Bool) (X : Finset I) :
    (side b X).card = X.card := by
  exact card_image_of_injective _ (fun _ _ h => congrArg Prod.fst h)

def mix (U A B : Finset I) := side true B ∪ side false (U \ A)

/-- Change only the left contribution from A to B. If B is no larger,
    a distinct choice leaves at least one pair empty. -/
theorem deficit (U A B : Finset I) (ha : A ⊆ U) (hb : B ⊆ U)
    (sz : B.card ≤ A.card) (ne : A ≠ B) :
    mix U A B ⊆ U ×ˢ (univ : Finset Bool) ∧ (mix U A B).card ≤ U.card ∧
    ∃ i ∈ U, Disjoint (mix U A B) {(i, true), (i, false)} := by
  have ns : ¬ A ⊆ B := fun h => ne (eq_of_subset_of_card_le h sz)
  obtain ⟨i, hi, out⟩ := not_subset.mp ns
  refine ⟨?_, ?_, i, ha hi, ?_⟩
  · rintro ⟨x, b⟩ hx
    simp only [mix, mem_union, mem_side] at hx
    exact mem_product.mpr ⟨hx.elim (fun h => hb h.1)
      (fun h => (mem_sdiff.mp h.1).1), mem_univ _⟩
  · apply (card_union_le _ _).trans
    rw [side_size, side_size, card_sdiff ha]
    have := card_le_card ha
    omega
  · simp [disjoint_insert_right, mix, hi, out]


/-- On winning orientations, a shared message must preserve acceptance
    on crossing. Only exact upper-layer rejection is used. -/
theorem capacity {C : Type} [Fintype C] (U : Finset I) (g : ℕ)
    (W : Finset (Finset I)) (msg : Finset I → C)
    (mask : C → Finset (I × Bool)) (accept : C → Finset (I × Bool) → Prop)
    (valid : ∀ A ∈ W, A ⊆ U)
    (cheap : ∀ A ∈ W, (mask (msg A)).card + g + 2 ≤ U.card)
    (honest : ∀ A ∈ W, Disjoint (mix U A A) (mask (msg A)))
    (cross : ∀ A ∈ W, ∀ B ∈ W, msg A = msg B → accept (msg A) (mix U A B))
    (mono : ∀ c X Z, X ⊆ Z → accept c X → accept c Z)
    (sound : ∀ c Z, Z ⊆ U ×ˢ (univ : Finset Bool) → Z.card = U.card + g →
      Disjoint Z (mask c) → accept c Z →
      ∀ i ∈ U, ¬ Disjoint Z {(i, true), (i, false)}) :
    W.card ≤ Fintype.card C := by
  have one : ∀ A ∈ W, ∀ B ∈ W, msg A = msg B → B.card ≤ A.card → A = B := by
    intro A ha B hb eq sz
    by_contra ne
    obtain ⟨sub, short, i, hi, lost⟩ := deficit U A B (valid A ha) (valid B hb) sz ne
    have room : U.card + g + (mask (msg A)).card +
        ({(i, true), (i, false)} : Finset (I × Bool)).card ≤
          (U ×ˢ (univ : Finset Bool)).card := by
      have := cheap A ha
      simp [card_product]
      omega
    have clear : Disjoint (mix U A B) (mask (msg A)) := by
      have left := honest B hb
      rw [← eq] at left
      exact disjoint_union_left.mpr
        ⟨(disjoint_union_left.mp left).1, (disjoint_union_left.mp (honest A ha)).2⟩
    obtain ⟨Z, ge, within, size, clean, hole⟩ := extend _ _ _ _ _ _
      sub short room clear lost
    exact sound _ Z within size clean (mono _ _ _ ge (cross A ha B hb eq)) i hi hole
  have inj : Set.InjOn msg ↑W := by
    intro A ha B hb eq
    rcases le_total B.card A.card with h|h
    · exact one A ha B hb eq h
    · exact (one B hb A ha eq.symm h).symm
  classical
  rw [← card_image_of_injOn inj]
  exact card_le_univ _

#print axioms extend
#print axioms deficit
#print axioms capacity

end Terminal
