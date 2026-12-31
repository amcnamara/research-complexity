import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Real.Basic

/- R and S are the two full nonsingleton residual maps. P selects the
   coordinates of the modified columns. With injective column maps the
   kernel dimensions are the surviving dimensions. -/
namespace PivotLoss
open Module LinearMap

variable {V W H : Type*} [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]
    [AddCommGroup W] [Module ℝ W] [AddCommGroup H] [Module ℝ H]

theorem retained (R S : V →ₗ[ℝ] W) (P : V →ₗ[ℝ] H)
    (same : ∀ x, P x = 0 → S x = R x) :
    ∃ U : Submodule ℝ V, U ≤ ker S ∧
      finrank ℝ U + finrank ℝ (range (P.domRestrict (ker R))) = finrank ℝ (ker R) ∧
      ((∀ x, S x = 0 → P x = 0) → U = ker S) := by
  let f := P.domRestrict (ker R)
  let i := (ker R).subtype.domRestrict (ker f)
  have hi : Function.Injective i := by
    intro x y h
    exact Subtype.ext (Subtype.ext h)
  have sub : range i ≤ ker S := by
    rintro _ ⟨x, rfl⟩
    have hx : P (i x) = 0 := x.property
    change S (i x) = 0
    rw [same _ hx]
    exact x.val.property
  refine ⟨range i, sub, ?_, ?_⟩
  · rw [finrank_range_of_inj hi, add_comm]
    exact f.finrank_range_add_finrank_ker
  · intro detected
    refine le_antisymm sub ?_
    intro x hx
    have hp := detected x hx
    have hr : x ∈ ker R := by
      change R x = 0
      rw [← same _ hp]
      exact hx
    exact ⟨⟨⟨x, hr⟩, hp⟩, rfl⟩

theorem bound [FiniteDimensional ℝ H] (R S : V →ₗ[ℝ] W) (P : V →ₗ[ℝ] H)
    (same : ∀ x, P x = 0 → S x = R x) :
    finrank ℝ (ker R) ≤ finrank ℝ (ker S) + finrank ℝ H := by
  obtain ⟨U, sub, eq, _⟩ := retained R S P same
  rw [← eq]
  exact Nat.add_le_add (Submodule.finrank_mono sub) (Submodule.finrank_le _)

theorem sharp (R S : V →ₗ[ℝ] W) (P : V →ₗ[ℝ] H)
    (same : ∀ x, P x = 0 → S x = R x)
    (detect : ∀ x, S x = 0 → P x = 0)
    (pivot : ∀ h, ∃ x, R x = 0 ∧ P x = h) :
    finrank ℝ (ker S) + finrank ℝ H = finrank ℝ (ker R) := by
  obtain ⟨U, _, eq, e⟩ := retained R S P same
  have surj : Function.Surjective (P.domRestrict (ker R)) := by
    intro h
    obtain ⟨x, hx, hpx⟩ := pivot h
    exact ⟨⟨x, hx⟩, hpx⟩
  rw [e detect, range_eq_top.mpr surj, finrank_top] at eq
  exact eq

#print axioms retained
#print axioms bound
#print axioms sharp
end PivotLoss
