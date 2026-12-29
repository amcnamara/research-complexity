import Std

/- Coordinates translated so the cut is x=0. Only values on the triangular
   domain enter the theorem. Rows are indexed from the base upward. -/
namespace Triangular

inductive Colour where
  | c0 | c1 | c2
open Colour

def edge : Colour → Colour → Int
  | c1, c2 => 1
  | c2, c1 => -1
  | _, _ => 0

def face : Colour → Colour → Colour → Int
  | c0, c1, c2 | c1, c2, c0 | c2, c0, c1 => 1
  | c0, c2, c1 | c2, c1, c0 | c1, c0, c2 => -1
  | _, _, _ => 0

theorem turn (a b : Colour) : edge b a = -edge a b := by
  cases a <;> cases b <;> decide

theorem circulation (a b c : Colour) :
    face a b c = edge a b + edge b c + edge c a := by
  cases a <;> cases b <;> cases c <;> decide

abbrev Lab := Nat → Nat → Colour
variable (L : Lab)

def hor (x y : Nat) := edge (L x y) (L (x+1) y)
def ver (x y : Nat) := edge (L x y) (L x (y+1))
def diag (x y : Nat) := edge (L (x+1) y) (L x (y+1))
def lower (x y : Nat) := face (L x y) (L (x+1) y) (L x (y+1))
def upper (x y : Nat) := face (L (x+1) y) (L (x+1) (y+1)) (L x (y+1))

theorem lo (x y : Nat) : lower L x y = hor L x y + diag L x y - ver L x y := by
  unfold lower hor diag ver
  rw [circulation, turn (L x y) (L x (y+1)), Int.sub_eq_add_neg]

theorem square (x y : Nat) : lower L x y + upper L x y =
    hor L x y - hor L x (y+1) + ver L (x+1) y - ver L x y := by
  rw [lo]
  unfold upper hor diag ver
  rw [circulation, turn (L x (y+1)) (L (x+1) (y+1)),
    turn (L (x+1) y) (L x (y+1))]
  omega

def line (y : Nat) : Nat → Int
  | 0 => 0
  | n+1 => line y n + hor L n y

def pairs (y : Nat) : Nat → Int
  | 0 => 0
  | n+1 => pairs y n + (lower L n y + upper L n y)

theorem strip (y n : Nat) : pairs L y n =
    line L y n - line L (y+1) n + ver L n y - ver L 0 y := by
  induction n with
  | zero => simp [line, pairs]
  | succ n ih =>
    rw [pairs, square, ih, line, line]
    omega

/-- Every nonempty row ends with one unpaired lower triangle. -/
def region (y : Nat) : Nat → Int
  | 0 => 0
  | n+1 => pairs L y n + lower L n y + region (y+1) n

def up (y : Nat) : Nat → Int
  | 0 => 0
  | n+1 => ver L 0 y + up (y+1) n

theorem telescope (y n : Nat)
    (hd : ∀ i j, i+j+1 = n+y → diag L i j = 0) :
    region L y n = line L y n - up L y n := by
  induction n generalizing y with
  | zero => simp [region, line, up]
  | succ n ih =>
    rw [region, strip, lo, hd n y (by omega),
      ih (y+1) (fun i j h => hd i j (by omega)), line, up]
    omega

theorem flat (n : Nat) (hb : ∀ i, i ≤ n → L i 0 = c2) : line L 0 n = 0 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [line, ih (fun i hi => hb i (by omega))]
    simp [hor, hb n (by omega), hb (n+1) (by omega), edge]

/-- The right half of the parent mesh has a base of twos. On the last
    diagonal edge in every strip the upper endpoint has label zero. -/
theorem seam (n : Nat) (hb : ∀ i, i ≤ n → L i 0 = c2)
    (hh : ∀ i j, i+j = n → 0 < j → L i j = c0) :
    region L 0 n = -up L 0 n := by
  have hd : ∀ i j, i+j+1 = n+0 → diag L i j = 0 := by
    intro i j h
    unfold diag
    rw [hh i (j+1) (by omega) (by omega)]
    cases L (i+1) j <;> rfl
  rw [telescope L 0 n hd, flat L n hb, Int.zero_sub]

#print axioms circulation
#print axioms square
#print axioms strip
#print axioms telescope
#print axioms seam

end Triangular
