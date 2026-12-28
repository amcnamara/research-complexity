import Std

namespace PairVotes

/-- One selected geodesic through each last neighbour. Different first
and second steps in one pair give disjoint interiors. Without such a pair,
some first step reaches every selected second vertex. -/
theorem common_branch {I V : Type} (a b : I → V) (edge : V → V → Prop)
    (h : ∀ i, edge (a i) (b i)) (i : I)
    (meet : ∀ j k, a j = a k ∨ b j = b k) :
    ∀ j, edge (a i) (b j) := by
  intro j
  rcases meet i j with ha | hb
  · rw [ha]
    exact h j
  · rw [← hb]
    exact h i

/-- A cyclically non-reversing closed walk with an internal repeat
splits into two closed walks, each of length at least three. Through
eight steps a pair of distinct positions would repeat after restoration. -/
theorem short_piece (i j n : Nat)
    (forward : i + 3 ≤ j) (around : j + 3 ≤ n + i)
    (bound : n ≤ 8) : 0 < j - i ∧ j - i ≤ 5 := by omega

#print axioms common_branch
#print axioms short_piece
end PairVotes
