import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions

/-! Joint rank of overlapping prices controlled by a common observation
and the remaining per-output movements. -/
namespace OverlappingReaders
open LinearMap Module
noncomputable section

variable {K V E Y ι : Type*} [Field K] [Fintype ι]
    [AddCommGroup V] [Module K V] [FiniteDimensional K V]
    [AddCommGroup E] [Module K E]
    [AddCommGroup Y] [Module K Y]

theorem joint_rank (H : V →ₗ[K] Y) (P : V →ₗ[K] (ι → E)) :
    finrank K (range P) ≤ finrank K (range H) +
      ∑ i, finrank K (range ((LinearMap.proj i).comp (P.comp (ker H).subtype))) := by
  let C := P.comp (ker H).subtype
  let f : ker C →ₗ[K] ker P :=
    ((ker H).subtype.comp (ker C).subtype).codRestrict (ker P) fun x =>
      mem_ker.mpr (mem_ker.mp x.property)
  have hf : Function.Injective f := by
    intro x y h
    have hh := congrArg (fun z : ker P => z.val) h
    apply Subtype.ext
    apply Subtype.ext
    exact hh
  have hk := LinearMap.finrank_le_finrank_of_injective hf
  let obs := fun i => (LinearMap.proj i).comp C
  let g := LinearMap.pi fun i => (obs i).rangeRestrict
  have heq : ker g = ker C := by
    ext x
    rw [mem_ker, mem_ker]
    constructor
    · intro h
      funext i
      exact congrArg Subtype.val (congrFun h i)
    · intro h
      funext i
      exact Subtype.ext (congrFun h i)
  have hr := g.finrank_range_add_finrank_ker
  rw [heq] at hr
  have hb := (range g).finrank_le
  rw [finrank_pi_fintype] at hb
  have ho := H.finrank_range_add_finrank_ker
  have hp := P.finrank_range_add_finrank_ker
  change finrank K (range P) ≤ finrank K (range H) + ∑ i, finrank K (range (obs i))
  omega

#print axioms joint_rank
end
end OverlappingReaders
