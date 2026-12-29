import Std

namespace LinearUses.Links

/- After trace and marker exactness, use the full word to index each
   canonical slot. A word failing exactness belongs to the remaining class.
   These premises, including the coverage of that class, are hand proofs. -/

structure Interface (α : Type) where
  ok : α → Prop
  out : α → Prop
  inc : α → Prop
  f : α → α
  g : α → α

variable {α : Type}

structure Inverse (h : Interface α) : Prop where
  forward : ∀ x, h.ok x → h.out x →
    h.ok (h.f x) ∧ h.inc (h.f x) ∧ h.g (h.f x) = x
  backward : ∀ y, h.ok y → h.inc y →
    h.ok (h.g y) ∧ h.out (h.g y) ∧ h.f (h.g y) = y

inductive Slot (α : Type)
  | C (x : α)
  | T (j : Nat) (x : α)
  | E (j : Nat) (y : α)
  | blank
  | rest (i : Nat)

open Slot

-- Only test the active full word of the forward input, even at the join.
inductive Edge (h : Interface α) (d : Nat) : Slot α → Slot α → Prop
  | loop : Edge h d blank blank
  | start (x) : h.ok x → h.out x → Edge h d (C x) (T 0 x)
  | grow (x j) : j < d → h.ok x → h.out x → Edge h d (T j x) (T (j+1) x)
  | meet (x y) : h.ok x → h.out x → h.f x = y → h.g y = x →
      Edge h d (T d x) (E d y)
  | drop (y j) : j < d → h.ok y → h.inc y → Edge h d (E (j+1) y) (E j y)
  | stop (y) : h.ok y → h.inc y → Edge h d (E 0 y) (C y)

def port (h : Interface α) (d : Nat) (forward : Bool) : Slot α → Prop
  | C x => h.ok x ∧ (if forward then h.out x else h.inc x)
  | T j x => j ≤ d ∧ h.ok x ∧ h.out x
  | E j y => j ≤ d ∧ h.ok y ∧ h.inc y
  | blank => True
  | rest _ => False

variable {h : Interface α} {d : Nat}

theorem ports (inv : Inverse h) {u v : Slot α} (step : Edge h d u v) :
    port h d true u ∧ port h d false v := by
  cases step with
  | meet x y ok active eq _ =>
    subst y
    have ⟨valid, incoming, _⟩ := inv.forward x ok active
    simp [port, ok, active, valid, incoming]
  | _ => simp_all [port] <;> omega

theorem outgoing (inv : Inverse h) (u : Slot α) :
    (∃ v, Edge h d u v) ↔ port h d true u := by
  constructor
  · rintro ⟨_,e⟩
    exact (ports inv e).1
  cases u with
  | C x =>
    rintro ⟨ok, out⟩
    exact ⟨_, .start x ok out⟩
  | T j x =>
    rintro ⟨le, ok, out⟩
    rcases Nat.lt_or_eq_of_le le with small | rfl
    · exact ⟨_, .grow x j small ok out⟩
    · exact ⟨_, .meet x (h.f x) ok out rfl (inv.forward x ok out).2.2⟩
  | E j y =>
    rintro ⟨le, ok, inc⟩
    cases j with
    | zero => exact ⟨_, .stop y ok inc⟩
    | succ j => exact ⟨_, .drop y j (by omega) ok inc⟩
  | blank => exact fun _ => ⟨_, .loop⟩
  | rest _ => exact False.elim

theorem incoming (inv : Inverse h) (v : Slot α) :
    (∃ u, Edge h d u v) ↔ port h d false v := by
  constructor
  · rintro ⟨_,e⟩
    exact (ports inv e).2
  cases v with
  | C y =>
    rintro ⟨ok, inc⟩
    exact ⟨_, .stop y ok inc⟩
  | T j x =>
    rintro ⟨le, ok, out⟩
    cases j with
    | zero => exact ⟨_, .start x ok out⟩
    | succ j => exact ⟨_, .grow x j (by omega) ok out⟩
  | E j y =>
    rintro ⟨le, ok, inc⟩
    rcases Nat.lt_or_eq_of_le le with small | rfl
    · exact ⟨_, .drop y j small ok inc⟩
    · have ⟨valid, active, eq⟩ := inv.backward y ok inc
      exact ⟨_, .meet (h.g y) y valid active eq rfl⟩
  | blank => exact fun _ => ⟨_, .loop⟩
  | rest _ => exact False.elim

def Endpoint (h : Interface α) (d : Nat) (v : Slot α) :=
  ¬ ((∃ u, Edge h d u v) ↔ (∃ w, Edge h d v w))

theorem endpoints (inv : Inverse h) (v : Slot α) :
    Endpoint h d v ↔ ∃ x, v = C x ∧ h.ok x ∧ ¬ (h.inc x ↔ h.out x) := by
  unfold Endpoint
  rw [incoming inv, outgoing inv]
  cases v with
  | C x => by_cases ok : h.ok x <;> simp [port, ok]
  | _ => simp [port]

-- Dropping the validity tests can spare an entire growing prefix whose
-- final word has no outgoing edge. Inverse is deliberately absent here.
theorem spare (x : α) (ok : h.ok x) (out : h.out x) (broken : h.g (h.f x) ≠ x) :
    Endpoint h d (T d x) := by
  have inc : ∃ u, Edge h d u (T d x) := by
    cases d with
    | zero => exact ⟨_, .start x ok out⟩
    | succ j => exact ⟨_, .grow x j (by omega) ok out⟩
  intro both
  obtain ⟨v, e⟩ := both.mp inc
  cases e with
  | grow _ _ lt _ _ => omega
  | meet _ y _ _ eq back => exact broken (by rw [eq, back])

#print axioms ports
#print axioms outgoing
#print axioms incoming
#print axioms endpoints
#print axioms spare
end LinearUses.Links
