import Std

namespace SelectedClocks

/-- An earlier selected argument can supply the entire requested
    deadline without changing the power as the argument varies. -/
theorem deadline {t r c : Nat} (a : Nat) (covers : t ≤ r^c) :
    t^a-1 ≤ r^(c*a)-1 := by
  rw [Nat.pow_mul]
  exact Nat.sub_le_sub_right (Nat.pow_le_pow_left covers a) 1

/-- If any source and exponent fit a charged formatted query, the
    deadline of that source stays strictly below the fresh raw length. -/
theorem protectedLength {j t r b C l : Nat} (rpos : 0 < r) (cpos : 0 < C)
    (fits : C*r ≤ j*t) (gap : r ≤ j*t → r^j < t)
    (large : j ≤ b → j*t < C) (long : t < l) :
    b < j ∧ r^b-1 < l := by
  have grow : C * 1 ≤ C * r := Nat.mul_le_mul_left C rpos
  have grow' : 1 * r ≤ C * r := Nat.mul_le_mul_right r cpos
  rw [Nat.mul_one] at grow
  rw [Nat.one_mul] at grow'
  have small : b < j := by
    apply Nat.lt_of_not_le
    intro rev
    have bad := large rev
    omega
  have h := Nat.pow_le_pow_right rpos (Nat.le_of_lt small)
  have h' := gap (by omega)
  exact ⟨small, by omega⟩

/-- Trimming the isolate sign retains enough distinct representatives
    of both signs at the selected endpoint. -/
theorem trim {d k endpoint n M V opposite : Nat} (mon : d ≤ k)
    (bound : M ≤ V) (fits : V+d+3 ≤ endpoint) (earlier : endpoint ≤ n)
    (live : k ≤ opposite) :
    d ≤ opposite ∧ d+3 ≤ endpoint-M ∧ endpoint-M ≤ n-M := by omega

#print axioms deadline
#print axioms protectedLength
#print axioms trim
end SelectedClocks
