import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Linarith

namespace PrefixIncidence
open Module

/-- V spans rows chosen independent on the diagonal. Off records the remaining
    coordinates on the small supports. Killing off preserves diagonal independence. -/
theorem killSupports {V W Z : Type*} [AddCommGroup V] [Module ℝ V]
    [AddCommGroup W] [Module ℝ W] [AddCommGroup Z] [Module ℝ Z]
    [FiniteDimensional ℝ V] [FiniteDimensional ℝ W]
    (diag : V →ₗ[ℝ] Z) (off : V →ₗ[ℝ] W) (h : Function.Injective diag)
    {m d : ℕ} (large : m + d ≤ finrank ℝ V) (few : finrank ℝ W ≤ d) :
    m ≤ finrank ℝ (LinearMap.ker off) ∧
    Function.Injective (fun v : LinearMap.ker off => diag v.val) ∧
    ∀ v : LinearMap.ker off, off v.val = 0 := by
  refine ⟨?_, ?_, fun v => v.property⟩
  · have e := off.finrank_range_add_finrank_ker
    have le : finrank ℝ (LinearMap.range off) ≤ finrank ℝ W :=
      (LinearMap.range off).finrank_le
    omega
  · intro x y heq
    exact Subtype.ext (h heq)

/-- On an ordered family of row subspaces, evaluate a vanishing sum at
    the last nonzero component's own coordinates. -/
theorem lastSummand {V W : Type*} [AddCommGroup V] [Module ℝ V]
    [AddCommGroup W] [Module ℝ W] (readout : V →ₗ[ℝ] W)
    (earlier last : Submodule ℝ V)
    (prior : ∀ v ∈ earlier, readout v = 0)
    (own : ∀ v ∈ last, readout v = 0 → v = 0) :
    Disjoint earlier last := by
  rw [disjoint_iff]
  exact le_bot_iff.mp fun v hv => own v hv.2 (prior v hv.1)

/-- A strict first difference gives a positive gap at the chosen end. -/
theorem forceCorner (g₀ g₁ : ℝ) (h₀ : 0 ≤ g₀) (h₁ : 0 ≤ g₁) :
    (0 < g₁ - g₀ → 0 < g₁) ∧ (g₁ - g₀ < 0 → 0 < g₀) := by
  constructor <;> intro h <;> linarith

/-- The two values of a nonconstant affine slope on a toggled bit
    cannot both vanish. -/
theorem slope (v d : ℝ) (h : d ≠ 0) : v ≠ 0 ∨ v + d ≠ 0 := by
  by_contra! p
  exact h (by linarith [p.1,p.2])

/-- At least d/2 of the space has incidence at least d/2 if the mean
    incidence is at least d and incidence is at most one. -/
theorem manyHits (d good : ℝ) (nonneg : 0 ≤ d) (hg : 0 ≤ good)
    (hm : d ≤ good + (1-good)*(d/2)) : d / 2 ≤ good := by
  nlinarith [mul_nonneg nonneg hg]

/-- Sampling without replacement among N sets, after i successes. -/
theorem nextHit (N d i : ℝ) (hd : 0 ≤ d) (hi : 0 ≤ i)
    (enough : 4*i ≤ d*N) : d/4*(N-i) ≤ d*N/2-i := by
  nlinarith [mul_nonneg hd hi]

/-- Unit budget on any L visited positions excludes L weights above epsilon. -/
theorem overweight (L e total : ℝ) (many : 1 < L * e)
    (mass : L * e ≤ total) (budget : total ≤ 1) : False := by
  linarith

#print axioms killSupports
#print axioms lastSummand
#print axioms forceCorner
#print axioms slope
#print axioms manyHits
#print axioms nextHit
#print axioms overweight
end PrefixIncidence
