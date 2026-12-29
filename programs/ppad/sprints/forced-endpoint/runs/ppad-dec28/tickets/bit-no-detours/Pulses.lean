import Std

namespace Pulses

-- A word of length B is read cyclically. Index 0 is the next pulse.
def row (B : Nat) (f : Nat → Bool) (i j : Nat) := f ((i+j) % B)

theorem forward (B : Nat) (f : Nat → Bool) (i j : Nat) :
    row B f (i+1) j = row B f i ((j+1)%B) := by
  unfold row
  rw [Nat.add_mod_mod, show i+1+j = i+(j+1) by omega]

theorem wrap (B : Nat) (f : Nat → Bool) (j : Nat) :
    row B f B j = row B f 0 j := by
  simp [row]

theorem head (B : Nat) (f : Nat → Bool) (i : Nat) (h : i < B) :
    row B f i 0 = f i := by
  simp [row, Nat.mod_eq_of_lt h]

theorem backward (B : Nat) (f : Nat → Bool) (i j : Nat) (h : 0 < B) :
    row B f (i+1) ((j+(B-1))%B) = row B f i j := by
  unfold row
  rw [Nat.add_mod_mod, show i+1+(j+(B-1)) = i+j+B by omega]
  simp

theorem last (B : Nat) (f : Nat → Bool) (i : Nat) (h : i < B) :
    row B f (i+1) (B-1) = f i := by
  rw [← head B f i h, ← backward B f i 0 (by omega)]
  rw [Nat.zero_add, Nat.mod_eq_of_lt (show B-1 < B by omega)]

-- Advance through the list, turning one blue-to-blue passage into two
-- changes precisely for allowed positions lacking an incoming red edge.
structure Place where
  allowed : Bool
  incoming : Bool
  sound : incoming = true → allowed = true

def pulse (a : Place) := a.allowed && !a.incoming

def light : List Place → List Bool
  | [] => [false]
  | p :: ps => false :: pulse p :: light ps

def changes (c : Bool) : List Bool → Nat
  | [] | [_] => 0
  | a :: b :: w => (if a = c ∧ b ≠ c then 1 else 0) + changes c (b :: w)

theorem starts (ps : List Place) : ∃ w, light ps = false :: w := by
  cases ps <;> simp [light]

theorem count (c : Bool) (ps : List Place) :
    changes c (light ps) + (ps.map Place.incoming).count true =
    (ps.map Place.allowed).count true := by
  induction ps with
  | nil => simp [light,changes]
  | cons p ps ih =>
    obtain ⟨w, hw⟩ := starts ps
    obtain ⟨a,b,h⟩ := p
    rw [hw] at ih
    rw [light, hw]
    cases a <;> cases b <;> cases c <;>
      simp_all [pulse, changes, List.count_cons] <;> try omega

#print axioms forward
#print axioms wrap
#print axioms head
#print axioms backward
#print axioms last
#print axioms count
end Pulses
