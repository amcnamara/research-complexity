import Std

namespace ValueGeneral

/-- For fixed v, each of its m labels has posterior inclusion
numerator at most q. Hence the conditional expected intersection
numerator is at most m*q. -/
theorem inclusionSum (a : List Nat) (q : Nat)
    (cap : ∀ t ∈ a, t ≤ q) : a.sum ≤ a.length * q := by
  induction a with
  | nil => simp
  | cons t ts ih =>
    have h := cap t (by simp)
    have u := ih (fun v hv => cap v (by simp [hv]))
    simp only [List.sum_cons, List.length_cons, Nat.add_mul, Nat.one_mul]
    omega

/-- If λ=a/b, then m λ (1-λ)^m ≤ 1. This polynomial form
contains no rounded divisions or positivity assumption on b. -/
theorem damp (m a c : Nat) :
    m * a * c^m ≤ (a+c)^(m+1) := by
  have stronger (n : Nat) :
      n * a * c^n + c^(n+1) ≤ (a+c)^(n+1) := by
    induction n with
    | zero => simp
    | succ n ih =>
      have low := Nat.pow_le_pow_left (show c ≤ a+c by omega) (n+1)
      have h := Nat.add_le_add (Nat.mul_le_mul_left a low)
        (Nat.mul_le_mul_right c ih)
      rw [Nat.pow_succ (a+c) (n+1), Nat.mul_add ((a+c)^(n+1))]
      rw [Nat.mul_comm a ((a+c)^(n+1))] at h
      rw [Nat.add_mul (n*a*c^n), Nat.mul_assoc (n*a), ← Nat.pow_succ c n,
        ← Nat.pow_succ c (n+1)] at h
      rw [Nat.add_mul n 1, Nat.one_mul, Nat.add_mul]
      simp only [Nat.succ_eq_add_one] at h
      omega
  exact Nat.le_trans (Nat.le_add_right ..) (stronger m)

#print axioms inclusionSum
#print axioms damp
end ValueGeneral
