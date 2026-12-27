import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Card

/- Once a common positive table is fixed, local tests only have to
   control a gate at its actual history on that table. -/
namespace FeedbackMenu

abbrev Word (E : Type) := E → Bool

structure Network (E : Type) (q : ℕ) where
  reads : Fin q → E → Prop
  ans : Word E → Fin q → Bool
  agree : ∀ x z i, (∀ k, k < i → ans x k = ans z k) →
    (∀ e, reads i e → x e = z e) → ans x i = ans z i

variable {E J : Type} {q : ℕ} (G : Network E q)

def change (x right : Word E) (support : E → Prop)
    [DecidablePred support] : Word E :=
  fun e => if support e then right e else x e

/-- Disjoint groups of touched readers require separate exceptions.
    On a touched reader, the common input agrees with the left pattern.
    Replacing its changed coordinates therefore supplies the right one. -/
theorem price [Fintype J] (x : Word E)
    (support : J → E → Prop) [∀ j, DecidablePred (support j)]
    (left right : J → Word E) (hit : J → Fin q → Prop)
    (sep : ∀ j k i, hit j i → hit k i → j = k)
    (cover : ∀ j i e, G.reads i e → support j e → hit j i)
    (same : ∀ j e, ¬support j e → left j e = right j e)
    (matchLeft : ∀ j i, hit j i → ∀ e, G.reads i e → x e = left j e)
    (Y : Set (Word E)) (exactAt : ∀ z, G.ans x = G.ans z → z ∈ Y)
    (outside : ∀ j, change x (right j) (support j) ∉ Y)
    (test : Fin q → Word E → Bool)
    (depends : ∀ i a b, (∀ e, G.reads i e → a e = b e) →
      test i a = test i b)
    (collision : ∀ j i, hit j i → test i (left j) = test i (right j))
    (bad : Fin q → Prop) [DecidablePred bad]
    (control : ∀ j i, hit j i → ¬bad i → ∀ z,
      (∀ k, k < i → G.ans x k = G.ans z k) →
      test i x = test i z → G.ans x i = G.ans z i) :
    Fintype.card J ≤ Fintype.card {i // bad i} := by
  classical
  have must (j : J) : ∃ i : {i // bad i}, hit j i.val := by
    by_contra miss
    apply outside j
    apply exactAt
    funext i
    induction i using WellFoundedLT.induction with
    | ind i ih =>
      by_cases h : hit j i
      · have good : ¬bad i := fun e => miss ⟨⟨i,e⟩,h⟩
        apply control j i h good _ ih
        refine (depends i _ _ (matchLeft j i h)).trans ((collision j i h).trans ?_)
        apply depends
        intro e he
        by_cases s : support j e
        · simp [change, s]
        · simp [change, s, matchLeft j i h e he, same j e s]
      · apply G.agree _ _ i ih
        intro e he
        have s : ¬support j e := fun hs => h (cover j i e he hs)
        simp [change, s]
  choose f hf using must
  apply Fintype.card_le_of_injective f
  intro j k eq
  exact sep j k (f k).val (eq ▸ hf j) (hf k)

#print axioms price
end FeedbackMenu
