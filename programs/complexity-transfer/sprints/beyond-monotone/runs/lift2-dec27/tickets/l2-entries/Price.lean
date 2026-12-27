import Std

namespace EntryPrice

/-- Only the second cubic half has to expand. Measure boundary in edges.
    The matching contributes at least the difference in the two set sizes. -/
theorem expansion (n a b matched outer : Nat)
    (small : a + b ≤ n) (diffL : a ≤ b + matched) (diffR : b ≤ a + matched)
    (expands : min b (n - b) ≤ 40 * outer) :
    a + b ≤ 80 * (matched + outer) := by
  omega

private theorem twice (t : Nat) : 2 * t ≤ 2^t := by
    cases t with
    | zero => decide
    | succ k =>
      have hh : k < 2^k := Nat.lt_two_pow_self
      rw [Nat.pow_succ]
      omega

/-- For k+1 tags, dropping one entry still leaves a fixed fraction
    of the source cost after accounting for the k-bit dispatch overhead. -/
theorem drop (t D R : Nat) (bound : D ≤ t * (R + 2^t))
    (hard : 2^(t+t) ≤ D) : D ≤ 2 * (t * R) := by
  have ht := twice t
  have pay := Nat.mul_le_mul_right (2^t) ht
  rw [Nat.mul_assoc, ← Nat.pow_add] at pay
  rw [Nat.mul_add] at bound
  omega

theorem exponential (t D R : Nat) (ht : 0 < t)
    (bound : D ≤ t * (R + 2^t)) (hard : 2^(t+t) ≤ D) : 2^t ≤ R := by
  have h := drop t D R bound hard
  have p := twice t
  have low := Nat.mul_le_mul_right (2^t) p
  rw [← Nat.pow_add] at low
  rw [← Nat.mul_assoc] at h
  exact Nat.le_of_mul_le_mul_left (Nat.le_trans low (Nat.le_trans hard h)) (by omega)

/-- An admissible graph with fewer vertices than tags has fewer
    entries than tags, since entries are among its vertices. -/
theorem exact (t paid entries smaller : Nat)
    (upper : paid ≤ t) (vertices : entries ≤ paid)
    (reuse : entries < t → smaller ≤ paid) (lb : 2^t ≤ smaller) :
    paid = t := by
  have hh : t < 2^t := Nat.lt_two_pow_self
  omega

#print axioms expansion
#print axioms drop
#print axioms exponential
#print axioms exact

end EntryPrice
