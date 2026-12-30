import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Real.Basic

/-! Formal wires include all previous maxima, even if their realized
values are dependent. X is the formal space and V the current price space. -/

namespace RoundCheck
open Module
variable {V X : Type} [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]
  [AddCommGroup X] [Module ℝ X] [FiniteDimensional ℝ X]

omit [FiniteDimensional ℝ V] in
theorem mapped (P : X →ₗ[ℝ] V) (O H : Submodule ℝ X)
    (sub : O ≤ H) (known : O ≤ LinearMap.ker P) :
    finrank ℝ (H.map P) + finrank ℝ O ≤ finrank ℝ H := by
  let g : H →ₗ[ℝ] V := P.comp H.subtype
  let old := Submodule.inclusion sub
  have fix : ∀ v, g (old v) = 0 := fun v => known v.property
  let inc := old.codRestrict (LinearMap.ker g) (fun v => fix v)
  have inj : Function.Injective inc := by
    intro x y eq
    exact Subtype.ext (congrArg (fun v : LinearMap.ker g => (v.val.val : X)) eq)
  have lb := LinearMap.finrank_le_finrank_of_injective inj
  have dim : finrank ℝ (LinearMap.range g) + finrank ℝ (LinearMap.ker g) = finrank ℝ H :=
    LinearMap.finrank_range_add_finrank_ker g
  have ran : LinearMap.range g = H.map P := by
    rw [show g = P.comp H.subtype from rfl, LinearMap.range_comp,
        Submodule.range_subtype]
  rw [ran] at dim
  exact (Nat.add_le_add_left lb _).trans_eq dim

/-- H contains all rows to date. O is the earlier span, padded by zeros.
A is the linear part of the current affine substitution into the wires. -/
theorem remaining (A : V →ₗ[ℝ] X) (O H : Submodule ℝ (Dual ℝ X))
    (sub : O ≤ H) (known : O ≤ LinearMap.ker A.dualMap) :
    finrank ℝ V ≤ finrank ℝ (H.map A.dualMap).dualCoannihilator +
      (finrank ℝ H - finrank ℝ O) := by
  have dim := mapped A.dualMap O H sub known
  have codim := Subspace.finrank_add_finrank_dualCoannihilator_eq (H.map A.dualMap)
  omega

omit [FiniteDimensional ℝ V] [FiniteDimensional ℝ X] in
/-- The center need not be in the kernel. A list of affine answers agrees
exactly, so an arbitrary (possibly discontinuous) choice function agrees. -/
theorem transcript {ι Decision : Type} (A : V →ₗ[ℝ] X) (a : X) (center change : V)
    (H : Submodule ℝ (Dual ℝ X)) (row : ι → Dual ℝ X) (bias : ι → ℝ)
    (inside : ∀ i, row i ∈ H) (zero : change ∈ (H.map A.dualMap).dualCoannihilator)
    (choose : (ι → ℝ) → Decision) :
    choose (fun i => row i (a + A (center + change)) + bias i) =
    choose (fun i => row i (a + A center) + bias i) := by
  apply congrArg choose
  funext i
  have z : row i (A change) = 0 :=
    (Submodule.mem_dualCoannihilator change).mp zero (A.dualMap (row i))
      ⟨row i, inside i, rfl⟩
  rw [map_add, map_add, map_add, z, add_zero, ← map_add]

#print axioms mapped
#print axioms remaining
#print axioms transcript
end RoundCheck
