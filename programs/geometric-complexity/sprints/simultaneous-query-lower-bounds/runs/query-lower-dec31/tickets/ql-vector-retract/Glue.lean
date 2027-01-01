import Mathlib.LinearAlgebra.Dimension.LinearMap
import Mathlib.LinearAlgebra.Basis.VectorSpace
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace Compatible

variable {F E M H : Type*} [Field F] [AddCommGroup E] [Module F E]
  [AddCommGroup M] [Module F M] [AddCommGroup H] [Module F H]

/-- A correction factors through just the stacked probes. In particular
    it vanishes wherever every probe vanishes. -/
theorem correction (R : Submodule F E) (D : R →ₗ[F] H) (A : E →ₗ[F] M)
    (stop : ∀ r : R, A r.val = 0 → D r = 0) :
    ∃ B : M →ₗ[F] H, ∀ r : R, B (A r.val) = D r := by
  let f := A.comp R.subtype
  obtain ⟨g, hg⟩ := f.rangeRestrict.exists_rightInverse_of_surjective f.range_rangeRestrict
  obtain ⟨B, hB⟩ := (D.comp g).exists_extend
  refine ⟨B, fun r => ?_⟩
  let y := f.rangeRestrict r
  have right : f.rangeRestrict (g y) = y := LinearMap.congr_fun hg y
  have eq : f (g y) = f r := congrArg Subtype.val right
  have dz := stop (g y - r) (show f (g y - r) = 0 by rw [map_sub, eq, sub_self])
  have lift : B (A r.val) = D (g y) := LinearMap.congr_fun hB y
  rw [lift]
  exact sub_eq_zero.mp ((map_sub D _ _).symm.trans dz)

/-- A finite prefix of the tail sum is bounded by the total available
    dimension times the one-step comparison factor. -/
theorem expectedLength {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]
    (p r : ℕ → K) (c : K) (hc : 0 ≤ c)
    (nonneg : ∀ i, 0 ≤ r i)
    (step : ∀ i, p i ≤ c * (r i - r (i+1))) (t : ℕ) :
    ∑ i ∈ Finset.range t, p i ≤ c * r 0 := by
  calc
    _ ≤ ∑ i ∈ Finset.range t, c * (r i - r (i+1)) :=
      Finset.sum_le_sum fun i _ => step i
    _ = c * (r 0 - r t) := by rw [← Finset.mul_sum, Finset.sum_range_sub']
    _ ≤ _ := mul_le_mul_of_nonneg_left (sub_le_self _ (nonneg _)) hc

#print axioms correction
#print axioms expectedLength

end Compatible
