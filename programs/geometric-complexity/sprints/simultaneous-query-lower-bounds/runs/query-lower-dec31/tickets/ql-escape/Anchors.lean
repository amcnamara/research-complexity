import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Real.Basic

/-!
On either endpoint of a bipartite edge the signed contribution from the
incorrect labels is the same map T. Each endpoint's correct labels span
the image of a different scalar translate of T.
-/
namespace QueryAnchors
open Module LinearMap Submodule

variable {E : Type*} [AddCommGroup E] [Module ℝ E] [FiniteDimensional ℝ E]

def shift (T : E →ₗ[ℝ] E) (a : ℝ) : E →ₗ[ℝ] E :=
  a • LinearMap.id - T

omit [FiniteDimensional ℝ E] in
theorem ker_shift (T : E →ₗ[ℝ] E) {a : ℝ} (ha : a ≠ 0) :
    ker (shift T a) ≤ range T := by
  intro x hx
  have he : a • x = T x := sub_eq_zero.mp (mem_ker.mp hx)
  exact ⟨a⁻¹ • x, by rw [map_smul, ← he, inv_smul_smul₀ ha]⟩

theorem two_shifts (T : E →ₗ[ℝ] E) {a b : ℝ} (ha : a ≠ 0)
    (hb : b ≠ 0) (hab : a ≠ b) :
    2 * finrank ℝ E ≤ finrank ℝ (range T) +
      finrank ℝ (range (shift T a)) + finrank ℝ (range (shift T b)) := by
  have hz : ker (shift T a) ⊓ ker (shift T b) = ⊥ := by
    apply eq_bot_iff.mpr
    intro x hx
    have h₁ : a • x = T x := sub_eq_zero.mp (mem_ker.mp hx.1)
    have h₂ : b • x = T x := sub_eq_zero.mp (mem_ker.mp hx.2)
    have h : (a - b) • x = 0 := by rw [sub_smul, h₁, h₂, sub_self]
    exact (smul_eq_zero.mp h).resolve_left (sub_ne_zero.mpr hab)
  have hsum := Submodule.finrank_sup_add_finrank_inf_eq
    (ker (shift T a)) (ker (shift T b))
  rw [hz, finrank_bot] at hsum
  have hle := Submodule.finrank_mono (sup_le (ker_shift T ha) (ker_shift T hb))
  have hx := finrank_range_add_finrank_ker (shift T a)
  have hy := finrank_range_add_finrank_ker (shift T b)
  omega

/-- U and V are spans of wrong labels, with joint rank from general position.
Below three output dimensions the wrong contribution vanishes and fewer
than one output dimension of wrong labels can occur. -/
theorem threshold (T : E →ₗ[ℝ] E) {a b : ℝ}
    (ha : a ≠ 0) (hb : b ≠ 0) (hab : a ≠ b)
    (U V : Submodule ℝ E) (hT : range T ≤ U ⊓ V)
    (w₁ w₂ g₁ g₂ : ℕ)
    (h₁ : finrank ℝ U ≤ w₁) (h₂ : finrank ℝ V ≤ w₂)
    (spark : min (finrank ℝ E) (w₁ + w₂) ≤ finrank ℝ (U ⊔ V : Submodule ℝ E))
    (r₁ : finrank ℝ (range (shift T a)) ≤ g₁)
    (r₂ : finrank ℝ (range (shift T b)) ≤ g₂)
    (few : w₁ + w₂ + g₁ + g₂ < 3 * finrank ℝ E) :
    T = 0 ∧ w₁ + w₂ < finrank ℝ E := by
  have hm := Submodule.finrank_mono hT
  have hs := U.finrank_sup_add_finrank_inf_eq V
  have ht := two_shifts T ha hb hab
  have hz : finrank ℝ (range T) = 0 := by omega
  exact ⟨range_eq_bot.mp (Submodule.finrank_eq_zero.mp hz), by omega⟩

#print axioms ker_shift
#print axioms two_shifts
#print axioms threshold
end QueryAnchors
