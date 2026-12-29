import Mathlib.LinearAlgebra.Dual.Lemmas

namespace Mixed

variable {K X Y R : Type*} [Field K]
  [AddCommGroup X] [Module K X] [AddCommGroup Y] [Module K Y]
  [AddCommGroup R] [Module K R]

/-- Every boundary test is equivalent to a single multiplier condition,
    with the same boundary value throughout. In characteristic two the
    displayed subtraction is addition. -/
theorem signedBoundary (D : X →ₗ[K] R) (a : Module.Dual K X)
    (E : Y →ₗ[K] Module.Dual K X) (y : Y) :
    (∀ u, D u = 0 → a u = E y u) ↔
      ∃ μ : Module.Dual K R, D.dualMap μ = a - E y := by
  change _ ↔ a - E y ∈ LinearMap.range D.dualMap
  rw [LinearMap.range_dualMap_eq_dualAnnihilator_ker, Submodule.mem_dualAnnihilator]
  simp only [LinearMap.mem_ker, LinearMap.sub_apply, sub_eq_zero]

/-- With matching projections, a dense endpoint cannot meet a sparse
    endpoint along a block with at least three coordinates. The two
    losses in this inequality are measured in the original coordinates. -/
theorem separated (d j rank other q : ℕ) (hq : 3 ≤ q)
    (dense : d ≤ j + 1) (sparse : other ≤ 1)
    (proj : rank + d ≥ j + q) (matchRank : rank ≤ other) : False := by
  omega

/-- For a smaller extreme set, every exiting edge hits an exception.
    This form also accounts for all excess units at the exceptions. -/
theorem minority (small bad excess c deg d : ℕ)
    (expand : small ≤ c * bad) (boundary : bad ≤ deg * excess) :
    d * small + d * excess ≤ d * (c * deg + 1) * excess := by
  have h := expand.trans (Nat.mul_le_mul_left c boundary)
  rw [← Nat.mul_add, mul_assoc d, add_mul, one_mul, mul_assoc c]
  exact Nat.mul_le_mul_left _ (Nat.add_le_add_right h _)

#print axioms signedBoundary
#print axioms separated
#print axioms minority
end Mixed
