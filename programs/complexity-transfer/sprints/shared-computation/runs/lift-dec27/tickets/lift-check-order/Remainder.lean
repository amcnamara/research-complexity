import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Nat.Choose.Basic

namespace OrderCheck
open Finset
variable {I : Type} [DecidableEq I]

/-- A legal augmentation of the current round W by a smallest remainder T
    for one request. Earlier rounds and therefore this family stay fixed. -/
def Minimal (F : Finset (Finset I)) (W T : Finset I) : Prop :=
  Disjoint W T ∧ (∃ S ∈ F, S ⊆ W ∪ T) ∧
    ∀ U ⊆ T, (∃ S ∈ F, S ⊆ W ∪ U) → T.card ≤ U.card

theorem recover {F : Finset (Finset I)} {W T S : Finset I}
    (ok : Minimal F W T) (s : S ∈ F) (hit : S ⊆ W ∪ T) : T ⊆ S := by
  have h : S ⊆ W ∪ (T ∩ S) := by
    intro i hi
    rcases mem_union.mp (hit hi) with hw | ht
    · exact mem_union_left _ hw
    · exact mem_union_right _ (mem_inter.mpr ⟨ht, hi⟩)
  have le := ok.2.2 _ inter_subset_left ⟨S, s, h⟩
  have eq : T ∩ S = T := eq_of_subset_of_card_le inter_subset_left le
  exact eq ▸ (show T ∩ S ⊆ S from inter_subset_right)

theorem decode {F : Finset (Finset I)} {W T Q : Finset I}
    (ok : Minimal F W T) (enc : W ∪ T = Q) : W = Q \ T := by
  subst Q
  ext i
  simp only [mem_sdiff, mem_union]
  constructor
  · intro h
    exact ⟨Or.inl h, disjoint_left.mp ok.1 h⟩
  · rintro ⟨h, nt⟩
    exact h.resolve_right nt

/-- Fix the entire earlier history and the augmented last round Q. Count
    distinct input pairs, allowing ties and many generating requests. -/
theorem countCodes (F : Finset (Finset I)) (h z : ℕ) (Q : Finset I)
    (pairs : Finset (Finset I × Finset I)) (rank : ∀ S ∈ F, S.card ≤ h)
    (valid : ∀ a ∈ pairs, Minimal F a.1 a.2 ∧ a.1 ∪ a.2 = Q ∧ a.2.card = z) :
    pairs.card ≤ h.choose z := by
  rcases pairs.eq_empty_or_nonempty with rfl | ⟨a, ha⟩
  · simp
  obtain ⟨ok, enc, _⟩ := valid a ha
  obtain ⟨S, s, hit⟩ := ok.2.1
  rw [enc] at hit
  have sub : pairs.image Prod.snd ⊆ S.powersetCard z := by
    intro T hT
    obtain ⟨u, hu, rfl⟩ := mem_image.mp hT
    obtain ⟨good, code, size⟩ := valid u hu
    rw [← code] at hit
    exact mem_powersetCard.mpr ⟨recover good s hit, size⟩
  have inj : Set.InjOn Prod.snd (pairs : Set (Finset I × Finset I)) := by
    intro u hu v hv eq
    obtain ⟨gu, eu, _⟩ := valid u hu
    obtain ⟨gv, ev, _⟩ := valid v hv
    exact Prod.ext ((decode gu eu).trans ((congrArg (fun T => Q \ T) eq).trans
      (decode gv ev).symm)) eq
  have size := card_le_card sub
  rw [card_image_iff.mpr inj, card_powersetCard] at size
  exact size.trans (Nat.choose_le_choose z (rank S s))

#print axioms OrderCheck.countCodes
end OrderCheck
