import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

namespace Fiber
open Module LinearMap

variable {K W J X : Type} [Field K]
  [AddCommGroup W] [Module K W] [FiniteDimensional K W]
  [AddCommGroup J] [Module K J] [AddCommGroup X] [Module K X]

/-- W consists of the changes to the joined bits and exterior at fixed outer cut.
    The first map reads the joined bits, the second only the exterior. -/
theorem join (joint : W →ₗ[K] J) (ext : W →ₗ[K] X)
    (f₁ f₂ : ℕ) (disjoint : finrank K (ker joint) = f₁ + f₂) :
    finrank K (range ext) + finrank K (ker ext) =
      f₁ + f₂ + finrank K (range joint) := by
  have := joint.finrank_range_add_finrank_ker
  have h := ext.finrank_range_add_finrank_ker
  omega

theorem score (q₁ q₂ f₁ f₂ h z f : ℕ)
    (left : f₁ ≤ q₁) (right : f₂ ≤ q₂)
    (joined : f + z = f₁ + f₂ + h) (bound : f ≤ q₁ + q₂) :
    (q₁ + q₂ - f) + h = (q₁ - f₁) + (q₂ - f₂) + z := by omega

theorem step (q d d' : ℕ) (gain : d' ≤ d + 1) :
    q - d ≤ q + 1 - d' := by omega

#print axioms join
#print axioms score
#print axioms step
end Fiber
