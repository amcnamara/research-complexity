import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Card

/- Finite quantifier steps for the attribution. The list implications are
hypotheses here. There are no graph or field operations in these statements. -/
namespace ChoiceAttribution
open Finset

variable {Word Position Symbol Query Token : Type} [DecidableEq Symbol]

def hits (P : Finset Position) (f : Position → Word → Symbol)
    (L : Position → Finset Symbol) (x : Word) : ℕ :=
  ∑ i ∈ P, if f i x ∈ L i then 1 else 0

/-- A list hit in each position need not come from a common word.
Nevertheless one true word has at least the required fractional agreement. -/
theorem frequent (E : Finset Word) (P : Finset Position) (R : ℕ)
    (ne : E.Nonempty) (bound : E.card ≤ R)
    (f : Position → Word → Symbol) (L : Position → Finset Symbol)
    (hit : ∀ i ∈ P, ∃ x ∈ E, f i x ∈ L i) :
    ∃ x ∈ E, P.card ≤ R * hits P f L x := by
  have lower : P.card ≤ ∑ x ∈ E, hits P f L x := by
    unfold hits
    rw [sum_comm]
    calc
      P.card = ∑ _i ∈ P, (1 : ℕ) := by simp
      _ ≤ _ := by
        refine sum_le_sum fun i hi => ?_
        obtain ⟨x, hx, hxL⟩ := hit i hi
        have h := single_le_sum
          (f := fun z => if f i z ∈ L i then (1 : ℕ) else 0)
          (fun _ _ => Nat.zero_le _) hx
        simpa only [if_pos hxL] using h
  by_contra bad
  have each : ∀ x ∈ E, R * hits P f L x < P.card := by
    intro x hx
    exact lt_of_not_ge fun h => bad ⟨x, hx, h⟩
  have impossible : R * P.card < R * P.card := calc
    R * P.card ≤ R * ∑ x ∈ E, hits P f L x := Nat.mul_le_mul_left _ lower
    _ = ∑ x ∈ E, R * hits P f L x := by rw [mul_sum]
    _ < ∑ _x ∈ E, P.card := sum_lt_sum_of_nonempty ne each
    _ = E.card * P.card := by simp
    _ ≤ R * P.card := Nat.mul_le_mul_right _ bound
  exact (lt_irrefl _) impossible

/-- One token works throughout the transcript for this input. Its individual
labels may use unrelated witnesses. Incorrect tokens contribute only proposals. -/
theorem pool (E : Finset Word) (P : Finset Position) (R : ℕ)
    (ne : E.Nonempty) (bound : E.card ≤ R)
    (f : Position → Word → Symbol)
    (label : Position → Query → Symbol → Bool)
    (inner : Position → (Query → Bool) → Finset Symbol)
    (outer : (Position → Finset Symbol) → Finset Word)
    (shortList : ∀ i ∈ P, ∀ T : Finset Symbol, T.Nonempty → T.card ≤ R →
      ∀ y : Query → Bool, (∀ j, ∃ z ∈ T, label i j z = y j) →
        ∃ z ∈ T, z ∈ inner i y)
    (longList : ∀ y : Position → Query → Bool, ∀ x ∈ E,
      P.card ≤ R * hits P f (fun i => inner i (y i)) x →
        x ∈ outer (fun i => inner i (y i)))
    (tokens : Finset Token) (reply : Token → Position → Query → Bool)
    (good : ∃ a ∈ tokens, ∀ i ∈ P, ∀ j, ∃ x ∈ E, label i j (f i x) = reply a i j) :
    ∃ x ∈ E, ∃ a ∈ tokens, x ∈ outer (fun i => inner i (reply a i)) := by
  obtain ⟨a, ha, legal⟩ := good
  have per : ∀ i ∈ P, ∃ x ∈ E, f i x ∈ inner i (reply a i) := by
    intro i hi
    have hit := shortList i hi (E.image (f i)) (ne.image _)
      (card_image_le.trans bound) (reply a i) (by
        intro j
        obtain ⟨x, hx, h⟩ := legal i hi j
        exact ⟨f i x, mem_image_of_mem _ hx, h⟩)
    obtain ⟨z, hz, hz'⟩ := hit
    obtain ⟨x, hx, rfl⟩ := mem_image.mp hz
    exact ⟨x, hx, hz'⟩
  obtain ⟨x, hx, enough⟩ := frequent E P R ne bound f
    (fun i => inner i (reply a i)) per
  exact ⟨x, hx, a, ha, longList (reply a) x hx enough⟩

#print axioms frequent
#print axioms pool
end ChoiceAttribution
