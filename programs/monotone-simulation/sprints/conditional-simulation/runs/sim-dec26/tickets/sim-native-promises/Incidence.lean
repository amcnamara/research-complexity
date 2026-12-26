import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Push

/-! Incidence test for fixed one-use placements. Edges of the input graph
are indexed by E, their original endpoint sets by label, and the physical
positions of the corresponding links by left and right. -/
namespace NativePlacement
variable {A E P : Type*} (label : E → Finset A) (left right : E → P)

def Touch (p : P) (e : E) : Prop := left e = p ∨ right e = p

def Common (p : P) (a : A) : Prop :=
  ∀ e, Touch left right p e → a ∈ label e

def Covered : Prop :=
  ∀ e a, a ∈ label e → Common label left right (left e) a ∨
    Common label left right (right e) a

def Reached (S : Finset A) (p : P) : Prop :=
  ∃ e, label e ⊆ S ∧ Touch left right p e

def Closed (k : ℕ) : Prop :=
  ∀ S : Finset A, S.card = k → ∀ e,
    Reached label left right S (left e) → Reached label left right S (right e) →
    label e ⊆ S

/-- A fixed clique witness uses exactly those placed links whose two
ends it contains. All conditions on constants are absorbed into allowed. -/
def Accepts (allowed : (P → Prop) → Prop) (x : E → Prop) : Prop :=
  ∃ w : P → Prop, allowed w ∧ ∀ e, w (left e) → w (right e) → x e

/-- Every interior link is pivotal on a positive example omitting f.
It follows that no such f is forced by the endpoints of the interior. -/
theorem pivotal_closed {k : ℕ} (allowed : (P → Prop) → Prop)
    (piv : ∀ S : Finset A, S.card = k → ∀ f, ¬ label f ⊆ S →
      ∃ x : E → Prop, ¬ x f ∧ Accepts left right allowed x ∧
        ∀ e, label e ⊆ S → ¬ Accepts left right allowed (fun i => x i ∧ i ≠ e)) :
    Closed label left right k := by
  intro S hS f hl hr
  by_contra bad
  obtain ⟨x, hf, ⟨w, hw, hx⟩, kill⟩ := piv S hS f bad
  have need (p : P) (hp : Reached label left right S p) : w p := by
    obtain ⟨e, he, side⟩ := hp
    by_contra no
    apply kill e he
    refine ⟨w, hw, ?_⟩
    intro i h₁ h₂
    refine ⟨hx i h₁ h₂, ?_⟩
    rintro rfl
    rcases side with h | h
    · exact no (h ▸ h₁)
    · exact no (h ▸ h₂)
  exact hf (hx f (need _ hl) (need _ hr))

/-- The local test uses at most four old vertices to exhibit a violation. -/
theorem closed_iff_covered [Fintype A] {k : ℕ} (hk : 4 ≤ k)
    (hv : k < Fintype.card A) (pairs : ∀ e, (label e).card ≤ 2) :
    Closed label left right k ↔ Covered label left right := by
  classical
  constructor
  · intro h e a ha
    by_contra bad
    unfold Common at bad
    push_neg at bad
    obtain ⟨⟨f, hfl, hfa⟩, ⟨g, hgr, hga⟩⟩ := bad
    have sub : label f ∪ label g ⊆ Finset.univ.erase a := by
      intro b hb
      refine Finset.mem_erase.mpr ⟨?_, Finset.mem_univ _⟩
      rintro rfl
      exact (Finset.mem_union.mp hb).elim hfa hga
    have small : (label f ∪ label g).card ≤ k :=
      (Finset.card_union_le _ _).trans ((Nat.add_le_add (pairs f) (pairs g)).trans hk)
    have big : k ≤ (Finset.univ.erase a).card := by
      rw [Finset.card_erase_of_mem (Finset.mem_univ a), Finset.card_univ]
      omega
    obtain ⟨S, hin, hout, hS⟩ := Finset.exists_subsuperset_card_eq sub small big
    have both := Finset.union_subset_iff.mp hin
    have mem := h S hS e ⟨f, both.1, hfl⟩ ⟨g, both.2, hgr⟩ ha
    exact (Finset.mem_erase.mp (hout mem)).1 rfl
  · rintro h S _ e ⟨f, hf, hfl⟩ ⟨g, hg, hgr⟩ a ha
    exact (h e a ha).elim (fun c => hf (c f hfl)) (fun c => hg (c g hgr))

/-- A site can be omitted exactly when a common old endpoint is missing.
Omission stands for taking the corresponding dummy in its part. -/
def Choices (S : Finset A) (x : E → Prop) : Prop :=
  ∃ onSite : P → Prop,
    (∀ p, ¬ onSite p → ∃ a, Common label left right p a ∧ a ∉ S) ∧
    (∀ e, onSite (left e) → onSite (right e) → x e)

theorem choices_iff (h : Covered label left right) (S : Finset A) (x : E → Prop) :
    Choices label left right S x ↔ ∀ e, label e ⊆ S → x e := by
  classical
  constructor
  · rintro ⟨onSite, dummy, links⟩ e he
    have need (p : P) (hp : Touch left right p e) : onSite p := by
      by_contra off
      obtain ⟨a, c, ha⟩ := dummy p off
      exact ha (he (c e hp))
    exact links e (need _ (Or.inl rfl)) (need _ (Or.inr rfl))
  · intro hx
    refine ⟨fun p => ∀ a, Common label left right p a → a ∈ S, ?_, ?_⟩
    · intro p hp
      change ¬ (∀ a, Common label left right p a → a ∈ S) at hp
      push_neg at hp
      exact hp
    · intro e hl hr
      apply hx e
      intro a ha
      exact (h e a ha).elim (hl a) (hr a)

#print axioms pivotal_closed
#print axioms closed_iff_covered
#print axioms choices_iff
end NativePlacement
