import Std

/- Check the exponents in equation (3) without real logarithms or rounding.
   C is the ratio between the density increment threshold 1/B and the
   per-coordinate sampling rate 1/(B*C). -/
namespace SparseScale

theorem charge {B C N d c j : Nat}
    (positive : 0 < N) (dim : 1 < d) (rate : 8 < C) (cost : B ≤ C^3)
    (sampling : c * (B*C)^j ≤ N)
    (growth : N^16 ≤ 2^d * (c*B^j)^16) :
    48*j < d ∧ N^4 ≤ 2^d*c^4 := by
  rw [Nat.mul_pow, ← Nat.mul_assoc] at sampling
  have extra : (C^j)^16 ≤ 2^d := by
    have p : 0 < (c*B^j)^16 := by
      apply Nat.pos_of_ne_zero
      intro h
      rw [h,Nat.mul_zero] at growth
      have pn : 0 < N^16 := Nat.pow_pos positive
      omega
    have e := Nat.le_trans (Nat.pow_le_pow_left sampling 16) growth
    rw [Nat.mul_pow, Nat.mul_comm ((c * B ^ j) ^ 16)] at e
    exact Nat.le_of_mul_le_mul_right e p
  constructor
  · by_cases z : j = 0
    · rw [z,Nat.mul_zero]; omega
    have lt := Nat.pow_lt_pow_left (Nat.pow_lt_pow_left rate z) (by decide : 16 ≠ 0)
    have eight : (8^j)^16 = 2^(48*j) := by
      rw [show (8 : Nat) = 2^3 by decide, ← Nat.pow_mul, ← Nat.pow_mul]
      congr 1
      omega
    rw [eight] at lt
    exact (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp (Nat.lt_of_lt_of_le lt extra)
  · have sub : (B^j)^16 ≤ (2^d)^3 := by
      have a := Nat.pow_le_pow_left (Nat.pow_le_pow_left cost j) 16
      have b : ((C^3)^j)^16 = ((C^j)^16)^3 := by
        rw [← Nat.pow_mul,← Nat.pow_mul,← Nat.pow_mul,← Nat.pow_mul]
        congr 1
        rw [Nat.mul_comm 3, Nat.mul_assoc]
      rw [b] at a
      exact Nat.le_trans a (Nat.pow_le_pow_left extra 3)
    have bound : (N^4)^4 ≤ (2^d*c^4)^4 := by
      rw [Nat.mul_pow] at growth
      calc
        (N^4)^4 = N^16 := (Nat.pow_mul N 4 4).symm
        _ ≤ 2^d * (c^16 * (B^j)^16) := growth
        _ ≤ 2^d * (c^16 * (2^d)^3) :=
          Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ sub)
        _ = (2^d*c^4)^4 := by
          rw [Nat.mul_pow, ← Nat.pow_mul c 4 4, Nat.mul_comm (c^16), ← Nat.mul_assoc]
          rw [Nat.mul_comm (2^d), ← Nat.pow_succ]
    apply Nat.le_of_not_gt
    intro h
    exact Nat.not_lt_of_ge bound (Nat.pow_lt_pow_left h (by decide))

/-- The constants of the claim. An integer c satisfies "growth" if it
    starts at at least N/2^(d/16) and retains a 1/(128*d^3) fraction per
    step. For sampling, a specified j-set has probability at most
    1/(1024*d^4)^j under the block law. -/
theorem port {N d c j : Nat} (positive : 0 < N) (dim : 1 < d)
    (sampling : c * (1024*d^4)^j ≤ N)
    (growth : N^16 ≤ 2^d * (c*(128*d^3)^j)^16) :
    48*j < d ∧ N^4 ≤ 2^d*c^4 := by
  apply charge (B := 128*d^3) (C := 8*d) positive dim (by omega) _ _ growth
  · rw [Nat.mul_pow]
    exact Nat.mul_le_mul_right _ (by decide : 128 ≤ 8^3)
  · rw [Nat.mul_mul_mul_comm, ← Nat.pow_succ]
    exact sampling

#print axioms charge
#print axioms port
end SparseScale
