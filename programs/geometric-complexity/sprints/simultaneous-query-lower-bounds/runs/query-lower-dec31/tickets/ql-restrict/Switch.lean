import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! Two steps of the switched-space obstruction. -/
namespace SwitchedRestrictions
open Module Submodule

variable {V I : Type*} [AddCommGroup V] [Module ℝ V]

/-- A nonzero Fourier factor does not change the annihilator test. -/
private theorem vanish {S : Submodule ℝ V} {φ : Module.Dual ℝ V}
    (hφ : φ ∈ S.dualAnnihilator) {v : V} (key : ∃ w : ℝ, w ≠ 0 ∧ w • v ∈ S) :
    φ v = 0 := by
  obtain ⟨w, hw, hs⟩ := key
  have hz := (S.mem_dualAnnihilator φ).mp hφ _ hs
  rw [map_smul, smul_eq_mul] at hz
  exact (mul_eq_zero.mp hz).resolve_left hw

/-- S consists of the eligible mixed rows. K is the full residual row space.
The branch rows are indexed by the low monomial and output coordinate.
A nonzero multiple of each of the three contrasts must be visible in S.
The last hypothesis is the consequence of the four branch spaces meeting
only on the linear functions. -/
theorem allResidual (S K : Submodule ℝ V) (inc : S ≤ K) (a b c d : I → V)
    (first : ∀ i, ∃ w : ℝ, w ≠ 0 ∧ w • (a i + b i - c i - d i) ∈ S)
    (second : ∀ i, ∃ w : ℝ, w ≠ 0 ∧ w • (a i - b i + c i - d i) ∈ S)
    (both : ∀ i, ∃ w : ℝ, w ≠ 0 ∧ w • (a i - b i - c i + d i) ∈ S)
    (common : ∀ φ : Module.Dual ℝ V,
      (∀ i, φ (a i) = φ (b i) ∧ φ (a i) = φ (c i) ∧ φ (a i) = φ (d i)) →
      φ ∈ K.dualAnnihilator) :
    S = K := by
  apply le_antisymm inc
  apply Subspace.dualAnnihilator_le_dualAnnihilator_iff.mp
  intro φ hφ
  apply common φ
  intro i
  have h₁ := vanish hφ (first i)
  have h₂ := vanish hφ (second i)
  have h₃ := vanish hφ (both i)
  simp only [map_add, map_sub] at h₁ h₂ h₃
  exact ⟨by linarith, by linarith, by linarith⟩

/-- The lifted columns selected for a minor take values in the span of the
active original and pivot columns. Count the whole stacked vector once. -/
theorem activeCount {J : Type*} [Fintype J] (w : J → V) (g : I → V)
    (lift : ∀ i, g i ∈ span ℝ (Set.range w)) [DecidablePred (fun j => w j ≠ 0)] :
    finrank ℝ (span ℝ (Set.range g)) ≤ (Finset.univ.filter (fun j => w j ≠ 0)).card := by
  classical
  let A := Finset.univ.filter (fun j => w j ≠ 0)
  have h : span ℝ (Set.range w) ≤ span ℝ (↑(A.image w) : Set V) := by
    apply span_le.mpr
    rintro _ ⟨j, rfl⟩
    by_cases e : w j = 0
    · rw [e]
      exact zero_mem _
    · exact subset_span (Finset.mem_image.mpr
        ⟨j, Finset.mem_filter.mpr ⟨Finset.mem_univ _, e⟩, rfl⟩)
  have gsub : span ℝ (Set.range g) ≤ span ℝ (↑(A.image w) : Set V) := by
    apply span_le.mpr
    rintro _ ⟨i, rfl⟩
    exact h (lift i)
  have bound : finrank ℝ (span ℝ (↑(A.image w) : Set V)) ≤ (A.image w).card := by
    simpa using (finrank_span_le_card (R := ℝ) (↑(A.image w) : Set V))
  exact (finrank_mono gsub).trans (bound.trans Finset.card_image_le)

/-- Constants after using the expected rank lower bound k/2. -/
theorem payment (q k p : ℝ) (size : 3 * q ≤ 4 * k)
    (charge : k / 2 ≤ 4 * (p + q / 32)) :
    q / 16 ≤ p := by linarith

#print axioms allResidual
#print axioms activeCount
#print axioms payment
end SwitchedRestrictions
