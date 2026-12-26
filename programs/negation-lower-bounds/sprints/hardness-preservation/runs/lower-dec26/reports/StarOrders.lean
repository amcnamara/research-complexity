import Std

namespace StarOrders

-- An absent incident edge is ruled out by the two opposite singleton orders
-- if the upper vertex is a leaf.
theorem singleton (n a b : Nat) (ha : a ≤ n) (hb : b ≤ n)
    (h : a ≤ b) (h' : n - a ≤ n - b) : a = b := by omega

-- For every endpoint outside the upper cover the two scores imply this
-- local comparison. Each lower edge must therefore meet that same cover.
theorem transfer {V : Type} (A B : V → V → Prop) (C : V → Prop)
    (leaf : ∀ u v, ¬ C u → A u v → B u v)
    (cover : ∀ u v, B u v → C u ∨ C v) :
    ∀ u v, A u v → C u ∨ C v := by
  intro u v e
  by_cases h : C u
  · exact Or.inl h
  · exact cover u v (leaf u v h e)

-- The shrinkage of the untouched pool allows a uniform constant per trial.
theorem pool (n M used exc j : Nat) (hn : 6*M ≤ n) (hm : 8 ≤ M)
    (hu : 8*used ≤ 6*M) (he : 2*exc ≤ n) (hj : j ≤ 3) :
    n ≤ 4 * (n - used - exc - j) := by omega

-- Switching two threes for three twos, and shortening the other z-1 threes.
theorem balance (M z : Nat) (hz : 1 ≤ z) :
    (M + z + 1 - 2 - (z-1), M + 3 + (z-1), M + (z-1)) =
    (M, M + z + 2, M + z - 1) := by
  simp only [Prod.mk.injEq]
  omega

#print axioms singleton
#print axioms transfer
#print axioms pool
#print axioms balance

end StarOrders
