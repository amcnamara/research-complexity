import Std

namespace ParabolicMask

-- L = B², u = c², z = b - ac.  The two slacks are L-u ± 2Lz.
theorem single (L u z : Int) (hp : 0 < L) (h : 0 ≤ u) (h' : u ≤ L) :
    u ≤ L + 2 * (L * z) ↔ 0 ≤ z := by
  constructor
  · intro hs
    apply Classical.byContradiction
    intro hz
    have hn : z ≤ -1 := by omega
    have hmul := Int.mul_le_mul_of_nonneg_left hn (Int.le_of_lt hp)
    rw [Int.mul_neg_one] at hmul
    omega
  · intro hz
    have hmul := Int.mul_nonneg (Int.le_of_lt hp) hz
    omega

theorem both (L u z : Int) (hp : 0 < L) (h : 0 ≤ u) (h' : u ≤ L) :
    (u ≤ L + 2 * (L * z) ∧ u ≤ L + 2 * (L * (-z))) ↔ z = 0 := by
  rw [single L u z hp h h', single L u (-z) hp h h']
  omega

#print axioms single
#print axioms both
end ParabolicMask
