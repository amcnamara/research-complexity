import Std

namespace SoleMarker

/-- From current old payload, last emitted marked payload and new payload,
    infer what the next old marked payload must be. -/
def expect (x l y : Bool) : Bool := !(x ^^ l ^^ y)

theorem blocked (x y : Bool) : expect x x y ≠ y := by
  cases x <;> cases y <;> decide

theorem solve (x l y f : Bool) : expect x l y = f ↔ expect x l f = y := by
  cases x <;> cases l <;> cases y <;> cases f <;> decide

theorem invert (x l f : Bool) : expect (expect x l f) l f = x := by
  cases x <;> cases l <;> cases f <;> decide

/-- A little-endian word x = 2z+b rotates to z + 2^(n-1) y.
    c is the old carry, c' the next and a the current addend. -/
theorem one (h a b c z y c' : Nat) (high : 0 < h)
    (step : b+a+c = y+2*c') :
    2*(z+h*y+c') = (2*z+b+c) + a + (2*h-1)*y := by
  have split : 2*(h*y) = (2*h-1)*y + y := by
    rw [← Nat.mul_assoc, ← Nat.succ_mul]
    have t : (2*h-1).succ = 2*h := by omega
    rw [t]
  omega

/-- For the interval 1,...,M the residue representative is unique.
    Computing one lap of the addition produces the actual new carry. -/
theorem lap (M v a x c : Nat) (lo : 1 ≤ v)
    (hi : v ≤ M) (pos : 1 ≤ a) (small : a < M)
    (limit : x ≤ M) (bit : c ≤ 1) (sum : x+(M+1)*c = v+a) :
    1 ≤ x+c ∧ x+c ≤ M ∧ c = (if x+c ≤ a then 1 else 0) ∧
    x+c = (if v+a ≤ M then v+a else v+a-M) := by
  rcases (show c = 0 ∨ c = 1 by omega) with rfl|rfl <;>
    simp only [Nat.mul_zero, Nat.mul_one] at sum <;> (split <;> split <;> omega)

/-- A public test of the cut uses x=1, the current carry and a low
    addend bit of one. The projection represents x+c. -/
theorem cut (a x c : Nat) (large : 2 ≤ a)
    (canonical : c = (if x+c ≤ a then 1 else 0)) :
    x+c = 2 ↔ x = 1 ∧ c = 1 := by
  split at canonical <;> omega

#print axioms blocked
#print axioms solve
#print axioms invert
#print axioms one
#print axioms lap
#print axioms cut
end SoleMarker
