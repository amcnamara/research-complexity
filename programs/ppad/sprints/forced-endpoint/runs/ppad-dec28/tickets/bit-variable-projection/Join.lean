import Std

namespace VariableProjection.Join

/- The source and sink of a component circuit have one free side each.
   Other words include cycles, loops, and isolates. -/
structure Gadget (β : Type) where
  edge : β → β → Prop
  start : β
  last : β
  fresh : ¬ ∃ u, edge u start
  final : ¬ ∃ u, edge last u
  balance : ∀ w, ((∃ u, edge w u) ∨ w = last) ↔
    ((∃ u, edge u w) ∨ w = start)

variable {α β : Type}

-- a and b index verified hubs. Using a pair of labels here instead of
-- just the carried context is legitimate under the old inverse laws.
inductive Word (α β : Type)
  | hub (a : α)
  | left (a b : α) (w : β)
  | right (a b : α) (w : β)
  | invalid (i : Nat)

open Word

inductive Link (e : α → α → Prop) (J : α → Gadget β) :
    Word α β → Word α β → Prop
  | enter (a b) : e a b → Link e J (hub a) (left a b (J b).start)
  | first (a b u v) : e a b → (J b).edge u v → Link e J (left a b u) (left a b v)
  | meet (a b) : e a b → Link e J (left a b (J b).last) (right a b (J a).last)
  | second (a b u v) : e a b → (J a).edge u v → Link e J (right a b v) (right a b u)
  | leave (a b) : e a b → Link e J (right a b (J a).start) (hub b)

variable (e : α → α → Prop) (J : α → Gadget β)

def openAt (fwd : Bool) : Word α β → Prop
  | hub a => if fwd then ∃ b, e a b else ∃ b, e b a
  | left a b w => e a b ∧
      (if fwd then ((∃ u, (J b).edge w u) ∨ w = (J b).last)
       else ((∃ u, (J b).edge u w) ∨ w = (J b).start))
  | right a b w => e a b ∧
      (if fwd then ((∃ u, (J a).edge u w) ∨ w = (J a).start)
       else ((∃ u, (J a).edge w u) ∨ w = (J a).last))
  | invalid _ => False

theorem endpoints_of_link {u v} (l : Link e J u v) :
    openAt e J true u ∧ openAt e J false v := by
  cases l with
  | enter a b h => exact ⟨⟨b,h⟩,h,.inr rfl⟩
  | first a b u v h k => exact ⟨⟨h,.inl ⟨v,k⟩⟩,h,.inl ⟨u,k⟩⟩
  | meet a b h => exact ⟨⟨h,.inr rfl⟩,h,.inr rfl⟩
  | second a b u v h k => exact ⟨⟨h,.inl ⟨u,k⟩⟩,h,.inl ⟨v,k⟩⟩
  | leave a b h => exact ⟨⟨h,.inr rfl⟩,a,h⟩

theorem out (u : Word α β) : (∃ v, Link e J u v) ↔ openAt e J true u := by
  constructor
  · rintro ⟨_,l⟩
    exact (endpoints_of_link e J l).1
  cases u with
  | hub a =>
    rintro ⟨b,h⟩
    exact ⟨_,.enter _ _ h⟩
  | left a b w =>
    rintro ⟨h, ⟨v,k⟩ | rfl⟩
    · exact ⟨_,.first _ _ _ _ h k⟩
    · exact ⟨_,.meet _ _ h⟩
  | right a b w =>
    rintro ⟨h, ⟨v,k⟩ | rfl⟩
    · exact ⟨_,.second _ _ _ _ h k⟩
    · exact ⟨_,.leave _ _ h⟩
  | invalid _ => exact False.elim

theorem inc (v : Word α β) : (∃ u, Link e J u v) ↔ openAt e J false v := by
  constructor
  · rintro ⟨_,l⟩
    exact (endpoints_of_link e J l).2
  cases v with
  | hub b =>
    rintro ⟨a,h⟩
    exact ⟨_,.leave _ _ h⟩
  | left a b w =>
    rintro ⟨h, ⟨u,k⟩ | rfl⟩
    · exact ⟨_,.first _ _ _ _ h k⟩
    · exact ⟨_,.enter _ _ h⟩
  | right a b w =>
    rintro ⟨h, ⟨u,k⟩ | rfl⟩
    · exact ⟨_,.second _ _ _ _ h k⟩
    · exact ⟨_,.meet _ _ h⟩
  | invalid _ => exact False.elim

theorem hub_ports (a : α) :
    ((∃ v, Link e J (hub a) v) ↔ ∃ b, e a b) ∧
    ((∃ v, Link e J v (hub a)) ↔ ∃ b, e b a) :=
  ⟨out e J (hub a), inc e J (hub a)⟩

theorem no_other_endpoint (u : Word α β) (aux : ∀ a, u ≠ hub a) :
    (∃ v, Link e J u v) ↔ ∃ v, Link e J v u := by
  rw [out,inc]
  cases u with
  | hub a => exact False.elim (aux a rfl)
  | left a b w => exact and_congr_right fun _ => (J b).balance w
  | right a b w => exact and_congr_right fun _ => ((J a).balance w).symm
  | invalid _ => exact Iff.rfl

#print axioms hub_ports
#print axioms no_other_endpoint
end VariableProjection.Join
