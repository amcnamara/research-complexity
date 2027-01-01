import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixtureOscillation
open Finset

/-- At a collision of mixed bits, every putative cross-hit violates
one of the two diagonal zero conditions. -/
theorem mixed {I : Type*} (a b c d takeRow : I → Prop)
    (ha : ∀ i, ¬ (a i ∧ c i)) (hb : ∀ i, ¬ (b i ∧ d i))
    (hr : ∀ i, takeRow i → (a i ↔ b i))
    (hc : ∀ i, ¬ takeRow i → (c i ↔ d i)) :
    ∀ i, ¬ (a i ∧ d i) := by
  intro i h
  by_cases t : takeRow i
  · exact hb i ⟨(hr i t).mp h.1, h.2⟩
  · exact ha i ⟨h.1, (hc i t).mpr h.2⟩

/-- For an additive-error table, two set bits would overspend the diagonal. -/
theorem diagonal (a b r s ε : ℝ)
    (hr : 0 ≤ r) (hs : 0 ≤ s) (ha : r ≤ a) (hb : s ≤ b)
    (hbudget : a*b ≤ ε) (hsep : ε < r*s) : False := by
  exact (not_lt.mpr ((mul_le_mul ha hb hs (hr.trans ha)).trans hbudget)) hsep

/-- For a large normalized contribution both threshold bits must be set. -/
theorem cross (a b r s m : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (ha' : a ≤ m) (hb' : b ≤ 1)
    (he : m*s = r) (h : r < a*b) : r < a ∧ s < b := by
  constructor
  · exact lt_of_lt_of_le h (by simpa using mul_le_mul_of_nonneg_left hb' ha)
  · by_contra! hle
    have h' := mul_le_mul ha' hle hb (ha.trans ha')
    linarith

/-- Summing the uniform single-factor upper bound cannot pay a cross-gap. -/
theorem many {I : Type*} (S : Finset I) (u : I → ℝ) (r : ℝ)
    (h : S.card*r < ∑ i ∈ S, u i) :
    ∃ i ∈ S, r < u i := by
  by_contra! hall
  have hh := sum_le_sum hall
  simp only [sum_const, nsmul_eq_mul] at hh
  exact (not_le.mpr h) hh

/-- Sum the coordinate chain-rule inequalities in the entropy argument. -/
theorem tensor {I : Type*} (S : Finset I) (x y z : I → ℝ)
    (H : ℝ) (h : H = (∑ i ∈ S, x i) - ∑ i ∈ S, y i)
    (h' : ∀ i ∈ S, x i - y i ≤ z i) :
    H ≤ ∑ i ∈ S, z i := by
  rw [h, ← sum_sub_distrib]
  exact sum_le_sum h'

/-- Fast factors after the two independent cost contributions. -/
theorem twoSided (H t q p B : ℝ) (hp : 0 < p) (h₁ : H ≤ q+p*B)
    (h₂ : B ≤ t) (h₃ : 2*p*t ≤ H) : H ≤ 2*q := by
  linarith [mul_le_mul_of_nonneg_left h₂ hp.le]

#print axioms mixed
#print axioms diagonal
#print axioms cross
#print axioms many
#print axioms tensor
#print axioms twoSided
end MixtureOscillation
