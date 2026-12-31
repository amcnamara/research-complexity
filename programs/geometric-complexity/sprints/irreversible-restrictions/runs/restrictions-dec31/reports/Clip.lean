import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! The gap to one losing vertex after clipping a normal decomposition.
The residual price contributes at least -z. The nonnegative c i are
the face deficits at that vertex for the chosen normal basis. -/
namespace RestrictionClip
open Finset

theorem clippedGap {ι : Type} (s : Finset ι) (t c : ι → ℝ) (R z K : ℝ)
    (hR : 0 ≤ R) (hK : 0 ≤ K)
    (budget : z + ∑ i ∈ s, max 0 (-t i) * K ≤ R)
    (bounds : ∀ i ∈ s, 1 ≤ c i ∧ c i ≤ K)
    (j : ι) (hj : j ∈ s) (cut : R < t j) :
    z ≤ ∑ i ∈ s, min (t i) R * c i := by
  let f := fun i => min (t i) R * c i + max 0 (-t i) * K
  have nonneg : ∀ i ∈ s, 0 ≤ f i := by
    intro i hi
    obtain ⟨lo, up⟩ := bounds i hi
    dsimp [f]
    by_cases ht : 0 ≤ t i
    · exact add_nonneg (mul_nonneg (le_min ht hR) (by linarith))
        (mul_nonneg (le_max_left _ _) hK)
    · rw [min_eq_left (by linarith : t i ≤ R), max_eq_right (by linarith : 0 ≤ -t i)]
      nlinarith
  have anchor : R ≤ f j := by
    dsimp [f]
    rw [min_eq_right cut.le, max_eq_left (by linarith : -t j ≤ 0)]
    nlinarith [(bounds j hj).1]
  have total := anchor.trans (single_le_sum nonneg hj)
  dsimp [f] at total
  rw [sum_add_distrib] at total
  linarith

#print axioms clippedGap
end RestrictionClip
