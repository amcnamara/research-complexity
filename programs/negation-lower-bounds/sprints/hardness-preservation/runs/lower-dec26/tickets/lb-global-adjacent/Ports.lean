import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace AdjacentPorts
open Finset

/-- Signed count differences for source minus target on paths of
    orders 2,3,5.  A positive drop in either statistic only costs
    the stated one-sided increase in edge count. -/
theorem controls (R S T d u : ℤ) (two : R = T + 3*u)
    (three : S = T - 2*u) (price : d = T + u) :
    (R + S - 2*T = u ∧ 4*T - R - S = 2*d - 3*u) ∧
    (S-T = -2*u ∧ 2*T - S = d+u) := by omega

/-- On components of sizes 1,2,3 the surplus d and the drop k in
    non-singletons determine the three multiplicity differences. -/
theorem differences (i j l d k : ℤ)
    (balanced : i + 2*j + 3*l = 0)
    (edges : j + 2*l = -d) (loss : j + l = k) :
    i = d-k ∧ j = d+2*k ∧ l = -(d+k) := by omega

/-- Counting shapes on an upper word and removing a feasible lower
    count vector spends exactly the same total discrepancy. -/
theorem remainder {I : Type} [Fintype I] (h q : I → ℕ)
    (valid : ∀ i, q i ≤ h i) (d : ℕ)
    (total : (∑ i, h i) = (∑ i, q i) + d) :
    (∑ i, (h i - q i)) = d := by
  have e : (∑ i, (h i - q i)) + (∑ i, q i) = ∑ i, h i := by
    rw [← sum_add_distrib]
    exact sum_congr rfl fun i _ => Nat.sub_add_cancel (valid i)
  omega

/-- After padding there are C triples on the source and C+d+k on
    the target.  The number of units is unchanged, and the two
    differences in the unexpanded path comparison are preserved. -/
theorem padding (a b x y C d k : ℕ)
    (singletons : a+k = b+d) (pairs : x = y+d+2*k) :
    a+2*x+3*C = b+2*y+3*(C+d+k) ∧
    x+2*C+d = y+2*(C+d+k) ∧
    x+C = y+(C+d+k)+k := by omega

/-- An injective placement of non-singleton components of the lower
    into non-singletons of the upper contradicts a strict drop. -/
theorem shortage {X Y : Type} [Fintype X] [Fintype Y]
    (f : X → Y) (distinct : Function.Injective f)
    (drop : Fintype.card Y < Fintype.card X) : False :=
  Nat.not_le.mpr drop (Fintype.card_le_of_injective f distinct)

#print axioms controls
#print axioms differences
#print axioms remainder
#print axioms padding
#print axioms shortage
end AdjacentPorts
