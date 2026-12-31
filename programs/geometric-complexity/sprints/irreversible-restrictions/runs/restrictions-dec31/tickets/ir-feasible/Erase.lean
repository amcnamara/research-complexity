import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions

namespace ResponseErasure

open Module

variable {V : Type} [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]

/-- Target rows persist in the remaining response span after loss
    of at most two slots per erased physical position. -/
theorem retained (U W E : Submodule ℝ V)
    (h : U ≤ W ⊔ E) (t : ℕ) (he : finrank ℝ E ≤ 2*t) :
    finrank ℝ U ≤ finrank ℝ ↥(U ⊓ W) + 2*t := by
  have h₁ := Submodule.finrank_mono (show U ⊔ W ≤ W ⊔ E from sup_le h le_sup_left)
  have h₂ := Submodule.finrank_sup_add_finrank_inf_eq U W
  have h₃ := Submodule.finrank_sup_add_finrank_inf_eq W E
  omega

/-- If both slots of h positions have been set aside, every fixed
    decoder has a large subspace of mixed readings independent of them. -/
theorem all_decoders {I : Type} [Fintype I]
    (X : V →ₗ[ℝ] (I × Bool → ℝ)) :
    finrank ℝ V ≤ finrank ℝ ↥(LinearMap.ker X) + 2*Fintype.card I := by
  have h := X.finrank_range_add_finrank_ker
  have r := Submodule.finrank_le (LinearMap.range X)
  rw [Module.finrank_pi, Fintype.card_prod, Fintype.card_bool] at r
  omega

#print axioms retained
#print axioms all_decoders
end ResponseErasure
