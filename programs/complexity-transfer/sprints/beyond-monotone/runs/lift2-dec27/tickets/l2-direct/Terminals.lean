import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Basis.VectorSpace

/-!
The two uses of duality in simultaneous.md. For a product V of local spaces,
f lists edge discrepancies and, on a fragment, the cut coordinates.
A terminal form factors through f exactly when it is available in the dual:
the multipliers are shared internal labels and free external labels.
The interpretations of f and g, including support and placement, are by hand.
-/
namespace Direct.Terminals
open LinearMap Module

variable {K V E T : Type} [Field K] [AddCommGroup V] [Module K V]
    [AddCommGroup E] [Module K E] [AddCommGroup T] [Module K T]

theorem factors (f : V →ₗ[K] E) (a : V →ₗ[K] K) :
    (∃ y : E →ₗ[K] K, y.comp f = a) ↔ ker f ≤ ker a := by
  constructor
  · rintro ⟨y, rfl⟩
    exact ker_le_ker_comp f y
  · intro h
    let p := ((ker f).liftQ a h).comp f.quotKerEquivRange.symm.toLinearMap
    obtain ⟨y, hy⟩ := p.exists_extend
    refine ⟨y, ?_⟩
    ext x
    let z : range f := ⟨f x, mem_range_self f x⟩
    change (y.comp (range f).subtype) z = a x
    rw [hy]
    change (ker f).liftQ a h (f.quotKerEquivRange.symm ⟨f x, _⟩) = a x
    rw [quotKerEquivRange_symm_apply_image]
    rfl

theorem free_on_fragment (f : V →ₗ[K] E) (g : V →ₗ[K] T)
    (small : ker f ≤ ker g) (b : T →ₗ[K] K) :
    ∃ y : E →ₗ[K] K, y.comp f = b.comp g :=
  (factors f _).mpr (small.trans (ker_le_ker_comp g b))

/-- Signed pairing. Over the binary field subtraction equals addition. -/
theorem diagonal (f : V →ₗ[K] E) (z t : V →ₗ[K] T)
    (same : ∀ x ∈ ker f, z x = t x)
    (onto : ∀ u : T, ∃ x ∈ ker f, z x = u)
    (p q : T →ₗ[K] K) :
    (∃ y : E →ₗ[K] K, y.comp f = p.comp z - q.comp t) ↔ p = q := by
  rw [factors]
  constructor
  · intro h
    ext u
    obtain ⟨x, hx, hxu⟩ := onto u
    have e := mem_ker.mp (h hx)
    rw [sub_apply, comp_apply, comp_apply, ← same x hx, hxu, sub_eq_zero] at e
    exact e
  · rintro rfl x hx
    apply mem_ker.mpr
    rw [sub_apply, comp_apply, comp_apply, same x hx, sub_self]

/-- Translate a nonempty affine space by a solution with all controlled
coordinates zero. F is the boundary projection on its direction space.
G lists precisely the control coordinates being closed. -/
theorem exact_drop [FiniteDimensional K V]
    (F : V →ₗ[K] E) (G : V →ₗ[K] T)
    (determined : ker F ≤ ker G) (onto : Function.Surjective G) :
    finrank K ((ker G).map F) + finrank K T = finrank K (range F) := by
  have a := F.finrank_range_add_finrank_ker
  have b := G.finrank_range_add_finrank_ker
  have c := (F.domRestrict (ker G)).finrank_range_add_finrank_ker
  rw [range_eq_top.mpr onto, finrank_top] at b
  rw [range_domRestrict, ker_domRestrict,
      (Submodule.comapSubtypeEquivOfLe determined).finrank_eq] at c
  omega

#print axioms factors
#print axioms free_on_fragment
#print axioms diagonal
#print axioms exact_drop
end Direct.Terminals
