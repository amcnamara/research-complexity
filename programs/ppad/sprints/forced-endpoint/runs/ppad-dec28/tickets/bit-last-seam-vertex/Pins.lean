import Mathlib.Data.Int.Basic

namespace SeamPins

abbrev Colour := Fin 3
def inc (a b : Colour) : ℤ := ((b.val : ℤ) - a.val + 1)%3 - 1
def hit (a b c : Colour) : ℤ :=
  if a = b ∨ b = c ∨ a = c then 0 else inc a b

def left (z u : Colour) :=
  [hit 0 z 1, hit u 1 z, hit 1 u 0, hit 2 0 u]
def right (z u v : Colour) :=
  [hit z 2 u, hit v u 2, hit u v 2, hit 1 2 v, hit v 0 1]

-- All nine oriented tests. Negative triangles are disallowed, and at
-- most one positive may be spent even if an outside face is possible.
set_option maxRecDepth 4096 in
theorem localTable : ∀ z u v : Colour,
    let L := left z u
    let R := right z u v
    ((L ++ R).all (fun t => decide (0 ≤ t)) = true ∧ L.sum + R.sum ≤ 1) ↔
    (z = 0 ∧ u = 0 ∧ (v = 0 ∨ v = 2) ∧ L.sum = 0 ∧ R.sum = 1 ∧
      inc 0 z + inc z 2 = -1) ∨
    (z = 1 ∧ (u = 1 ∨ u = 2) ∧ v = 1 ∧ L.sum = 1 ∧ R.sum = 0 ∧
      inc 0 z + inc z 2 = 2) := by decide

theorem top (a b : ℤ) (ha : -2 ≤ a ∧ a ≤ 2) (hb : -2 ≤ b ∧ b ≤ 2)
    (hc : a%3 = 2) (hd : a = -2+b) : a = -1 ∧ b = 1 := by omega

theorem gap (a : ℤ) (ha : -2 ≤ a ∧ a ≤ 2) (hc : a%3 = 0) : a = 0 := by
  omega

-- If two lifts at the first endpoint differ by three and the paths have
-- identical colour words, then their increments agree all the way.
def total : List (Colour × Colour) → ℤ
  | [] => 0
  | (a,b) :: t => inc a b + total t

theorem path (l r : List (Colour × Colour)) (x y : ℤ)
    (h : x = y + 3) (he : x + total l = y + total r) : l ≠ r := by
  intro hsame
  rw [hsame] at he
  omega

theorem count (H m : ℤ) (hm : m = H-13) (hh : H%2 = 0) :
    7 + m/2 = H/2 ∧ 2*m+4 = 2*H-22 := by omega

#print axioms localTable
#print axioms top
#print axioms gap
#print axioms path
#print axioms count
end SeamPins
