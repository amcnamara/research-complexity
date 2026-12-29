import Mathlib.Data.Int.Basic
namespace SeamCorners

-- For a signed face in cell (a,b), k = 0 is lower left and k = 1
-- upper right. vert and diag count upward crossings of its rightward ray.
def vert (a b x y : ℤ) := if y = b ∧ a+1 ≤ x then (1 : ℤ) else 0
def diag (a b k x y : ℤ) := if y = b ∧ a+1+k ≤ x then (1 : ℤ) else 0

theorem circulation (a b k x y : ℤ) (hk : k = 0 ∨ k = 1) :
    diag a b k (x+1) y - vert a b x y =
      (if x = a ∧ y = b ∧ k = 0 then 1 else 0) ∧
    vert a b (x+1) y - diag a b k (x+1) y =
      (if x = a ∧ y = b ∧ k = 1 then 1 else 0) := by
  unfold diag vert
  split_ifs <;> omega

-- When the lower endpoint is (x,y) and the upper has first coordinate z,
-- take the diagonals first if z < x, then the remaining verticals.
theorem ray (a b k x y z : ℤ) (hk : k = 0 ∨ k = 1) (hy : y ≤ b) :
    let j := min x (max z (x-(b-y)))
    (if z < j then diag a b k j b else vert a b j b) =
    (if z < x then
       if a+1 ≤ z ∨ a+b+1+k ≤ x+y then 1 else 0
     else if a+1 ≤ x then 1 else 0) := by
  unfold diag vert
  split_ifs <;> omega

def dir (x y : ℤ) : Prop := -1 ≤ x ∧ x ≤ 1 ∧ -1 ≤ y ∧ y ≤ 1 ∧
  -1 ≤ x+y ∧ x+y ≤ 1 ∧ (x ≠ 0 ∨ y ≠ 0)
def closeDir (x y u v : ℤ) : Prop := dir x y ∧ dir u v ∧ dir (x-u) (y-v)

-- Equal directions, a swappable pair, a cancellation or a shortcut.
theorem turns (x y u v : ℤ) (hx : dir x y) (hu : dir u v) :
    (x = u ∧ y = v) ∨ closeDir x y u v ∨
    (x+u = 0 ∧ y+v = 0) ∨ dir (x+u) (y+v) := by
  unfold closeDir dir at *
  omega

theorem box (x y u v : ℤ) (h : closeDir x y u v) :
    min 0 (x+u) ≤ u ∧ u ≤ max 0 (x+u) ∧
    min 0 (y+v) ≤ v ∧ v ≤ max 0 (y+v) ∧
    ¬dir (x+u) (y+v) := by
  unfold closeDir dir at *
  omega

-- The intermediate vertex and the two endpoints of a two-edge route
-- support a shortcut. If the middle point is an anchor, a violation
-- would already occur on one of its two pieces.
theorem parts (h i j x y : ℤ) (hbad : j > h+x+y) :
    i > h+x ∨ j > i+y := by omega

theorem edge (x y t : ℤ) (h : y-x ≤ 1-3*t) (u : x-y ≤ 1+3*t) :
    -1 ≤ y-x+3*t ∧ y-x+3*t ≤ 1 ∧
      (y-x+3*t)%3 = (y-x)%3 := by omega

#print axioms circulation
#print axioms ray
#print axioms turns
#print axioms box
#print axioms parts
#print axioms edge
end SeamCorners
