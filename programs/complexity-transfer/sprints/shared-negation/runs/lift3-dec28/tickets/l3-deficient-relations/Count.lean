import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

namespace Count
open LinearMap Module

variable {K W I E : Type} [Field K]
  [AddCommGroup W] [Module K W] [FiniteDimensional K W]
  [AddCommGroup I] [Module K I]
  [AddCommGroup E] [Module K E]

/-- W is the product of directions. Keeping all external coordinate images
    can charge a quotient rank when the external reading is a fixed map. -/
theorem slack (delta : W →ₗ[K] I) (readout : ker delta →ₗ[K] E)
    (raw : ℕ) (localBound : finrank K W ≤ raw) :
    raw - finrank K (range readout) =
      raw - finrank K W + finrank K (range delta) + finrank K (ker readout) := by
  have := delta.finrank_range_add_finrank_ker
  have h := readout.finrank_range_add_finrank_ker
  omega

theorem product_count (d x y : ℕ) :
    2^d * (2^x * 2^y) = (2:ℕ)^(d+x+y) := by
  rw [pow_add, pow_add, mul_assoc]

theorem cost (cut overlap t a b : ℕ)
    (small : cut ≤ t) (left : a ≤ t) (right : b ≤ t)
    (joined : a + b = cut + 2*overlap) :
    2*(cut+overlap) ≤ 3*t := by omega

#print axioms slack
#print axioms product_count
#print axioms cost
end Count
