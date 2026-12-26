import Std

namespace SimulationResidual

-- Write 2^j = a + 1 and 2^(d-1) = t. The seed count is 2*a.
theorem seed_limit (a t u v : Nat) (depth : t ≤ a)
    (cap : 2 * a * u + v < 2 * (a + 1) * t) : u ≤ t := by
  have split : 2 * (a + 1) * t = 2 * a * t + 2 * t := by
    rw [Nat.mul_succ, Nat.add_mul]
  by_cases h : u ≤ t
  · exact h
  · have bound := Nat.mul_le_mul_left (2 * a) (show t + 1 ≤ u by omega)
    rw [Nat.mul_succ] at bound
    omega

theorem saturated (a t v : Nat) :
    2 * a * t + v < 2 * (a + 1) * t ↔ v < 2 * t := by
  rw [Nat.mul_succ, Nat.add_mul]
  omega

theorem remainder (a t u v : Nat) (within : u ≤ t) :
    2 * a * u + v < 2 * (a + 1) * t ↔ v < 2 * t + 2 * a * (t-u) := by
  have split : 2 * a * t = 2 * a * (t-u) + 2 * a * u := by
    rw [← Nat.mul_add, Nat.sub_add_cancel within]
  rw [Nat.mul_succ, Nat.add_mul]
  omega

#print axioms seed_limit
#print axioms saturated
#print axioms remainder
end SimulationResidual
