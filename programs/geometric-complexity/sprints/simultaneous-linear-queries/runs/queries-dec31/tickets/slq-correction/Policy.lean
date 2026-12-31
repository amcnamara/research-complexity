import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

namespace CommonCorrection
open LinearMap Module
variable {F M V W : Type*} [Field F] [AddCommGroup M] [Module F M]
  [AddCommGroup V] [Module F V] [AddCommGroup W] [Module F W]

/-- An old output in the true span lies on the changed graph exactly
    when its error vanishes. This test allows new coefficients. -/
theorem graphLoss (H S : Submodule F M) (h : Disjoint H S)
    (E : M →ₗ[F] M) (he : range E ≤ H) (x : M) (hx : x ∈ S) :
    (∃ y ∈ S, y + E y = x) ↔ E x = 0 := by
  constructor
  · rintro ⟨y,hy,hxy⟩
    have hz : E y = 0 := by
      apply Submodule.disjoint_def.mp h _ (he ⟨y,rfl⟩)
      have eq : E y = x - y := by rw [← hxy, add_sub_cancel_left]
      rw [eq]
      exact S.sub_mem hx hy
    rw [hz, add_zero] at hxy
    rw [← hxy,hz]
  · intro he'
    exact ⟨x,hx,by rw [he',add_zero]⟩

/-- Compression kills the old terms of the surviving labels but
    is injective on their added components. -/
theorem survives (D E : V →ₗ[F] M) (P : M →ₗ[F] W)
    (hd : ∀ v, P (D v) = 0) (he : Function.Injective (P.comp E)) :
    Function.Injective (P.comp (D + E)) := by
  intro x y h
  apply he
  simpa only [comp_apply,add_apply,map_add,hd,zero_add] using h

#print axioms graphLoss
#print axioms survives
end CommonCorrection
