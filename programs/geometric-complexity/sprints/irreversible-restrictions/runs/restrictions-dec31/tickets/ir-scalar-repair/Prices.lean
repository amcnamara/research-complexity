import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace ScalarPrices

/-- The adverse contributions of each neighbour are nonnegative.
Clipping any contribution at the available surplus preserves the hinge. -/
theorem cap {ι : Type*} (s : Finset ι) (p : ι → ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (w : ℝ) :
    let d := max w 0
    max (d - ∑ i ∈ s, min (p i) d) 0 = max (w - ∑ i ∈ s, p i) 0 := by
  intro d
  have hd : 0 ≤ d := le_max_right _ _
  have hw : w ≤ d := le_max_left _ _
  by_cases h : ∀ i ∈ s, p i ≤ d
  · rw [Finset.sum_congr rfl (fun i hi => min_eq_left (h i hi))]
    rcases le_total 0 w with h'|h'
    · rw [show d = w from max_eq_left h']
    · have hn := Finset.sum_nonneg hp
      have hz : d = 0 := max_eq_right h'
      rw [max_eq_right (show d - ∑ i ∈ s, p i ≤ 0 by linarith),
          max_eq_right (show w - ∑ i ∈ s, p i ≤ 0 by linarith)]
  · push_neg at h
    obtain ⟨i, hi, hl⟩ := h
    have a := Finset.single_le_sum hp hi
    have b : min (p i) d ≤ ∑ j ∈ s, min (p j) d :=
      Finset.single_le_sum (f := fun j => min (p j) d)
        (fun j hj => le_min (hp j hj) hd) hi
    rw [min_eq_right hl.le] at b
    rw [max_eq_right (sub_nonpos.mpr b),
        max_eq_right (sub_nonpos.mpr (hw.trans (hl.le.trans a)))]

/-- If the common minimum is active, each positive moved amount is
incident with the selected label and the old margin exceeds total mass. -/
theorem active {outside margin total threshold amount selector : ℝ}
    (out : outside ≤ threshold)
    (slack : 2*total-margin ≤ threshold)
    (nn : 0 ≤ selector) (small : amount ≤ total)
    (moves : 0 < max (amount-threshold-selector) 0) :
    outside < amount ∧ total < margin := by
  have pos : 0 < amount-threshold-selector := by
    by_contra! h
    rw [max_eq_right h] at moves
    exact (lt_irrefl _ moves)
  constructor <;> linarith

/-- The unpreferred score may rise by a total up to the certified budget. -/
theorem safeShift {preferred other delta total margin : ℝ}
    (loss : margin ≤ preferred - other)
    (space : total ≤ margin) (bound : delta ≤ total) (nn : 0 ≤ delta) :
    max preferred (other+delta) = max preferred other := by
  rw [max_eq_left (by linarith : other+delta ≤ preferred),
      max_eq_left (by linarith : other ≤ preferred)]

/-- Conditional on x_j, moving unary and incident prices changes
only the losing score, by at most the relevant margin. -/
theorem transfer {margin0 margin1 u v a w : ℝ}
    (hu : 0 ≤ u) (hv : 0 ≤ v) (su : u ≤ margin0) (sv : v ≤ margin1)
    (zeroCase : a ≤ -margin0) (oneCase : margin1 ≤ w) :
    max 0 (a+u) = max 0 a ∧ v + max 0 (w-v) = max 0 w := by
  constructor
  · rw [max_eq_left (by linarith : a+u ≤ 0), max_eq_left (by linarith : a ≤ 0)]
  · rw [max_eq_right (by linarith : 0 ≤ w-v), max_eq_right (by linarith : 0 ≤ w)]
    linarith

/-- A negative bank total at a single legal probe necessitates its
original strict monitor if the affine-slice failure has been excluded. -/
theorem mustKeep {x : ℝ} (h : x ≤ -1)
    (noCollapse : |1 - max (1-x) 0 - 1/2| < (3:ℝ)/2) : False := by
  rw [max_eq_left (by linarith : 0 ≤ 1-x)] at noCollapse
  have := (abs_lt.mp noCollapse).1
  linarith

#print axioms cap
#print axioms active
#print axioms safeShift
#print axioms transfer
#print axioms mustKeep

end ScalarPrices
