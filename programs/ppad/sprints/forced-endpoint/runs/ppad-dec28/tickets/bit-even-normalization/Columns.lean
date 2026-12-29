import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Projection
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-! Exterior rank and cancellation, rank.md (13)-(14).
The ambient space is the vector of affine readings with constants removed. -/
namespace Exterior
open Module LinearMap Submodule
variable {F Y : Type*} [Field F] [AddCommGroup Y] [Module F Y] [FiniteDimensional F Y]

/-- The columns available in other windows can be used linearly so that
only the dimension outside their span contributes. Over the binary field
the subtraction is addition. -/
theorem cancel {X Z : Type*} [AddCommGroup X] [Module F X] [AddCommGroup Z] [Module F Z]
    (A : X →ₗ[F] Y) (B : Z →ₗ[F] Y) :
    ∃ T : X →ₗ[F] Z, finrank F (range (A - B.comp T)) ≤
      finrank F (range A) - finrank F (range A ⊓ range B : Submodule F Y) := by
  obtain ⟨W, hW⟩ := Submodule.exists_isCompl (range B)
  let p := (range B).linearProjOfIsCompl W hW
  obtain ⟨s, hs⟩ :=
    B.rangeRestrict.exists_rightInverse_of_surjective B.range_rangeRestrict
  have section_eq (v : range B) : B (s v) = (v : Y) := by
    exact congrArg Subtype.val (LinearMap.congr_fun hs v)
  let T := s.comp (p.comp A)
  let f := LinearMap.id (R := F) (M := Y) - (range B).subtype.comp p
  let g := f.comp (range A).subtype
  have factor : A - B.comp T = g.comp A.rangeRestrict := by
    ext x
    change A x - B (s (p (A x))) = A x - (p (A x) : Y)
    rw [section_eq]
  let L := (range A ⊓ range B : Submodule F Y)
  have left : L ≤ range A := inf_le_left
  let inc := Submodule.inclusion left
  have sub : range inc ≤ ker g := by
    rintro _ ⟨x, rfl⟩
    let y : range B := ⟨x.val, x.property.2⟩
    rw [mem_ker]
    change (y : Y) - (p (y : Y) : Y) = 0
    rw [show p (y : Y) = y from Submodule.linearProjOfIsCompl_apply_left hW y, sub_self]
  have lower : finrank F L ≤ finrank F (ker g) := by
    rw [← finrank_range_of_inj (Submodule.inclusion_injective left)]
    exact finrank_mono sub
  refine ⟨T, ?_⟩
  rw [factor]
  apply le_trans (finrank_mono (range_comp_le_range A.rangeRestrict g))
  change finrank F (range g) ≤ finrank F (range A) - finrank F L
  have h := g.finrank_range_add_finrank_ker
  omega

/-- Other i may be any subspace containing all the other families of columns.
In the application it is their sum. -/
theorem total {I : Type*} (E other : I → Submodule F Y)
    (contains : ∀ i j, j ≠ i → E j ≤ other i) (s : Finset I) :
    (∑ i ∈ s, (finrank F (E i) - finrank F (E i ⊓ other i : Submodule F Y))) ≤
      finrank F (s.sup E : Submodule F Y) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert i s hi ih =>
    have sub : s.sup E ≤ other i := by
      apply Finset.sup_le
      intro j hj
      exact contains i j (by rintro rfl; exact hi hj)
    have h := finrank_mono (inf_le_inf_left (E i) sub)
    have h' := (E i).finrank_sup_add_finrank_inf_eq (s.sup E)
    have h'' : finrank F (E i ⊓ other i : Submodule F Y) ≤ finrank F (E i) :=
      finrank_mono inf_le_left
    rw [Finset.sum_insert hi, Finset.sup_insert]
    omega

#print axioms cancel
#print axioms total
end Exterior
