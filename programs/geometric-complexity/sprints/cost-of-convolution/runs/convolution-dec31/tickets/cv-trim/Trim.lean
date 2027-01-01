import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Module

/-! Local certificates for the obstruction in trim.md and the surviving row in labels.md.
The test types in the rank calculation already denote the retained subfamily. -/
namespace Trim
open Module Submodule Finset

section Columns
variable {V : Type*} [AddCommGroup V] [Module ℝ V]

/-- Equation (3), after normalizing the sign of the price on the interval. -/
theorem tangent (u : V →ₗ[ℝ] ℝ) (x c v : V) (σ δ : ℝ)
    (gap : u c - u x = σ * δ * u v) :
    u (x - c + (σ * δ) • v) = 0 := by
  rw [map_add, map_sub, map_smul, smul_eq_mul]
  linarith

/-- The displacement h is in the old facet relative to c by (4). -/
theorem intervalColumn (x q c v h : V) (a L σ δ : ℝ)
    (scaled : (1 + a) • h = x - c + (σ * δ) • v) :
    (1 + a) • (q + c + h) + (σ * (L - δ)) • v =
       x + ((1 + a) • q + a • c + (σ * L) • v) := by
  rw [smul_add, scaled]
  module

theorem signs (L δ σ : ℝ) (lo : 0 ≤ δ) (hi : δ < 2 * L) (side : σ = 1 ∨ σ = -1) :
    -L ≤ σ * (L - δ) ∧ σ * (L - δ) ≤ L ∧
      L - σ * (σ * (L - δ)) = δ ∧ 0 < L + σ * (σ * (L - δ)) := by
  rcases side with rfl | rfl <;> constructor
  all_goals first | linarith | (refine ⟨?_, ?_, ?_⟩ <;> linarith)

/-- The no-new-positive-inequality calculation uses the old facet center r,
    interior anchor p and tangential displacement h. -/
theorem unchangedColumn (x q r p h : V) (a β : ℝ)
    (scaled : (1 + a - β) • h = x + q - r - β • (p - r)) :
    (1 + a - β) • (r + h) + β • p = x + (q + a • r) := by
  rw [smul_add, scaled]
  module

end Columns

/-- Every active old row is zero at the old contact. -/
theorem activeZero {I : Type*} [Fintype I] (w s : I → ℝ)
    (hw : ∀ i, 0 ≤ w i) (hs : ∀ i, 0 ≤ s i)
    (zero : ∑ i, w i * s i = 0) (i : I) (hi : 0 < w i) : s i = 0 := by
  have h : w i * s i ≤ ∑ j, w j * s j :=
    single_le_sum (f := fun j => w j * s j)
      (fun j _ => mul_nonneg (hw j) (hs j)) (mem_univ i)
  exact le_antisymm (nonpos_of_mul_nonpos_right (zero ▸ h) hi) (hs i)

noncomputable section
variable {X E I : Type*}

/-- Evaluations on the full list of mixed differences for the retained columns. -/
def corners (s : X → E → ℝ) (a : X × X × E × E) : ℝ :=
  s a.1 a.2.2.1 - s a.2.1 a.2.2.1 - s a.1 a.2.2.2 + s a.2.1 a.2.2.2

/-- Scope J can be any subset of the physical indices, including the empty set.
    In the interval case use weights zero on the inherited rows. -/
theorem trimmedRank (s : I → X → E → ℝ) (J : Set I)
    (d : X → E → ℝ) (w : I → ℝ)
    (own : ∀ i ∈ J, ∀ x f, s i x f = w i * d x f) :
    finrank ℝ (span ℝ ((fun i => corners (s i)) '' J)) ≤ 1 := by
  classical
  have hin : span ℝ ((fun i => corners (s i)) '' J) ≤ span ℝ {corners d} := by
    apply span_le.mpr
    rintro _ ⟨i, hi, rfl⟩
    apply mem_span_singleton.mpr
    refine ⟨w i, ?_⟩
    funext a
    simp only [Pi.smul_apply, smul_eq_mul, corners, own i hi, mul_sub, mul_add]
  refine (Submodule.finrank_mono hin).trans ?_
  simpa using (finrank_span_le_card (R := ℝ) ({corners d} : Set _))

/-- If a jointly active row has no mixed variation after trimming, zeros in
    its own columns force identical profiles on the retained columns. -/
theorem sameProfile (s : X → E → ℝ) (nonneg : ∀ x f, 0 ≤ s x f)
    (zeros : ∀ f, ∃ x, s x f = 0) (flat : corners s = 0) (x : X) (f g : E) :
    s x f = s x g := by
  obtain ⟨y, hy⟩ := zeros f
  obtain ⟨z, hz⟩ := zeros g
  have h₁ := congrFun flat (x, y, f, g)
  have h₂ := congrFun flat (x, z, f, g)
  simp only [corners, Pi.zero_apply] at h₁ h₂
  linarith only [h₁, h₂, hy, hz, nonneg y g, nonneg z f]

end
end Trim

#print axioms Trim.tangent
#print axioms Trim.intervalColumn
#print axioms Trim.signs
#print axioms Trim.unchangedColumn
#print axioms Trim.activeZero
#print axioms Trim.trimmedRank
#print axioms Trim.sameProfile
