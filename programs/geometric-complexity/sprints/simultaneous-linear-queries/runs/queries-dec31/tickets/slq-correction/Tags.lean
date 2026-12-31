import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Finrank

namespace CommonCorrection
open Module
variable {F C V : Type*} [Field F] [AddCommGroup C] [Module F C]
  [FiniteDimensional F C] [AddCommGroup V] [Module F V]

/-- Each coefficient choice can contribute in just its own disjoint
    block. With more blocks than coefficients some residual vanishes. -/
theorem tags {n : ℕ} (c : Fin n → C) (P : Fin n → C →ₗ[F] V)
    (h : ∀ i j, j ≠ i → P i (c j) = 0) (hd : finrank F C < n) :
    ∃ i, P i (c i) = 0 := by
  by_contra! hn
  have hl : LinearIndependent F c := by
    apply Fintype.linearIndependent_iff.mpr
    intro g hg i
    have he := congrArg (P i) hg
    rw [map_sum, map_zero, Finset.sum_eq_single i] at he
    · rw [map_smul] at he
      exact (smul_eq_zero.mp he).resolve_right (hn i)
    · intro j _ hj
      rw [map_smul, h i j hj, smul_zero]
    · simp
  have hb := hl.fintype_card_le_finrank
  rw [Fintype.card_fin] at hb
  exact (not_lt_of_ge hb) hd

#print axioms tags
end CommonCorrection
