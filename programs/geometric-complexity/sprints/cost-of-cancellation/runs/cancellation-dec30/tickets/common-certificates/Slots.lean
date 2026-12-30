import Mathlib.Data.Real.Archimedean
import Mathlib.Tactic.Linarith

namespace CommonCertificates

/-- Consecutive intervals may share an endpoint, but cannot both
assign its half-integer slot a positive coefficient. -/
theorem disjointIntervals (a b c d x : ℝ) (h : b ≤ c)
    (hx : a < x ∧ x < b) (hy : c < x ∧ x < d) : False := by
  exact (not_lt_of_ge (le_trans (le_of_lt hx.2) h)) hy.1

/-- For a full load, a half-integer slot lies at least a quarter
inside both ends. The result includes both ties at the endpoints. -/
theorem slot (u : ℝ) (k : ℕ) (hu : 0 ≤ u) (hk : u + 1 ≤ k) :
    ∃ j : ℤ, 1 ≤ j ∧ (j : ℝ) ≤ 2*k ∧
      u + 1/4 ≤ (j : ℝ)/2 ∧ (j : ℝ)/2 ≤ u + 3/4 := by
  let j : ℤ := ⌈2*u + 1/2⌉
  have lower : 2*u + 1/2 ≤ (j : ℝ) := Int.le_ceil _
  have upper : (j : ℝ) < 2*u + 1/2 + 1 := Int.ceil_lt_add_one _
  have pos : 0 < (j : ℝ) := by linarith
  have pos' : (0 : ℤ) < j := by exact_mod_cast pos
  exact ⟨j, Int.add_one_le_of_lt pos', by linarith, by linarith, by linarith⟩

#print axioms disjointIntervals
#print axioms slot

end CommonCertificates
