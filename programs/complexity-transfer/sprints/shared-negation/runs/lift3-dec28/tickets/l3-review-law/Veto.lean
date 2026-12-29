import Mathlib.Order.Monotone.Basic

/-! An alternative pair of positive outputs. Test for inconsistent
endpoint labels directly. Tuples may have different types at each socket. -/
namespace SocketCheck

structure Layout (S E P Q : Type) (T : S → Type) where
  left : E → S
  right : E → S
  lhs : (e : E) → T (left e) → Q
  rhs : (e : E) → T (right e) → Q
  pin : P → Prop
  wire : (Sigma T) → P
  distinct : Function.Injective wire
  free : ∀ a, ¬pin (wire a)

namespace Layout

variable {S E P Q : Type} {T : S → Type} (d : Layout S E P Q T)

def agrees (t : ∀ s, T s) : Prop :=
  ∀ e, d.lhs e (t (d.left e)) = d.rhs e (t (d.right e))

def row (t : ∀ s, T s) (i : P) : Prop :=
  d.pin i ∨ ∃ s, d.wire ⟨s, t s⟩ = i

def veto (x : P → Prop) : Prop :=
  ∃ e a b, d.lhs e a ≠ d.rhs e b ∧ x (d.wire ⟨d.left e, a⟩) ∧ x (d.wire ⟨d.right e, b⟩)

def high (x : P → Prop) : Prop :=
  d.veto x ∨ ((∀ i, d.pin i → x i) ∧ ∀ s, ∃ a, x (d.wire ⟨s, a⟩))

theorem ordered : Monotone d.veto ∧ Monotone d.high ∧ d.veto ≤ d.high := by
  have v : Monotone d.veto := by
    rintro x y le ⟨e, a, b, ne, l, r⟩
    exact ⟨e, a, b, ne, le _ l, le _ r⟩
  refine ⟨v, ?_, fun _ h => Or.inl h⟩
  rintro x y le (h | ⟨pins, some⟩)
  · exact Or.inl (v le h)
  · refine Or.inr ⟨fun i k => le i (pins i k), fun s => ?_⟩
    obtain ⟨a, ha⟩ := some s
    exact ⟨a, le _ ha⟩

private lemma unique (t : ∀ s, T s) (s : S) (a : T s)
    (h : d.row t (d.wire ⟨s, a⟩)) : a = t s := by
  rcases h with h | ⟨s', eq⟩
  · exact (d.free _ h).elim
  · have ids := d.distinct eq
    have first := congrArg Sigma.fst ids
    change s' = s at first
    subst s'
    exact (eq_of_heq (Sigma.mk.inj ids).2).symm

theorem hits (t : ∀ s, T s) (good : d.agrees t) :
    d.high (d.row t) ∧ ¬d.veto (d.row t) := by
  refine ⟨Or.inr ⟨fun _ h => Or.inl h, fun s => ⟨t s, Or.inr ⟨s, rfl⟩⟩⟩, ?_⟩
  rintro ⟨e, a, b, ne, l, r⟩
  apply ne
  rw [d.unique t _ _ l, d.unique t _ _ r]
  exact good e

/-- Applies even when x has arbitrary extra ports outside the layout. -/
theorem below (x : P → Prop) (hi : d.high x) (no : ¬d.veto x) :
    ∃ t, d.agrees t ∧ d.row t ≤ x := by
  obtain ⟨pins, some⟩ := hi.resolve_left no
  choose t ht using some
  refine ⟨t, fun e => ?_, ?_⟩
  · by_contra ne
    exact no ⟨e, t _, t _, ne, ht _, ht _⟩
  · rintro i (h | ⟨s, rfl⟩)
    · exact pins i h
    · exact ht s

theorem zero_on_negatives (V : (P → Prop) → Prop)
    (disjoint : ∀ t, d.agrees t → ∀ x, d.row t ≤ x → ¬V x)
    (x : P → Prop) (neg : V x) : d.high x ↔ d.veto x := by
  refine ⟨fun hi => ?_, d.ordered.2.2 x⟩
  by_contra no
  obtain ⟨t, good, sub⟩ := d.below x hi no
  exact disjoint t good x sub neg

#print axioms ordered
#print axioms hits
#print axioms below
#print axioms zero_on_negatives

end Layout
end SocketCheck
