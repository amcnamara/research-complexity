import Std

namespace OrbitVotes

-- m members of an orbit, e errors, J samples, threshold h.
-- If at most a 1/(4J) fraction err, averaging still leaves
-- 1/4 vote of margin on the right side of h - 1/2.
theorem yesMargin (m e J h sum : Nat) (budget : h ≤ J)
    (few : 4*J*e ≤ m) (kept : h*(m-e) ≤ sum) :
    4*(h*m) ≤ 4*sum + m := by
  have loss := Nat.mul_le_mul_right e budget
  rw [Nat.mul_sub] at kept
  rw [Nat.mul_assoc] at few
  omega

theorem noMargin (m e J h sum : Nat) (pos : 0 < h)
    (few : 4*J*e ≤ m) (cost : sum ≤ (h-1)*(m-e)+J*e) :
    4*sum + 3*m ≤ 4*(h*m) := by
  have upper := Nat.mul_le_mul_left (h-1) (Nat.sub_le m e)
  have eq : (h-1)*m + m = h*m := by
    rw [← Nat.succ_mul, show (h-1).succ = h by omega]
  rw [Nat.mul_assoc] at few
  omega

theorem internalWidth (a d m : Nat) (left : d ≤ a)
    (right : a + d < m) : a - d < m - 2*d := by omega

-- If the high side omits an original rank we can keep the end
-- of the low interval separate and still realize every address.
theorem separate {k n : Nat} (existsHigh : 0 < n) (gap : n < k) :
    k ≤ 2*k-1-n ∧ (2*k-1-n) + 1 + n = 2*k ∧ 2*k-1-n < 2*k-1 := by omega

#print axioms yesMargin
#print axioms noMargin
#print axioms internalWidth
#print axioms separate
end OrbitVotes
