import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

namespace CommonCorrection
open LinearMap Module

variable {F V W M N : Type*} [Field F]
  [AddCommGroup V] [Module F V] [FiniteDimensional F V]
  [AddCommGroup W] [Module F W] [FiniteDimensional F W]
  [AddCommGroup M] [Module F M]
  [AddCommGroup N] [Module F N]

/-- P is a compression and D the corrected surviving readings. Rank loss
    can be charged just on the target parameter space V. -/
theorem withLoss (A : V →ₗ[F] M) (D : W →ₗ[F] M) (P : M →ₗ[F] N)
    (C : V →ₗ[F] W) (E : V →ₗ[F] M)
    (ha : Function.Injective A) (h : ∀ v, D (C v) + E v = A v) :
    finrank F V ≤ finrank F (range (P.comp A)) +
      finrank F (ker (P.comp D)) + finrank F (range E) := by
  let B := ker (P.comp A)
  let L := E.comp B.subtype
  let f : ker L →ₗ[F] W := (C.comp B.subtype).comp (ker L).subtype
  have he (x : ker L) : D (f x) = A x.val.val := by
    have hx := mem_ker.mp x.property
    change E x.val.val = 0 at hx
    simpa only [hx,add_zero] using h x.val.val
  let g := f.codRestrict (ker (P.comp D)) (by
    intro x
    rw [mem_ker,comp_apply,he]
    exact mem_ker.mp x.val.property)
  have h1 : finrank F (ker L) ≤ finrank F (ker (P.comp D)) := by
    apply finrank_le_finrank_of_injective (f := g)
    intro x y hxy
    apply Subtype.ext
    apply Subtype.ext
    apply ha
    rw [← he,← he]
    exact congrArg D (congrArg Subtype.val hxy)
  have h2 : finrank F (range L) ≤ finrank F (range E) :=
    Submodule.finrank_mono (range_comp_le_range B.subtype E)
  have h3 := L.finrank_range_add_finrank_ker
  have h4 := (P.comp A).finrank_range_add_finrank_ker
  change finrank F (range L) + finrank F (ker L) = finrank F (ker (P.comp A)) at h3
  omega

omit [FiniteDimensional F W] in
/-- If the same target is computed on a list and the new span plus
    that target meets the correction space trivially, its old coefficient
    vector incurs zero correction. No independence assumption is needed. -/
theorem pin (a b : W →ₗ[F] M) (H S X : Submodule F M)
    (h : Disjoint H (S ⊔ X)) (w : W) (ha : a w ∈ X)
    (hb : b w ∈ S) (hh : b w - a w ∈ H) : b w = a w := by
  apply sub_eq_zero.mp
  exact Submodule.disjoint_def.mp h _ hh
    (Submodule.mem_sup.mpr ⟨_,hb,_,X.neg_mem ha,sub_eq_add_neg _ _ |>.symm⟩)

#print axioms withLoss
#print axioms pin
end CommonCorrection
