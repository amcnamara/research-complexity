import Std

namespace PowerRounding

/-- The integer ceiling condition, expressed without real arithmetic. -/
def Cut (a d n k : Nat) := ∀ b : Nat, n^a ≤ b^d ↔ k ≤ b

private theorem factor (a d s b : Nat) :
    (b * s^(d-a))^a = b^a * (s^a)^(d-a) := by
  rw [Nat.mul_pow, ← Nat.pow_mul, ← Nat.pow_mul, Nat.mul_comm (d-a) a]

/-- Around a perfect power there is no rounding slack on the upper side.
    On the lower side the vertex floor is essential. -/
theorem neighbors {s a d : Nat} (hs : 2 ≤ s) (ha : 0 < a) (hd : a < d) :
    Cut a d (s^d-1) (s^a) ∧ Cut a d (s^d) (s^a) ∧ Cut a d (s^d+1) (s^a+1) := by
  have swap : (s^d)^a = (s^a)^d := by
    rw [← Nat.pow_mul, ← Nat.pow_mul, Nat.mul_comm d a]
  have room : 2 ≤ s^(d-a) := by
    have h := Nat.pow_le_pow_right (show 0 < s by omega) (show 1 ≤ d-a by omega)
    rw [Nat.pow_one] at h
    omega
  have splitPow (t : Nat) : t^a * t^(d-a) = t^d := by
    rw [← Nat.pow_add, Nat.add_sub_of_le (by omega : a ≤ d)]
  have low (b : Nat) (lt : b < s^a) : b^d < (s^d-1)^a := by
    have gap := Nat.mul_le_mul_right (s^(d-a)) (show b+1 ≤ s^a by omega)
    rw [Nat.add_mul, Nat.one_mul, splitPow] at gap
    have h : b^d ≤ (b * s^(d-a))^a := by
      rw [factor]
      exact (splitPow b).symm ▸ Nat.mul_le_mul_left (b^a)
        (Nat.pow_le_pow_left (Nat.le_of_lt lt) (d-a))
    exact Nat.lt_of_le_of_lt h (Nat.pow_lt_pow_left (by omega) (by omega))
  have high : (s^d+1)^a ≤ (s^a+1)^d := by
    have gap : s^d+1 ≤ (s^a+1)*s^(d-a) := by
      rw [Nat.add_mul, Nat.one_mul, splitPow]
      omega
    apply Nat.le_trans (Nat.pow_le_pow_left gap a)
    rw [factor, ← splitPow (s^a+1)]
    exact Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (by omega) _)
  have before := Nat.pow_le_pow_left (show s^d-1 ≤ s^d by omega) a
  have after := Nat.pow_lt_pow_left (show s^d < s^d+1 by omega) (Nat.ne_of_gt ha)
  refine ⟨?_,?_,?_⟩
  · intro b
    constructor
    · intro enough
      exact Nat.le_of_not_gt (fun h => (Nat.not_lt_of_ge enough) (low b h))
    · intro ge
      have := Nat.pow_le_pow_left ge d
      omega
  · intro b
    constructor
    · intro enough
      apply Nat.le_of_not_gt
      intro lt
      have := low b lt
      omega
    · intro ge
      rw [swap]
      exact Nat.pow_le_pow_left ge _
  · intro b
    constructor
    · intro enough
      apply Nat.le_of_not_gt
      intro lt
      have := Nat.pow_le_pow_left (show b ≤ s^a by omega) d
      omega
    · intro ge
      exact Nat.le_trans high (Nat.pow_le_pow_left ge _)

#print axioms neighbors
end PowerRounding
