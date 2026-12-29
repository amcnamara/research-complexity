import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

/- Dimension accounting for a cut. A linear section chooses one lift
   of each pure attainable response. -/
namespace Propagation
open Module LinearMap

variable {K V W X Y Z : Type} [Field K]
  [AddCommGroup V] [Module K V] [FiniteDimensional K V]
  [AddCommGroup W] [Module K W] [FiniteDimensional K W]
  [AddCommGroup X] [Module K X] [FiniteDimensional K X]
  [AddCommGroup Y] [Module K Y]
  [AddCommGroup Z] [Module K Z] [FiniteDimensional K Z]

/-- Intersecting with the supported responses loses at most the full codimension. -/
theorem pure_loss (pure kept : Submodule K W) (s : ℕ)
    (loss : finrank K W ≤ finrank K kept + s) :
    finrank K pure ≤ finrank K (pure ⊓ kept : Submodule K W) + s := by
  have := Submodule.finrank_sup_add_finrank_inf_eq pure kept
  have ub := Submodule.finrank_le (pure ⊔ kept : Submodule K W)
  omega

/-- The first map reads rows on the visited side.
    On its kernel only the crossing values matter, up to exterior-internal slopes. -/
theorem crossing (rows : V →ₗ[K] X) (cut : ker rows →ₗ[K] Y)
    (outside : ker cut →ₗ[K] Z) (inj : Function.Injective outside) :
    finrank K V ≤ finrank K X + finrank K (range cut) + finrank K Z := by
  have eq := rows.finrank_range_add_finrank_ker
  have eq' := cut.finrank_range_add_finrank_ker
  have ub := Submodule.finrank_le (range rows)
  have ub' := LinearMap.finrank_le_finrank_of_injective inj
  omega

/-- A loss of g dimensions is needed only once. -/
theorem terminals (edges inside outside b vars checks d g r s pure kept : ℕ)
    (decomp : edges = inside + outside + b)
    (stars : 2*d + vars = 2*inside + b + checks)
    (diff : 3*checks ≤ 3*vars + b)
    (rank : edges ≤ pure + g) (loss : pure ≤ kept + s)
    (bound : kept ≤ d + r + outside) :
    b ≤ 3*(r+s+g) := by omega

#print axioms pure_loss
#print axioms crossing
#print axioms terminals
end Propagation
