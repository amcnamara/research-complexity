import Std

namespace ValueTree

/-- Ten times the sparse spill exponent is negative for i ≤ D. -/
theorem spill (D i : Int) (pos : 0 ≤ D) (hi : i ≤ D) :
    10 * (1000 - D - 40 - 3000) + D + 5*i < 0 := by omega

/-- Both tagged margins retain half their incoming allowance when
the two collision charges fit the respective half-budgets. -/
theorem margins (z W c t : Nat) (a : 2*c ≤ z) (b : 2*t ≤ W-z)
    (hz : z ≤ W) :
    z ≤ 2*(z-c) ∧ W-z ≤ 2*((W-c-t)-(z-c)) := by omega

#print axioms spill
#print axioms margins
end ValueTree
