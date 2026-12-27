import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace FourLegs

theorem cell : 4*4*16*3 + 2*16*112 + 256*112 + 256 + 16*256 + 16*255 =
    (41456 : ℕ) := by decide

theorem addCost (b c : ℕ) (ok : c ≤ b) :
    41456*b+112*(b-c)+112*c = 41568*b := by omega

/-- c selected strips, each containing at least 124*d cells. -/
theorem saving (c d m v w : ℕ) (size : w+10*m = v+c)
    (degree : 1 ≤ d) (cells : 124*d*c ≤ m) (cycles : v ≤ 6000*d*c) :
    5*w ≤ 4*v := by
  linarith only [size, cells, cycles, Nat.mul_le_mul_right c degree, Nat.zero_le c]

theorem inputs (m v : ℕ) (disjoint : 10*m ≤ v) :
    41568*m ≤ 260*(16*v) := by omega

#print axioms cell
#print axioms addCost
#print axioms saving
#print axioms inputs
end FourLegs
