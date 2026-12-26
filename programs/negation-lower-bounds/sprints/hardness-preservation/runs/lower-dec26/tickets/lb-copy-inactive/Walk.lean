import CslibFrontier.Foundations.Combinatorics.Expander.RelativeShearTranslation

namespace Inactive

/-- The small-set threshold count in (6), before integration over price levels.
The supplied second moment is the contraction bound on a centered indicator. -/
theorem fewExpensive {Ω : Type} [Fintype Ω] (T : Finset Ω)
    (p : Ω → ℝ) (ε α budget : ℝ) (pos : 0 < ε) (small : α ≤ ε / 2)
    (expensive : ∀ x ∈ T, ε ≤ p x)
    (moment : ∑ x, (p x - α) ^ 2 ≤ budget) :
    (T.card : ℝ) * ε ^ 2 ≤ 4 * budget := by
  have h : ∑ _x ∈ T, (ε / 2) ^ 2 ≤ budget := by
    apply le_trans (b := ∑ x ∈ T, (p x - α) ^ 2)
    · apply Finset.sum_le_sum
      intro x hx
      exact pow_le_pow_left₀ (by positivity : 0 ≤ ε / 2) (by linarith [expensive x hx]) 2
    · exact le_trans (Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ T)
        fun _ _ _ => sq_nonneg _) moment
  rw [Finset.sum_const, nsmul_eq_mul] at h
  linarith

#print axioms fewExpensive
#print axioms Cslib.RotationMap.expect_sq_sub_expect_fiber_le_twistedShearTranslation

end Inactive
