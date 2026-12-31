import Std

/- A fixed two-bit witness. The prices of the first bit, second bit and pair
   are a, b and c. The same physical value s is used three times. -/
namespace CommonPrice

def shared (a c : Int) : Int := max 0 (a + c) + max 0 c

def reached (a c : Int) : Int :=
  let s := shared a c
  (s + s) + s

def off (a b c : Int) : Int :=
  max (max (6 * c) (3 * a))
    (max (max (3 * b) (3 * b + 6 * c))
         (max (3 * (a+b+c)) (3 * (a+b+c) + 6 * c)))

def outer (a b c : Int) : Int := max (reached a c) (off a b c)
def base (a b c : Int) : Int := max (max 0 a) (max b (a+b+c))

theorem rectangle (a c : Int) :
    max (reached a c) (max (6*c) (3*a)) = 3 * max 0 a + 6 * max 0 c := by
  simp only [reached, shared]
  omega

private theorem along (x c : Int) :
    max (3*x) (3*x + 6*c) = 3*x + 6*max 0 c := by omega

private theorem join (x y t : Int) :
    max (3*x + t) (3*y + t) = 3*max x y + t := by omega

theorem top (a b c : Int) :
    outer a b c = 3 * base a b c + 6 * max 0 c := by
  unfold outer off base
  rw [← Int.max_assoc, rectangle, along, along, join, join]

theorem parity (a b c : Int) :
    outer a b c % 2 = base a b c % 2 := by
  rw [top]
  omega

-- Quadrants of the same exposed face. All four are strict at the shared
-- gate, but only two of the repeated choices beat the other consumer branch.
theorem witnesses :
    (shared (-1) (-1) = 0 ∧ reached (-1) (-1) > off (-1) (-10) (-1)) ∧
    (shared 1 1 = 3 ∧ reached 1 1 > off 1 (-10) 1) ∧
    (shared (-2) 1 = 1 ∧ reached (-2) 1 < off (-2) (-10) 1) ∧
    (shared 2 (-1) = 1 ∧ reached 2 (-1) < off 2 (-10) (-1)) ∧
    (reached 0 0 = 0 ∧ off 0 (-1) 0 = 0) := by
  decide

-- At a formal occurrence choose U or zero and V or zero independently.
-- i,j count the U,V choices among k copies. Any point other than the two
-- original diagonals is a midpoint of two distinct lattice points in the
-- output rectangle, including under inconsistent choices in the unfolding.
theorem midpoint (k i j : Int)
    (hi : 0 ≤ i ∧ i ≤ k) (hj : 0 ≤ j ∧ j ≤ k)
    (h0 : (i,j) ≠ (0,0)) (h1 : (i,j) ≠ (k,k)) :
    0 < i + j ∧ i + j < 2*k ∧
    0 ≤ i+j-1 ∧ i+j-1 < i+j+1 ∧ i+j+1 ≤ 2*k ∧
    (i+j-1) + (i+j+1) = 2*(i+j) := by
  simp only [ne_eq, Prod.mk.injEq] at h0 h1
  omega

-- A common optimizing price cannot strictly prefer a midpoint to both
-- points certifying it, even after a fixed additive context.
theorem weak (p q r h : Int) (hm : p + q = 2*r)
    (hp : p ≤ h) (hq : q ≤ h) (hr : r = h) : p = h ∧ q = h := by
  omega

#print axioms rectangle
#print axioms top
#print axioms parity
#print axioms witnesses
#print axioms midpoint
#print axioms weak
end CommonPrice
