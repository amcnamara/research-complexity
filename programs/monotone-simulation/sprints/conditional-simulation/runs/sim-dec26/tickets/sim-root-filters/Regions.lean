import Std

namespace Regions

theorem sole {R : Type} (l : Nat) (inside : R → Prop) (hits : R → Nat)
    (bound : ∀ i j, i ≠ j → inside i → hits j < l)
    (i j : R) (hi : inside i) (hj : l ≤ hits j) : i = j := by
  apply Classical.byContradiction
  intro ne
  exact (Nat.not_lt.mpr hj) (bound i j ne hi)

theorem sparseOverlap (l r u v w outside hit : Nat)
    (old : u + 3*r ≤ l) (first : v < r) (other : w ≤ r-2) (hr : 2 ≤ r)
    (near : outside ≤ r) (cover : hit ≤ u+v+w+outside) : hit < l := by omega

theorem high (l m r q w z : Nat)
    (total : q + w = m + r) (large : m ≤ q)
    (hit : l ≤ z) : w ≤ r ∧ l ≤ z := by omega

theorem low (m r q w : Nat)
    (total : q + w = m) (trueRow : r < w) : q < m := by omega

/-- All true subsets of the reserved pool use every removed essential bit. -/
theorem omission {D : Type} (base reserve T removed : D → Prop)
    (essential : ∀ d, reserve d → T d)
    (part : ∀ d, removed d → reserve d)
    (disjoint : ∀ d, reserve d → ¬base d) :
    ∀ d, removed d → T d ∧ ¬(base d ∨ (reserve d ∧ ¬removed d)) := by
  intro d h
  refine ⟨essential d (part d h), ?_⟩
  rintro (inBase | ⟨_, miss⟩)
  · exact disjoint d (part d h) inBase
  · exact miss h

theorem fixedProfile (a d G low high : Nat)
    (allLow : low = a+d) (allHigh : high = a+G)
    (oneMore : G = d+1) : high = low + 1 := by omega

#print axioms sole
#print axioms sparseOverlap
#print axioms high
#print axioms low
#print axioms omission
#print axioms fixedProfile
end Regions
