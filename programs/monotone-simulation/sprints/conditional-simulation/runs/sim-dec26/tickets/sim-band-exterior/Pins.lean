import Std

namespace PinLists

def maj (x y z : Bool) := (x && y) || (x && z) || (y && z)

theorem graph (x y g l h : Bool) (yes : g = true → l = true)
    (no : g = false → h = false) :
    (maj x y g = true → maj x y l = true) ∧
    (maj x y g = false → maj x y h = false) ∧
    ((x = y ∨ l = h) → maj x y l = maj x y g ∧ maj x y h = maj x y g) ∧
    (x ≠ y → l = true → h = false →
      maj x y l = true ∧ maj x y h = false) := by
  cases x <;> cases y <;> cases g <;> cases l <;> cases h <;> simp_all [maj]

theorem three (c v h j e y : Bool)
    (d : c = false → h = y) (u : v = true → j = y)
    (mid : c = true → v = false → e = y) :
    let r : Nat := if c then (if v then 2 else 1) else 0
    (c || h) = decide (1 ≤ 2*r + y.toNat) ∧
    c = decide (2 ≤ 2*r + y.toNat) ∧
    (c && (v || e)) = decide (3 ≤ 2*r + y.toNat) ∧
    (c && v) = decide (4 ≤ 2*r + y.toNat) ∧
    (c && v && j) = decide (5 ≤ 2*r + y.toNat) := by
  cases c <;> cases v <;> cases y <;> simp_all

theorem two (c v h j e y : Bool)
    (d : c = false → h = y) (u : v = true → j = y)
    (mid : c = true → v = false → e = y)
    (hb : y = true → h = true) (eb : y = true → e = true) :
    let r : Nat := v.toNat
    (v || (h && e)) = decide (1 ≤ 2*r + y.toNat) ∧
    v = decide (2 ≤ 2*r + y.toNat) ∧
    (v && j) = decide (3 ≤ 2*r + y.toNat) := by
  cases c <;> cases v <;> cases y <;> simp_all

theorem extreme (Q T d w a : Nat) (far : T+d ≤ Q) (hi : w ≤ a+d-1)
    (pos : a > 0) (low : a+Q ≤ w+T) : False := by omega

#print axioms graph
#print axioms three
#print axioms two
#print axioms extreme
end PinLists
