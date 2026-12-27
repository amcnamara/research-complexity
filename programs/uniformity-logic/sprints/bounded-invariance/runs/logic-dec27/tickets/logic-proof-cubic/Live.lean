import Std

/- One index per literal occurrence. Ignore silent steps, or subdivide
   the wire between occurrences by equality gates. At boundary t the
   earlier events are the ones with index < t. -/
namespace CubicLive

variable {S : Type}

structure Trace where
  n : Nat
  name : Nat → Nat
  bit : Nat → Bool

def Seen (a : Trace) (t j : Nat) : Prop := ∃ i, i < t ∧ a.name i = j
def Later (a : Trace) (t j : Nat) : Prop := ∃ i, t ≤ i ∧ i < a.n ∧ a.name i = j

-- slot t j may alias other time boundaries. Require a decoder only
-- on actual live slots. The decoder is a proof device, never a CNF input.
def Layout (a : Trace) (slot : Nat → Nat → S) (decode : S → Nat) : Prop :=
  ∀ t j, Seen a t j → Later a t j → decode (slot t j) = j

def Gates (a : Trace) (slot : Nat → Nat → S) (v : S → Bool) : Prop :=
  ∀ t, t < a.n →
    (Seen a t (a.name t) → v (slot t (a.name t)) = a.bit t) ∧
    (Later a (t+1) (a.name t) → v (slot (t+1) (a.name t)) = a.bit t) ∧
    (∀ j, a.name t ≠ j → Seen a t j → Later a (t+1) j →
      v (slot (t+1) j) = v (slot t j))

theorem carried {a : Trace} {slot : Nat → Nat → S} {v : S → Bool}
    (g : Gates a slot v) {i t j : Nat} (hi : i < t)
    (e : a.name i = j) (l : Later a t j) : v (slot t j) = a.bit i := by
  induction t with
  | zero => omega
  | succ t ih =>
    obtain ⟨k, lo, hk, ek⟩ := l
    obtain ⟨input, output, keep⟩ := g t (by omega)
    have future : Later a (t+1) j := ⟨k, lo, hk, ek⟩
    by_cases p : t = i
    · subst t
      subst j
      exact output future
    have seen : Seen a t j := ⟨i, by omega, e⟩
    have here := ih (by omega) ⟨k, by omega, hk, ek⟩
    by_cases hit : a.name t = j
    · rw [hit] at input output
      exact (output future).trans ((input seen).symm.trans here)
    · exact (keep j hit seen future).trans here

theorem exactSharing (a : Trace) (slot : Nat → Nat → S) (decode : S → Nat)
    (ok : Layout a slot decode) :
    (∃ v, Gates a slot v) ↔ (∃ f : Nat → Bool, ∀ t, t < a.n → f (a.name t) = a.bit t) := by
  constructor
  · rintro ⟨v, g⟩
    have pair : ∀ i j, i < j → j < a.n → a.name i = a.name j → a.bit j = a.bit i := by
      intro i j hij hj e
      have p := (g j hj).1 ⟨i, hij, e⟩
      exact p.symm.trans (carried g hij e ⟨j, Nat.le_refl _, hj, rfl⟩)
    classical
    refine ⟨fun j => if h : Seen a a.n j then a.bit h.choose else false, ?_⟩
    intro t ht
    have h : Seen a a.n (a.name t) := ⟨t, ht, rfl⟩
    dsimp only
    rw [dif_pos h]
    obtain ⟨hc, e⟩ := h.choose_spec
    rcases Nat.lt_trichotomy h.choose t with p | p | p
    · exact (pair _ _ p ht e).symm
    · exact congrArg a.bit p
    · exact pair _ _ p hc e.symm
  · rintro ⟨f, bits⟩
    refine ⟨fun z => f (decode z), ?_⟩
    intro t ht
    refine ⟨fun seen => ?_, fun later => ?_, fun j _ seen later => ?_⟩
    all_goals dsimp only
    · rw [ok t _ seen ⟨t, Nat.le_refl _, ht, rfl⟩, bits t ht]
    · rw [ok (t+1) _ ⟨t, by omega, rfl⟩ later, bits t ht]
    · obtain ⟨i, hi, ei⟩ := seen
      obtain ⟨k, lo, hk, ek⟩ := later
      rw [ok (t+1) j ⟨i, by omega, ei⟩ ⟨k, lo, hk, ek⟩,
          ok t j ⟨i, hi, ei⟩ ⟨k, by omega, hk, ek⟩]

#print axioms exactSharing
end CubicLive
