import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! Linear statements for common differences and the two circuit decompositions. -/
namespace Barycentres
open Module

variable {L O X I C : Type*}
  [AddCommGroup L] [Module ℝ L]
  [AddCommGroup C] [Module ℝ C]
  [AddCommGroup X] [Module ℝ X]
  [AddCommGroup I] [Module ℝ I]
  [AddCommGroup O] [Module ℝ O]

/-- Here L is the space after freezing the old rows. Compare the rank
    of the new readings on L and on the hidden directions. -/
theorem projectionLoss [FiniteDimensional ℝ L] (out : L →ₗ[ℝ] O) (fresh : L →ₗ[ℝ] I)
    (one : finrank ℝ (LinearMap.range fresh) ≤
      finrank ℝ (LinearMap.range (fresh.domRestrict (LinearMap.ker out))) + 1) :
    finrank ℝ (LinearMap.range out) ≤
      finrank ℝ (LinearMap.range (out.domRestrict (LinearMap.ker fresh))) + 1 := by
  have h₁ := out.finrank_range_add_finrank_ker
  have h₂ := fresh.finrank_range_add_finrank_ker
  have h₃ := (out.domRestrict (LinearMap.ker fresh)).finrank_range_add_finrank_ker
  have h₄ := (fresh.domRestrict (LinearMap.ker out)).finrank_range_add_finrank_ker
  let e : LinearMap.ker (out.domRestrict (LinearMap.ker fresh)) ≃ₗ[ℝ]
      LinearMap.ker (fresh.domRestrict (LinearMap.ker out)) :=
    { toFun := fun x => ⟨⟨x.1.1, x.2⟩, x.1.2⟩
      invFun := fun y => ⟨⟨y.1.1, y.2⟩, y.1.2⟩
      left_inv := fun _ => rfl
      right_inv := fun _ => rfl
      map_add' := fun _ _ => rfl
      map_smul' := fun _ _ => rfl }
  have h₅ := e.finrank_eq
  omega

/-- On all column combinations, the grouped circuit readings of a
    correction have rank at most that of the actual old slack changes. -/
theorem correctionRank [FiniteDimensional ℝ C] (out : L →ₗ[ℝ] O) (old : L →ₗ[ℝ] X)
    (terms : L →ₗ[ℝ] I) (actual common : C →ₗ[ℝ] L)
    (same : ∀ v, out (actual v) = out (common v))
    (fixed : ∀ v, old (common v) = 0)
    (kills : ∀ u, old u = 0 → out u = 0 → terms u = 0) :
    finrank ℝ (LinearMap.range (terms.comp (actual - common))) ≤
      finrank ℝ (LinearMap.range (old.comp actual)) := by
  have sub : LinearMap.ker (old.comp actual) ≤
      LinearMap.ker (terms.comp (actual - common)) := by
    intro v hv
    change old (actual v) = 0 at hv
    change terms (actual v - common v) = 0
    apply kills
    · rw [map_sub, fixed, hv, sub_zero]
    · rw [map_sub, same, sub_self]
  have h := Submodule.finrank_mono sub
  have h₁ := (old.comp actual).finrank_range_add_finrank_ker
  have h₂ := (terms.comp (actual - common)).finrank_range_add_finrank_ker
  omega

/-- Once a group kills the correction, its nonnegative payment is
    a fixed-table evaluation plus its actual reference slack. -/
theorem groupReading (readout : L →ₗ[ℝ] ℝ) (v w : L)
    (base f : ℝ) (actual : f = base + readout v)
    (grouped : readout (v - w) = 0) : f = base + readout w := by
  rw [map_sub, sub_eq_zero] at grouped
  rw [actual, grouped]

/-- Telescoping (4) from the intersection of any earlier frozen rows. -/
theorem retain (d : ℕ → ℕ) (t : ℕ) (step : ∀ i < t, d i ≤ d (i+1) + 1) :
    d 0 ≤ d t + t := by
  induction t with
  | zero => simp
  | succ t ih =>
    have a := ih fun i h => step i (by omega)
    have z := step t (by omega)
    omega

/-- A price read on the parent differs from the reading on an earlier
    lift of the same output only through the earlier tight coordinates. -/
theorem earlierReadings (out : L →ₗ[ℝ] O) (old : L →ₗ[ℝ] X)
    (price : O →ₗ[ℝ] ℝ) (paid : L →ₗ[ℝ] ℝ)
    (parent : ∀ v, old v = 0 → paid v = price (out v))
    (actual common : C →ₗ[ℝ] L)
    (same : ∀ v, out (actual v) = out (common v))
    (kept : ∀ v, old (actual v) = 0) :
    LinearMap.ker (old.comp common) ≤
      LinearMap.ker (paid.comp (actual - common)) := by
  intro v hv
  change old (common v) = 0 at hv
  change paid (actual v - common v) = 0
  rw [map_sub, parent _ (kept v), parent _ hv, same, sub_self]

/-- A relative bit agrees on a payload and its complement.
    Thus the two word losses of the mixture agree. -/
theorem relativeBit (s t : ℝ) : (1 - (-s) * (-t)) / 2 = (1 - s * t) / 2 := by
  rw [neg_mul_neg]

#print axioms projectionLoss
#print axioms correctionRank
#print axioms groupReading
#print axioms retain
#print axioms earlierReadings
#print axioms relativeBit
end Barycentres
