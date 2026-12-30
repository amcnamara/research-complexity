import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.Basis.VectorSpace

/-! Joint linear prices with arbitrary mixing between blocks.
    An unobserved vector can move the other blocks at the same time. -/
namespace JointReaders
open LinearMap Module
noncomputable section

variable {K V Y ι : Type*} [Field K] [Fintype ι]
    [AddCommGroup V] [Module K V] [FiniteDimensional K V]
    [AddCommGroup Y] [Module K Y]
variable (A : (ι → V) →ₗ[K] Y)

def seenFree (i : ι) : (ker A) →ₗ[K] V :=
  (LinearMap.proj i).comp (ker A).subtype

/-- The sum of the codimensions of the projected kernel spaces
is bounded by the joint rank, charging shared rows just once. -/
theorem total_cost :
    (∑ i, (finrank K V - finrank K (range (seenFree A i)))) ≤
    finrank K (range A) := by
  let g := LinearMap.pi fun i => (seenFree A i).rangeRestrict
  have hg : Function.Injective g := by
    intro u v h
    apply Subtype.ext
    funext i
    exact congrArg Subtype.val (congrFun h i)
  have hr := LinearMap.finrank_le_finrank_of_injective hg
  rw [finrank_pi_fintype] at hr
  have ha := A.finrank_range_add_finrank_ker
  rw [finrank_pi_fintype] at ha
  have eq : (∑ i, (finrank K V - finrank K (range (seenFree A i)))) +
      (∑ i, finrank K (range (seenFree A i))) = ∑ _i : ι, finrank K V := by
    rw [← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun i _ => Nat.sub_add_cancel (range (seenFree A i)).finrank_le
  omega

omit [Fintype ι] [FiniteDimensional K V] in
/-- A whole linear family of probes in one projected kernel lifts
linearly, with all observations unchanged. -/
theorem simultaneous_shift (i : ι) :
    ∃ T : (range (seenFree A i)) →ₗ[K] (ι → V),
      (∀ w, T w i = w.val) ∧ (∀ w x, A (x + T w) = A x) := by
  let f := seenFree A i
  obtain ⟨s, hs⟩ := f.rangeRestrict.exists_rightInverse_of_surjective f.range_rangeRestrict
  refine ⟨(ker A).subtype.comp s, ?_, ?_⟩
  · intro w
    exact congrArg Subtype.val (LinearMap.congr_fun hs w)
  · intro w x
    rw [map_add]
    exact add_eq_left.mpr (mem_ker.mp (s w).property)

#print axioms total_cost
#print axioms simultaneous_shift
end
end JointReaders
