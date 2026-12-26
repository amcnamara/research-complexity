import Mathlib.Data.Int.Basic

namespace AdjacentFive

/-- Use signed differences of multiplicities. The parameter u is
    integral because the orders 2 and 3 are coprime. -/
theorem accounts (R S T : ℤ) (mass : 2*R+3*S = 5*T) :
    ∃ u : ℤ, R = T+3*u ∧ S = T-2*u ∧ R+S-T = T+u := by
  exact ⟨R+S-2*T, by omega⟩

/-- After reserving t distinct 3 into 5 joins the two central
    position inequalities are exactly a two-sided slack condition. -/
theorem interval (T S t u : ℤ) (count : S = T-2*u) :
    (T-t ≤ 2*(S-t) ∧ 2*(S-t) ≤ 3*(T-t)) ↔
    (t ≤ T-4*u ∧ t ≤ T+4*u) := by omega

/-- Once the middle positions are filled, the remaining positions in
    fibres 1,5 and 2,4 can take the two ends of each length-2 source. -/
theorem fill (R S T : ℕ) (mass : 2*R+3*S = 5*T)
    (l : T ≤ 2*S) (h : 2*S ≤ 3*T) :
    S ≤ 2*T ∧ 2*S-T ≤ 2*T ∧
    (2*T-S)+(2*T-(2*S-T)) = 2*R := by omega

/-- A nonzero discrepancy with positive room always leaves a target
    centre that cannot be occupied from a length-5 source. -/
theorem force (T u t : ℤ) (diff : u ≠ 0)
    (lo : t ≤ T-4*u) (hi : t ≤ T+4*u) :
    t < T ∧ t < T+3*u ∧ t < T-2*u := by omega

/-- A hard sequence surviving even the first offer has at most
    4/3 times the surplus in excess length-5 units. -/
theorem pad (T u D : ℤ) (price : D = T+u)
    (lo : 0 ≤ T-4*u) (hi : 0 ≤ T+4*u) :
    3*T ≤ 4*D ∧ 3*u ≤ D ∧ -3*u ≤ D := by omega

#print axioms accounts
#print axioms interval
#print axioms fill
#print axioms force
#print axioms pad
end AdjacentFive
