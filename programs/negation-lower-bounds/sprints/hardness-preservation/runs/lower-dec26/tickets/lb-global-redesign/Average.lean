import Std

namespace InvariantAverage

-- h is now an arbitrary test threshold in 1,...,m.
def count (m d k canonical : Nat) := min m (canonical + 4*d*k)

theorem mixture {m d k canonical h : Nat} (rangeH : h ≤ m) :
    h ≤ count m d k canonical ↔ h ≤ canonical + 4*d*k := by
  unfold count
  omega

-- The integer statement applies before dividing by m. The average
-- target numerator a is written in units with denominator r.
theorem clipped {m d n k canonical r a : Nat} (weight : k ≤ n)
    (rangeA : a ≤ r*m)
    (under : a ≤ r*canonical + r*d)
    (over : r*canonical ≤ a + r*d) :
    a ≤ r*count m d k canonical + r*d ∧
    r*count m d k canonical ≤ a + r*(d+4*d*n) := by
  have shift := Nat.mul_le_mul_left (4*d) weight
  have shift' := Nat.mul_le_mul_left r shift
  unfold count
  rw [Nat.mul_add r d]
  by_cases less : canonical + 4*d*k ≤ m
  · rw [Nat.min_eq_right less, Nat.mul_add]
    omega
  · have h := Nat.mul_le_mul_left r (show m ≤ canonical + 4*d*k by omega)
    rw [Nat.mul_add] at h
    rw [Nat.min_eq_left (by omega : m ≤ canonical + 4*d*k)]
    omega

theorem scale (n d b : Nat) :
    4*b*(d+4*d*n) ≤ 16*(n+1)*b*d := by
  have eq : 4*b*(d+4*d*n) = 4*(b*d) + 16*(n*(b*d)) := by
    rw [Nat.mul_add, Nat.mul_assoc, Nat.mul_assoc 4 b, Nat.mul_assoc 4 d,
        Nat.mul_left_comm b 4, ← Nat.mul_assoc 4 4, Nat.mul_comm d n, Nat.mul_left_comm b n]
  rw [eq, Nat.mul_assoc (16*(n+1)) b d, Nat.mul_assoc 16, Nat.succ_mul n]
  omega

#print axioms mixture
#print axioms clipped
#print axioms scale
end InvariantAverage
