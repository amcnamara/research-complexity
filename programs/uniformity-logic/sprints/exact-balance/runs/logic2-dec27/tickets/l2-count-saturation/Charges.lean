import Std

/- Integer accounting for saturation on graphs of maximum degree three. -/
namespace Saturation

/-- Component calculation. The second input records intersection savings
    in a connected family of j retained cycles, charging squares twice.
    The graph arguments giving these bounds are external premises. -/
theorem cluster (j t s d roots : Nat)
    (nonempty : 1 ≤ j) (overlap : t + s ≤ 7*j + 1) (degree : d ≤ t)
    (outside : roots ≤ t + s + 4*d)
    (one : j = 1 → roots ≤ 8 ∧ (roots = 0 ∨ 1 ≤ d)) :
    20*roots ≤ 79*(2*j+d) := by
  by_cases h : j = 1
  · have p := one h
    omega
  · omega

theorem clusters (ids : List Nat) (charges budget : Nat → Nat)
    (h : ∀ i, i ∈ ids → 20 * charges i ≤ 79 * budget i) :
    20 * (ids.map charges).sum ≤ 79 * (ids.map budget).sum := by
  induction ids with
  | nil => simp
  | cons n ns ih =>
    have a := ih (by intro i hi; exact h i (List.mem_cons_of_mem _ hi))
    have b := h n (by simp)
    simp only [List.map_cons, List.sum_cons]
    omega

/-- At least n/2 winners. 2h + n2 is twice D in the text. -/
theorem entropy (n e n0 n1 n2 h leaf rest : Nat)
    (degrees : 2*e + 3*n0 + 2*n1 + n2 = 3*n)
    (branch : leaf ≤ 8*n1) (bound : 20*rest ≤ 79*(2*h+n2))
    (wins : n ≤ 2*(leaf+rest)) :
    160*e + (2*h+n2) + 240*n0 ≤ 230*n + 160*h := by
  omega

/-- A thin boundary is available within four steps from at least half the vertices. -/
theorem layers (n a b c d e : Nat) (start : n ≤ 2*a) (stop : e ≤ n) :
    7*n + 15*b ≤ 30*a ∨ 7*n + 15*c ≤ 30*b ∨
    7*n + 15*d ≤ 30*c ∨ 7*n + 15*e ≤ 30*d := by
  omega

#print axioms cluster
#print axioms clusters
#print axioms entropy
#print axioms layers
end Saturation
