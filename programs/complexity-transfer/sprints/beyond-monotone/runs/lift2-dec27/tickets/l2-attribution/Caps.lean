import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Arithmetic used in comparison.md. All counts and construction hypotheses
   are supplied explicitly. No circuit or expander theorem is assumed in Lean. -/
namespace Attribution

/-- U counts guest crossings twice, X includes an extra rank, and Y
    includes the core links and the isolated fillers. -/
theorem crossingPrice (B d n v Q z l U X Y D : ℕ)
    (hB : 3 ≤ B) (hd : 3 ≤ d) (hn : 1 ≤ n)
    (hq : 2097152 ≤ Q)
    (volume : 40*B*Q*n ≤ v) (cycles : 1000*B*l ≤ v)
    (batch : B*z ≤ 2*n) (ends : X ≤ 2*(1000*B+3)*z+41)
    (core : Y ≤ (d+6)*l)
    (guest : 40*B*U ≤ d*v) (cost : D+1 ≤ U+X+Y) :
    100*B*(D+1) ≤ 3*d*v ∧ (600000*B*U ≤ d*v → 320*B*(D+1) ≤ d*v) := by
  have hx : X ≤ 4045*n := by
    linarith only [ends, batch, Nat.mul_le_mul_right z hB, hn]
  have hx' : 60000*B*X ≤ d*v := by
    linarith only [Nat.mul_le_mul_left B hx, Nat.mul_le_mul_right (B*n) hq,
      volume, Nat.mul_le_mul_right v hd, Nat.zero_le (B*n)]
  have hy : 1000*B*Y ≤ 3*d*v := by
    linarith only [Nat.mul_le_mul_left B core,
      Nat.mul_le_mul_right (B*l) hd, Nat.mul_le_mul_left d cycles]
  have bound := Nat.mul_le_mul_left B cost
  constructor
  · linarith only [bound, hx', hy, guest, Nat.zero_le (d*v)]
  · intro small
    linarith only [bound, hx', hy, small, Nat.zero_le (d*v)]

/-- A power-of-two leaf bound implies the exact rounded number of blocks.
    The first condition is for arbitrary link trees, the second for split trees. -/
theorem selected (B d D v w t leaves : ℕ) (hB : 0 < B) (hd : 0 < d)
    (total : 16*v ≤ t*leaves)
    (rates : (100*B*(D+1) ≤ 3*d*v ∧ t*d ≤ 512*w*B) ∨
             (320*B*(D+1) ≤ d*v ∧ t*d ≤ 4096*w*B)) :
    D+1 ≤ w*leaves := by
  have scaled : B*d*(D+1) ≤ B*d*(w*leaves) := by
    rcases rates with ⟨hc, ht⟩ | ⟨hc, ht⟩
    · linarith only [Nat.mul_le_mul_left d hc, Nat.mul_le_mul_left (d*d) total,
        Nat.mul_le_mul_right (d*leaves) ht, Nat.zero_le (B*d*w*leaves)]
    · linarith only [Nat.mul_le_mul_left d hc, Nat.mul_le_mul_left (d*d) total,
        Nat.mul_le_mul_right (d*leaves) ht, Nat.zero_le (B*d*w*leaves)]
  exact Nat.le_of_mul_le_mul_left scaled (Nat.mul_pos hB hd)

#print axioms crossingPrice
#print axioms selected
end Attribution
