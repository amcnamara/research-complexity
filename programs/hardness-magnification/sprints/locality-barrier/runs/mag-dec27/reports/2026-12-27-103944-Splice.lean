import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Card

/- Direct readers and full histories, following the network convention of
   mag-synth-lists/Readers.lean. No affine hypothesis. -/
namespace RawChoices

abbrev Word (E : Type) := E → Bool

structure Circuit (E : Type) (q : ℕ) where
  reads : Fin q → E → Prop
  run : Word E → Fin q → Bool
  gate : ∀ x y i, (∀ j, j < i → run x j = run y j) →
    (∀ e, reads i e → x e = y e) → run x i = run y i

variable {E I : Type} {q : ℕ} (G : Circuit E q)

/-- Equal test bits at the history of x suffice on the touched readers.
    No agreement of the tests on arbitrary histories is assumed. -/
theorem one {x y : Word E} (test : Fin q → Word E → Bool)
    (step : ∀ i, (∀ e, G.reads i e → x e = y e) ∨
      (test i x = test i y ∧
        ((∀ j, j < i → G.run x j = G.run y j) →
         test i x = test i y → G.run x i = G.run y i))) :
    G.run x = G.run y := by
  funext i
  induction i using WellFoundedLT.induction with
  | ind i ih =>
    rcases step i with raw | ⟨h, ok⟩
    · exact G.gate _ _ _ ih raw
    · exact ok ih h

def combine (x : Word E) (y : I → Word E) (owner : E → Option I)
    (take : I → Bool) : Word E := fun e =>
  match owner e with
  | none => x e
  | some i => if take i then y i e else x e

theorem same (x : Word E) (y : I → Word E) (owner : E → Option I)
    (away : ∀ i e, owner e ≠ some i → y i e = x e)
    (separate : ∀ j e f i k, G.reads j e → G.reads j f →
      owner e = some i → owner f = some k → i = k)
    (single : ∀ i, G.run (y i) = G.run x) (take : I → Bool) :
    G.run (combine x y owner take) = G.run x := by
  classical
  funext j
  induction j using WellFoundedLT.induction with
  | ind j ih =>
    by_cases hit : ∃ e i, G.reads j e ∧ owner e = some i ∧ take i = true
    · obtain ⟨e, i, he, hown, ht⟩ := hit
      have earlier : ∀ k, k < j → G.run (combine x y owner take) k = G.run (y i) k :=
        fun k hk => (ih k hk).trans (congrFun (single i).symm k)
      refine Eq.trans (G.gate _ (y i) j earlier ?_) (congrFun (single i) j)
      intro f hf
      cases h : owner f with
      | none =>
        have a := away i f (by simp [h])
        simp [combine, h, a]
      | some k =>
        have eq := separate j e f i k he hf hown h
        subst k
        simp [combine, h, ht]
    · apply G.gate _ _ j ih
      intro e he
      cases h : owner e with
      | none => simp [combine, h]
      | some i =>
        have a : take i ≠ true := fun ht => hit ⟨e, i, he, h, ht⟩
        simp [combine, h, a]

theorem distinct (x : Word E) (y : I → Word E) (owner : E → Option I)
    (change : ∀ i, ∃ e, owner e = some i ∧ y i e ≠ x e) :
    Function.Injective (combine x y owner) := by
  intro a b h
  funext i
  obtain ⟨e, he, ne⟩ := change i
  have eq := congrFun h e
  cases ha : a i <;> cases hb : b i <;>
    simp_all only [combine, he, ha, hb, Bool.false_eq_true, if_false, if_true,
      ne, Ne.symm ne, not_false_eq_true, reduceCtorEq]

theorem price [Fintype E] [Fintype I] (x : Word E) (y : I → Word E)
    (owner : E → Option I)
    (away : ∀ i e, owner e ≠ some i → y i e = x e)
    (separate : ∀ j e f i k, G.reads j e → G.reads j f →
      owner e = some i → owner f = some k → i = k)
    (single : ∀ i, G.run (y i) = G.run x)
    (change : ∀ i, ∃ e, owner e = some i ∧ y i e ≠ x e)
    (Y : Set (Word E)) [Fintype Y] (live : ∀ z, G.run z = G.run x → z ∈ Y) :
    2^Fintype.card I ≤ Fintype.card Y := by
  classical
  let inject : (I → Bool) → Y := fun t =>
    ⟨combine x y owner t, live _ (same G x y owner away separate single t)⟩
  have hi : Function.Injective inject := by
    intro a b eq
    exact distinct x y owner change (congrArg Subtype.val eq)
  simpa only [Fintype.card_fun, Fintype.card_bool] using Fintype.card_le_of_injective inject hi

#print axioms one
#print axioms same
#print axioms distinct
#print axioms price
end RawChoices
