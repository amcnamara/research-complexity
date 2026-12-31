import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Scalar checks for the adaptive row restriction. -/
namespace ActivePayments
open Finset
variable {ι : Type}

/-- Discarding a row for either of the two reasons consumes a unit of
allowance or part of its actual uncovered payment. -/
theorem discard (p c e : ℝ) (cn : c ≤ p)
    (bad : e*p < 1 ∨ c < (1-e)*p) :
    e*p ≤ 1 + (p-c) := by
  rcases bad with h | h <;> linarith

/-- Uncovered probes have at least half of their payment on discarded rows. -/
theorem missed (s : Finset ι) (pay : ι → ℝ) (u lost : ℝ)
    (cap : (s.card : ℝ) * u ≤ 1/2)
    (small : ∀ i ∈ s, pay i ≤ u)
    (whole : 1 = lost + ∑ i ∈ s, pay i) :
    1 ≤ 2 * lost := by
  have h : (∑ i ∈ s, pay i) ≤ ∑ _i ∈ s, u := sum_le_sum small
  rw [sum_const, nsmul_eq_mul] at h
  linarith

/-- The chosen suffix minimizes the number missed, across all payload steps. -/
theorem suffix (s : Finset ι) (w v : ι → ℝ) (best : ℝ)
    (wn : ∀ i ∈ s, 0 ≤ w i) (unit : ∑ i ∈ s, w i = 1)
    (pick : ∀ i ∈ s, best ≤ v i) :
    best ≤ ∑ i ∈ s, w i * v i := by
  have h : (∑ i ∈ s, w i * best) ≤ ∑ i ∈ s, w i * v i :=
    sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (pick i hi) (wn i hi)
  rw [← sum_mul, unit, one_mul] at h
  exact h

/-- Budget for the residual ranks, all disclosure and the missing pivots,
in units of the total number of mask bits. -/
theorem entropySlack (a b c d δ : ℝ)
    (split : a ≤ δ/4) (bases : b ≤ δ/8)
    (missing : c ≤ δ/16) (rest : d ≤ δ/16) :
    a+b+c+d ≤ δ/2 := by linarith

/-- Additional cumulative multipliers are positive at the terminal price. -/
theorem containsPayer {x add scale : ℝ} (xpos : 0 < x)
    (an : 0 ≤ add) (sp : 0 < scale) :
    0 < add + scale*x := add_pos_of_nonneg_of_pos an (mul_pos sp xpos)

#print axioms discard
#print axioms missed
#print axioms suffix
#print axioms entropySlack
#print axioms containsPayer
end ActivePayments
