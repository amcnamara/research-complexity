import Mathlib.Analysis.InnerProductSpace.Projection

namespace PrefixRounding

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]

/-- One rounding step, on the entire purified system including spectator factors.
W is the previous rounded space, V the independent fit, U the projected image. -/
theorem rejection (W V U : Submodule ℂ E) [W.HasOrthogonalProjection]
    [V.HasOrthogonalProjection] [U.HasOrthogonalProjection]
    (image : ∀ v ∈ V, (W.orthogonalProjection v : E) ∈ U) (x : E) :
    ‖x - U.orthogonalProjection x‖ ^ 2 ≤
      ‖x - W.orthogonalProjection x‖ ^ 2 + ‖x - V.orthogonalProjection x‖ ^ 2 := by
  let v : E := V.orthogonalProjection x
  let u : U := ⟨W.orthogonalProjection v, image v (V.orthogonalProjection x).property⟩
  have best : ‖x - U.orthogonalProjection x‖ ≤ ‖x - u‖ := by
    rw [Submodule.orthogonalProjection_minimal]
    exact ciInf_le ⟨0, Set.forall_mem_range.mpr fun _ => norm_nonneg _⟩ u
  have split : x - (u : E) = (x - W.orthogonalProjection x) +
      (W.orthogonalProjection (x - v) : E) := by
    rw [map_sub, Submodule.coe_sub, sub_add_sub_cancel]
  have orth := W.orthogonalProjection_inner_eq_zero x _
    (W.orthogonalProjection (x - v)).property
  refine (pow_le_pow_left₀ (norm_nonneg _) best 2).trans ?_
  rw [split, sq, norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero _ _ orth, ← sq, ← sq]
  apply add_le_add_left
  exact pow_le_pow_left₀ (norm_nonneg _)
    ((W.orthogonalProjection.le_opNorm (x - v)).trans
      (mul_le_of_le_one_left (norm_nonneg _) W.orthogonalProjection_norm_le)) 2

#print axioms rejection
end PrefixRounding
