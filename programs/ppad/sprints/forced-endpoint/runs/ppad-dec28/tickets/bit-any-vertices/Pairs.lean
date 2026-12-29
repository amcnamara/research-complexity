import Mathlib.Data.Fintype.Basic

/-! The four triangles at a height in the two strips beside the seam.
Their signs are in left-lower, left-upper, right-lower, right-upper
order. The diagonal joins the top left and bottom right. -/
namespace VertexPairs

abbrev Col := Fin 3
def sign (a b c : Col) : Int :=
  if a = b ∨ b = c ∨ c = a then 0 else if b - a = 1 then 1 else -1
def faces (a b p q : Col) : Int × Int × Int × Int :=
  (sign a p b, sign q b p, sign p a q, sign b q a)
def pick (a : Col) (on : Bool) : Col := if on then 1 else a

theorem flat : ∀ (a : Col) (i j : Bool),
    faces a a (pick a i) (pick a j) = (0, 0, 0, 0) := by decide

-- At most one end of a changing edge is selected in the construction.
theorem pulse : ∀ (a b : Col), a ≠ 1 → b ≠ 1 → a ≠ b →
    let s : Int := if a = 2 then 1 else -1
    faces a b a b = (0, 0, 0, 0) ∧
    faces a b 1 b = (-s, 0, s, 0) ∧
    faces a b a 1 = (0, -s, 0, s) := by decide

theorem slots (n t : Nat) (ht : t < 2*n) :
    t ≤ 2*(t/2)+1 ∧ 1+t/2+(2*n-1-t)/2 = n := by omega

-- Positive availability versus the forced activation on the last read.
-- p, m count the positive and negative free blocks chosen at the leaf.
theorem threshold (p m a : Nat) (ha : (a = 0 ∧ 0 < p) ∨ (a = 1 ∧ 0 < m)) :
    1 ≤ m+1-a ∧ m+1-a ≤ p+m := by omega

theorem bound (u f k : Nat) (hf : 4 ≤ f) (avail : u ≤ 2*k) :
    let b := min (f/2-1) k
    min f ((2*u+2)/3) ≤ 5*b ∧
      (0 < u → 0 < b) ∧ 1+b ≤ f/2 := by
  dsimp
  omega

#print axioms flat
#print axioms pulse
#print axioms slots
#print axioms threshold
#print axioms bound
end VertexPairs
