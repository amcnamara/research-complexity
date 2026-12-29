import Std

/- The active part of the three-edge graph. Additional slots are zero
   under both proposals. The two candidate terminal words are fixed. -/
namespace ShallowTags

structure Node (n : Nat) where
  colour : Bool
  a : Bool
  b : Bool
  c : Bool
  data : Fin n → Bool
  slot : Bool

variable {n : Nat} (z : Fin n → Bool) (i : Fin n)

def blank (n : Nat) : Node n := ⟨false, false, false, false, fun _ => false, false⟩
def first : Node n := ⟨false, true, false, false, z, false⟩
def second : Node n := ⟨false, false, true, false, z, z i⟩
def last (n : Nat) (d : Bool) : Node n := ⟨d, false, false, true, fun _ => false, false⟩

def s (x : Node n) : Node n :=
  ⟨x.slot, !(x.a || x.b), x.a, x.b, fun l => !x.b && z l, x.data i ^^ x.slot⟩

def p (y : Node n) : Node n :=
  ⟨false, y.b && !y.c, y.c && !y.slot, false, fun l => (y.b || y.c) && z l,
   y.c && y.colour⟩

theorem start : p z (blank n) = blank n := by
  simp [p, blank]

theorem outgoing (x : Node n) :
    p z (s z i x) = x ↔ x = blank n ∨ x = first z ∨ x = second z i := by
  rcases x with ⟨d,a,b,c,u,r⟩
  cases a <;> cases b <;> simp [s, p, blank, first, second, Node.mk.injEq]
  · intros
    exact eq_comm
  · intro
    change (u i = r ∧ c = false ∧ z = u) ↔ c = false ∧ u = z ∧ r = z i
    constructor
    · rintro ⟨e, rfl, rfl⟩
      exact ⟨rfl, rfl, e.symm⟩
    · rintro ⟨rfl, rfl, rfl⟩
      exact ⟨rfl, rfl, rfl⟩
  · intros
    exact eq_comm

theorem edges (x y : Node n) :
    s z i x = y ∧ p z y = x ↔
    (x = blank n ∧ y = first z) ∨ (x = first z ∧ y = second z i) ∨
    (x = second z i ∧ y = last n (z i)) := by
  have h0 : s z i (blank n) = first z := by simp [s, blank, first]
  have h1 : s z i (first z) = second z i := by simp [s, first, second]
  have h2 : s z i (second z i) = last n (z i) := by simp [s, second, last]
  constructor
  · rintro ⟨rfl, h⟩
    rcases (outgoing z i x).mp h with rfl | rfl | rfl <;> simp [h0, h1, h2]
  · rintro (⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩) <;>
      simp [h0, h1, h2, p, blank, first, second, last, s]

#print axioms start
#print axioms edges
end ShallowTags
