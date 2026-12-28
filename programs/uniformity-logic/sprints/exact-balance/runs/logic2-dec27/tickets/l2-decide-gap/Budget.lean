import Std

namespace TallyGap

-- The test and doubling phases each pay in proportion to the current
-- candidate length. The final term includes a charge even for no doubling.
def charges : Nat → Nat
  | 0 => 20
  | k+1 => charges k + 10*(2^(k+1)+1)

theorem doubling (k : Nat) : charges k ≤ 40*2^k - 20 := by
  induction k with
  | zero => decide
  | succ k ih =>
    have pos : 0 < 2^k := Nat.pow_pos (by decide)
    rw [charges, Nat.pow_succ]
    omega

theorem padded {L R M N W : Nat} (len : L = 64*R + M)
    (power : N ≤ 2*R) (cover : L+1 ≤ W) :
    3*(L+1)+M+12*R+40*N+16*N ≤ 6*(L+1) ∧ 6*(L+1) ≤ 16*W := by
  omega

theorem dense {r W : Nat} (cover : r+1 ≤ W) :
    3*(r+1)+6*r+4 ≤ 16*W := by
  omega

#print axioms doubling
#print axioms padded
#print axioms dense
end TallyGap
