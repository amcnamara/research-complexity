import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace MixtureRelations
open Module

section
variable {𝕜 E F : Type*} [Field 𝕜] [AddCommGroup E] [Module 𝕜 E]
  [AddCommGroup F] [Module 𝕜 F] [FiniteDimensional 𝕜 E]

theorem intersect_cost {A B : Submodule 𝕜 E} (h : A ≤ B) (V : Submodule 𝕜 E) :
    finrank 𝕜 A + finrank 𝕜 (B ⊓ V : Submodule 𝕜 E) ≤
      finrank 𝕜 (A ⊓ V : Submodule 𝕜 E) + finrank 𝕜 B := by
  have h₀ := Submodule.finrank_mono (show A ⊔ V ≤ B ⊔ V from sup_le_sup_right h V)
  have h₁ := Submodule.finrank_sup_add_finrank_inf_eq A V
  have h₂ := Submodule.finrank_sup_add_finrank_inf_eq B V
  omega

/-- The error from the projections on two different graphs suffices
    for their whole intersection, including all repeated coordinates. -/
theorem two_errors (A B U V : Submodule 𝕜 E) (a b : ℕ)
    (h : finrank 𝕜 A ≤ finrank 𝕜 (A ⊓ U : Submodule 𝕜 E) + a)
    (g : finrank 𝕜 B ≤ finrank 𝕜 (B ⊓ V : Submodule 𝕜 E) + b) :
    finrank 𝕜 (A ⊓ B : Submodule 𝕜 E) ≤
      finrank 𝕜 (U ⊓ V : Submodule 𝕜 E) + a + b := by
  have h₁ := intersect_cost (show A ⊓ B ≤ A from inf_le_left) U
  have h₂ := intersect_cost (show (A ⊓ B) ⊓ U ≤ B from inf_le_left.trans inf_le_right) V
  have h₃ := Submodule.finrank_mono
    (show ((A ⊓ B) ⊓ U) ⊓ V ≤ U ⊓ V from inf_le_inf_right V inf_le_right)
  omega

/-- A linear image can lose at most the cost paid before projection. -/
theorem pass {A B : Submodule 𝕜 E} (h : A ≤ B) (f : E →ₗ[𝕜] F) :
    finrank 𝕜 (B.map f) + finrank 𝕜 A ≤ finrank 𝕜 (A.map f) + finrank 𝕜 B := by
  have eq (U : Submodule 𝕜 E) :
      finrank 𝕜 (U.map f) + finrank 𝕜 (U ⊓ LinearMap.ker f : Submodule 𝕜 E) =
        finrank 𝕜 U := by
    have h₀ := (f.domRestrict U).finrank_range_add_finrank_ker
    have e : (LinearMap.ker (f.domRestrict U)).map U.subtype =
        (U ⊓ LinearMap.ker f : Submodule 𝕜 E) := by
      ext x
      constructor
      · rintro ⟨y,hy,rfl⟩
        exact ⟨y.property, hy⟩
      · rintro ⟨hx,hk⟩
        exact ⟨⟨x,hx⟩, hk, rfl⟩
    rw [LinearMap.range_domRestrict, ← Submodule.finrank_map_subtype_eq U, e] at h₀
    exact h₀
  have h₀ := Submodule.finrank_mono (inf_le_inf_right (LinearMap.ker f) h)
  have h₁ := eq A
  have h₂ := eq B
  omega

omit [FiniteDimensional 𝕜 E] in
/-- A relation comes from the difference between two lifts of one
    normal. Its restriction sees the entire discrepancy at unused indices. -/
theorem discrepancy {G H : Type*} [AddCommGroup G] [Module 𝕜 G]
    [AddCommGroup H] [Module 𝕜 H] (b z : E →ₗ[𝕜] F) (p : F →ₗ[𝕜] G) (r : F →ₗ[𝕜] H)
    (hb : p.comp b = p.comp z) (hz : r.comp z = 0) :
    LinearMap.range (b - z) ≤ LinearMap.ker p ∧
    (LinearMap.range (b - z)).map r = LinearMap.range (r.comp b) := by
  constructor
  · rintro _ ⟨x,rfl⟩
    have h : p (b x) = p (z x) := DFunLike.congr_fun hb x
    simp [h]
  · rw [← LinearMap.range_comp, LinearMap.comp_sub, hz, sub_zero]
end

theorem mean_bound (d p h n u r : ℝ)
    (hd : 0 < d) (hp : d/2 ≤ p) (hp' : p ≤ d)
    (hh : 0 < h) (hn : 0 < n)
    (hdiag : 16*h ≤ n*d) (hcross : 16*h*u ≤ d^2)
    (test : n*p^2 ≤ h*(p+n*(2*r+u))) :
    d^2 ≤ 16*h*r := by
  apply le_of_mul_le_mul_left _ hn
  nlinarith [mul_nonneg hn.le (mul_nonneg (sub_nonneg.mpr hp) (show 0 ≤ p+d/2 by linarith)),
    mul_le_mul_of_nonneg_left hp' hh.le, mul_le_mul_of_nonneg_right hdiag hd.le,
    mul_le_mul_of_nonneg_left hcross hn.le]

#print axioms intersect_cost
#print axioms two_errors
#print axioms pass
#print axioms discrepancy
#print axioms mean_bound
end MixtureRelations
