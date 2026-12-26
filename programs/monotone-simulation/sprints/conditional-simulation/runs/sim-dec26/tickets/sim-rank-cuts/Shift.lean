import Std

/-!
No-extension tests at a fixed weight in a majority with one child high.
The high and ignored blocks are entirely fixed to ones, of total weight k.
The other child starts at a greatest-weight no word. Neither an extremal
graph theorem nor a circuit complexity lower bound is assumed here.
-/
namespace Shift

variable {X Y : Type}

def majority (a b c : Bool) := (a && b) || (a && c) || (b && c)
def reaches (le : X → X → Prop) (wt : X → Nat) (f : X → Bool) (x : X) (J : Nat) :=
  ∃ z, le x z ∧ f z = false ∧ wt z = J

theorem pinned (lx : X → X → Prop) (ly : Y → Y → Prop)
    (wx : X → Nat) (wy : Y → Nat) (f : X → Bool) (g : Y → Bool)
    (y : Y) (refl : ly y y) (no : g y = false)
    (inc : ∀ b, ly y b → wy y ≤ wy b)
    (greatest : ∀ b, g b = false → wy b ≤ wy y)
    (x : X) (J k : Nat) :
    reaches (X := Y × X) (fun p q => ly p.1 q.1 ∧ lx p.2 q.2)
      (fun p => k + wy p.1 + wx p.2) (fun p => majority true (g p.1) (f p.2))
      (y, x) (k + wy y + J) ↔ reaches lx wx f x J := by
  constructor
  · rintro ⟨⟨b,z⟩, ⟨hb,hz⟩, root, size⟩
    change majority true (g b) (f z) = false at root
    change k + wy b + wx z = k + wy y + J at size
    have both : g b = false ∧ f z = false := by
      cases a : g b <;> cases d : f z <;> simp_all [majority]
    have := inc b hb
    have := greatest b both.1
    exact ⟨z, hz, both.2, by omega⟩
  · rintro ⟨z, hz, val, size⟩
    exact ⟨(y,z), ⟨refl, hz⟩, by simp [majority, no, val], by simp [size]⟩

#print axioms pinned

end Shift
