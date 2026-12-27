import Std

/-! Integer inequalities in the two disjoint edge sets of the WIDTH grid. -/
namespace LiftProducts.Grid

/-- Three floor errors, with the second doubled, cost at most two.
Parameters u,v,w are the three remainders modulo m. -/
theorem errors (m u v w e : Int)
    (hm : 0 < m) (hu : 0 ≤ u ∧ u < m) (hv : 0 ≤ v ∧ v < m)
    (hw : 0 ≤ w ∧ w < m) (he : e * m = u + 2 * v - w) :
    0 ≤ e ∧ e ≤ 2 := by
  constructor
  · apply Classical.byContradiction
    intro h
    have hh := Int.mul_le_mul_of_nonneg_right (show e ≤ -1 by omega) (Int.le_of_lt hm)
    omega
  · apply Classical.byContradiction
    intro h
    have hh := Int.mul_le_mul_of_nonneg_right (show 3 ≤ e by omega) (Int.le_of_lt hm)
    omega

/-- Successive gaps and the coarse unit translate. -/
theorem gap (m u v a g : Int)
    (hm : 0 < m) (hu : 0 ≤ u ∧ u < m) (hv : 0 ≤ v ∧ v < m)
    (ha : 0 ≤ a ∧ a < m) (hg : g * m = a + u - v) :
    g = 0 ∨ g = 1 := by
  have low : 0 ≤ g := by
    apply Classical.byContradiction
    intro h
    have hh := Int.mul_le_mul_of_nonneg_right (show g ≤ -1 by omega) (Int.le_of_lt hm)
    omega
  have high : g ≤ 1 := by
    apply Classical.byContradiction
    intro h
    have hh := Int.mul_le_mul_of_nonneg_right (show 2 ≤ g by omega) (Int.le_of_lt hm)
    omega
  omega

/-- Two links land strictly in consecutive tiles. -/
theorem tiles (d e l r : Int) (hd : 9 ≤ d) (he : 0 ≤ e ∧ e ≤ 2)
    (hl : d ≤ l ∧ l ≤ d+1) (hr : d ≤ r ∧ r ≤ d+1) :
    (0 < 1 + 6 - e ∧ 1 + 6 - e < l) ∧
    (l < d-1 + 6 - e ∧ d-1 + 6 - e < l+r) ∧
    (0 ≤ e + l ∧ e + l ≤ d+3) := by omega

#print axioms errors
#print axioms gap
#print axioms tiles
end LiftProducts.Grid
