import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.DivisionRing
import Mathlib.Data.Real.Basic

namespace SurvivingInteractions

variable {X Y P C V Z : Type} [AddCommGroup X] [Module ℝ X] [AddCommGroup Y] [Module ℝ Y]
  [AddCommGroup P] [Module ℝ P] [AddCommGroup C] [Module ℝ C]
  [AddCommGroup V] [Module ℝ V] [AddCommGroup Z] [Module ℝ Z]

/-- The specified weight columns recover the coefficients of any local
row in the pivot image, even though its full weight image is unavailable. -/
theorem pivotRecovery (W : X →ₗ[ℝ] Y) (B : P →ₗ[ℝ] X)
    (observe : Y →ₗ[ℝ] C) (decode : C →ₗ[ℝ] P)
    (inv : ∀ p, decode (observe (W (B p))) = p)
    (x : X) (span : ∃ p, W x = W (B p)) :
    W (x - B (decode (observe (W x)))) = 0 := by
  obtain ⟨p,h⟩ := span
  rw [map_sub, h, inv p, sub_self]

/-- Loss under local correction is bounded by the joint rank of
the error restricted to the weight space and its projected rows. -/
theorem projectedLoss [FiniteDimensional ℝ V]
    (W : X →ₗ[ℝ] Y) (J : X →ₗ[ℝ] Z) (S E : V →ₗ[ℝ] X)
    (T : Y →ₗ[ℝ] X) (tied : ∀ v, W (S v) = 0)
    (indep : Function.Injective (J.comp S)) :
    Module.finrank ℝ V ≤
      Module.finrank ℝ (LinearMap.range (J.comp ((S-E)-T.comp (W.comp (S-E))))) +
      Module.finrank ℝ (LinearMap.range ((W.comp E).prod (J.comp E))) := by
  let h := (W.comp E).prod (J.comp E)
  let f := J.comp ((S-E)-T.comp (W.comp (S-E)))
  have eq (x : LinearMap.ker h) : f x.val = (J.comp S) x.val := by
    have both := LinearMap.mem_ker.mp x.property
    have a : W (E x.val) = 0 := congrArg Prod.fst both
    have b : J (E x.val) = 0 := congrArg Prod.snd both
    simp [f,map_sub,tied,a,b]
  let g : LinearMap.ker h →ₗ[ℝ] LinearMap.range f :=
    f.rangeRestrict.comp (LinearMap.ker h).subtype
  have inj : Function.Injective g := by
    intro x y e
    apply Subtype.ext
    apply indep
    rw [← eq x, ← eq y]
    exact congrArg Subtype.val e
  have le := LinearMap.finrank_le_finrank_of_injective inj
  rw [← h.finrank_range_add_finrank_ker, add_comm]
  exact Nat.add_le_add_right le _

#print axioms pivotRecovery
#print axioms projectedLoss
end SurvivingInteractions
