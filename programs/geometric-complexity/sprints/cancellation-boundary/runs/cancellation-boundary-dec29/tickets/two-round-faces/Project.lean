import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace TwoReadings
open Module Finset

variable {ι V E : Type*} [Fintype ι] [AddCommGroup V] [Module ℝ V]
    [AddCommGroup E] [Module ℝ E] [FiniteDimensional ℝ E]

/-- The projections of a common kernel separate points. No variation
    supported on just one coordinate is assumed to exist. -/
theorem projection (p : ι → V →ₗ[ℝ] E)
    (sep : ∀ x y, (∀ i, p i x = p i y) → x = y)
    (q : ℕ) (large : Fintype.card ι * q < finrank ℝ V) :
    ∃ i, q < finrank ℝ (LinearMap.range (p i)) := by
  let f : V →ₗ[ℝ] (∀ i, LinearMap.range (p i)) :=
    LinearMap.pi fun i => (p i).rangeRestrict
  have inj : Function.Injective f := by
    intro x y h
    apply sep
    intro i
    exact congrArg Subtype.val (congrFun h i)
  have bound := LinearMap.finrank_le_finrank_of_injective inj
  rw [Module.finrank_pi_fintype] at bound
  by_contra! small
  apply (not_le_of_gt large)
  exact bound.trans (by simpa using sum_le_sum (s := univ) (fun i _ => small i))

/-- Discarding designated score coordinates loses at most their count. -/
theorem discard [FiniteDimensional ℝ V] {r b : ℕ} (p : V →ₗ[ℝ] E)
    (cap : finrank ℝ E ≤ b) (large : r + b ≤ finrank ℝ V) :
    r ≤ finrank ℝ (LinearMap.ker p) := by
  have rank := p.finrank_range_add_finrank_ker
  have bound := (LinearMap.range p).finrank_le
  omega

/-- Rank accounting in the two-batch protocol. The second batch may
    choose the block projections using the first answers. -/
theorem deficit (D N A J j T S q Δ h₁ h₂ k : ℕ)
    (size : N ≤ D) (shrink : S ≤ T) (blocks : j ≤ J)
    (budget : h₁ + h₂ + Δ ≤ D)
    (packed : N ≤ h₁ + A + j*T)
    (residual : j*S ≤ h₂ + k)
    (gap : D - N + A + J * (T - S + q) ≤ Δ) :
    j*q ≤ k := by
  have charge := Nat.mul_le_mul_right (T - S + q) blocks
  rw [Nat.mul_add, Nat.mul_sub] at charge
  have below := Nat.mul_le_mul_left j shrink
  omega

#print axioms projection
#print axioms discard
#print axioms deficit
end TwoReadings
