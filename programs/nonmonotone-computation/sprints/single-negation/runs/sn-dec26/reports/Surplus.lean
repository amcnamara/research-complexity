import Std

namespace SingleNegation

/-- A positive path is determined by its two ordered cofactors. -/
theorem recover (h : Bool → Bool) (ordered : h false ≤ h true) (v : Bool) :
    (h false || (h true && v)) = h v := by
  cases v
  · simp
  · cases a : h false <;> cases b : h true <;> simp_all
    exact absurd ordered (by decide)

/-- A positive overflow and a positive occupancy test control all decreases. -/
def extendBit (c d y : Bool) : Bool := c || (d && y)

theorem decrease (c d y c' d' y' : Bool) (hc : c ≤ c') (hd : d ≤ d')
    (drop : extendBit c d y > extendBit c' d' y') :
    c = false ∧ c' = false ∧ d = true ∧ d' = true ∧ y = true ∧ y' = false := by
  revert hc hd drop
  cases c <;> cases c' <;> cases d <;> cases d' <;>
    cases y <;> cases y' <;> decide

theorem ordered_counts (e q leaves trees forks paths : Nat)
    (hl : leaves ≤ 2 * e + q) (ht : trees ≤ e + q + 1)
    (hf : forks ≤ leaves) (hp : paths ≤ 2 * leaves) :
    2 * paths + trees ≤ 9 * (e + q) + 1 ∧
    forks + 2 * paths + q ≤ 10 * (e + q) := by
  omega

#print axioms recover
#print axioms decrease
#print axioms ordered_counts

end SingleNegation
