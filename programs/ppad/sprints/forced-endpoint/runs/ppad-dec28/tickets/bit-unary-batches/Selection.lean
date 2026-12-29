import Switch
import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Finset.Image

namespace UnaryBatches
open Finset
open scoped Classical
noncomputable section
variable {I A B : Type} [Fintype I] [Fintype B]

def confined {X Z : Type} [Fintype X] (ok : X → Z → Prop) (U : Finset Z) :=
  univ.filter (fun j => ∀ z, ok j z → z ∈ U)

def changed (β : B → A) (α pick : A → Label I) (exceptions : Finset A) (a : A) :=
  if a ∈ univ.image β ∪ exceptions then α a else pick a

theorem fromCounts (o : I) (T : Tree I A B) (D : Data I A B) (f : I → I)
    (cycleOK : intact D f) (X : Finset A)
    (small : X.card ≤ Fintype.card I)
    (pick : A → Label I)
    (replacement : ∀ a, a ∉ X → agreeA D T.one a (pick a) ∧ live D (pick a) = false)
    (second : ∀ U : Finset A, U.card ≤ Fintype.card B + Fintype.card I →
      (confined (agreeB D (T.one ++ q2 T D)) U).card ≤ Fintype.card I)
    (third : ∀ V : Finset B, V.card ≤ 2 * Fintype.card I →
      (confined (agreeC D (T.one ++ q2 T D ++ q3 T
        (alterA D (changed D.β D.α pick X)))) V).card < Fintype.card I) :
    ∃ Y Z, forced Y o false ∧ forced Z o true ∧ log T Y = log T Z := by
  let U := univ.image D.β ∪ X
  let u := changed D.β D.α pick X
  have keep (a : A) (ha : a ∈ U) : u a = D.α a := if_pos ha
  have edit (a : A) (ha : a ∉ U) : u a = pick a := if_neg ha
  have few : U.card ≤ Fintype.card B + Fintype.card I :=
    (card_union_le _ _).trans (Nat.add_le_add (card_image_le.trans (card_le_univ _)) small)
  let F := confined (agreeB D (T.one ++ q2 T D)) U
  let V := univ.image D.γ ∪ F
  have few' : V.card ≤ 2 * Fintype.card I := by
    rw [Nat.two_mul]
    exact (card_union_le _ _).trans
      (Nat.add_le_add (card_image_le.trans (card_le_univ _)) (second U few))
  have win := third V few'
  rw [← card_univ] at win
  obtain ⟨i, _, miss⟩ := exists_mem_not_mem_of_card_lt_card win
  simp only [confined, mem_filter, mem_univ, true_and, not_forall, Classical.not_imp] at miss
  obtain ⟨b, hc, outside⟩ := miss
  have unused (j : I) : D.γ j ≠ b :=
    fun e => outside (mem_union_left _ (mem_image.mpr ⟨j, mem_univ _, e⟩))
  have openB : b ∉ F := fun h => outside (mem_union_right _ h)
  simp only [F, confined, mem_filter, mem_univ, true_and, not_forall, Classical.not_imp] at openB
  obtain ⟨a, hb, out⟩ := openB
  have same (b' : B) : u (D.β b') = D.α (D.β b') :=
    keep _ (mem_union_left _ (mem_image_of_mem _ (mem_univ _)))
  have dead : live D (u a) = false := by
    rw [edit a out]
    exact (replacement a (fun h => out (mem_union_right _ h))).2
  have ha (a' : A) : agreeA D T.one a' (u a') := by
    by_cases e : a' ∈ U
    · rw [keep a' e]
      exact fun _ _ => rfl
    · rw [edit a' e]
      exact (replacement a' (fun h => e (mem_union_right _ h))).1
  exact collision o T D u a b i f cycleOK unused same dead ha hb hc

#print axioms fromCounts
end
end UnaryBatches
