import Std

namespace ChargeCheck

/-- Counts are doubled to permit two recipients to split one unit. -/
theorem capacity (n₂ n₃ n₄ : Nat)
    (cases : (n₂ ≤ 6 ∧ n₃ ≤ 11 ∧ n₄ = 0) ∨
      (n₂ ≤ 4 ∧ n₃ = 0 ∧ n₄ ≤ 8 ∧ (n₂ > 0 → n₄ ≤ 6))) :
    2*n₂ + n₃ + 2*n₄ ≤ 23 := by omega

/-- Receipt and reservation estimates from LOCAL. The new geometric
hypothesis bounds the second charge by 23 per recipient in doubled units. -/
theorem margin (n m p z d w e : Nat)
    (receipt : 4*m + p + z + d ≤ 2*n)
    (nearby : 2*m ≤ 2*p + 23*z)
    (reserve : d ≤ z)
    (votes : 3*w ≤ 3*m + d + 3*e) :
    n + 144*w ≤ 72*n + 144*e := by omega

#print axioms capacity
#print axioms margin
end ChargeCheck
