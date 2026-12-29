import Std

/- Relative offsets are local to a side-16 tile. These tests use the
   enclosing box of the contour. At the cut corner, listed adjacent
   contributions are checked also by the vertex calculation in uniform.py. -/
namespace FaceContour

inductive Kind where
  | bottom | right | top | left | mid
  deriving DecidableEq, Repr

open Kind

def x : Kind → Int
  | bottom | top | mid => 7
  | right => 15
  | left => 0

def y : Kind → Int
  | bottom => 0
  | top => 15
  | right | left => 7
  | mid => 5

def pos : Kind → Bool
  | bottom | top => true
  | _ => false

/-- If each coordinate can differ by at most one tile, the
    residue test makes the two candidate displacements identical. -/
theorem same_step (i j v : Int) (r : i % 4 = j % 4)
    (a : -1 ≤ v-i) (b : v-i ≤ 1) (c : -1 ≤ v-j) (d : v-j ≤ 1) :
    v-i = v-j := by omega

/-- Inclusive bounds on the lower coordinates of a unit square
    in the two contours. Margin n is 0 for the square and 1
    for the polygon with a missing corner. -/
def fits (a b : Kind) (k t n : Int) : Prop :=
  -t ≤ 16*k+x b-x a ∧ 16*k+x b-x a < t+n ∧
  -t ≤ 16*k+y b-y a ∧ 16*k+y b-y a < t+n

theorem rim (a b : Kind) (k t n : Int)
    (aa : a ≠ mid) (bb : b ≠ mid)
    (merit : 0 ≤ n) (size : t+n ≤ 9) (f : fits a b k t n) :
    (k = 0 ∧ (pos a = pos b → a = b)) ∨
    (k = -1 ∧ n = 0 ∧ t = 9 ∧
      ((a = bottom ∧ b = right) ∨ (a = left ∧ b = top))) := by
  cases a <;> cases b <;> simp_all [fits, pos, x, y] <;> omega

theorem centre (k t n : Int) (merit : 0 ≤ n)
    (size : t+n ≤ 17) (f : fits mid mid k t n) :
    k = 0 ∨ (k = -1 ∧ 16 ≤ t) ∨ (k = 1 ∧ 17 ≤ t+n) := by
  simp only [fits, x, y] at f
  omega

def marked (i : Int) := i % 16 = 7 ∨ i % 16 = 8

/-- For either metric take the same positive shift on both axes. -/
theorem free_side (a : Kind) (t : Int) :
    ¬ marked (x a+t) ∨ ¬ marked (y a+t) := by
  cases a <;> simp only [marked, x, y] <;> omega

def encode (value baseline z : Bool) := xor z (xor value baseline)

theorem involution (v b z : Bool) : encode v b (encode v b z) = z := by
  cases v <;> cases b <;> cases z <;> decide

theorem extract (v b z : Bool) :
    xor (xor (encode v b z) z) b = v := by
  cases v <;> cases b <;> cases z <;> decide

#print axioms same_step
#print axioms rim
#print axioms centre
#print axioms free_side
#print axioms involution
#print axioms extract

end FaceContour
