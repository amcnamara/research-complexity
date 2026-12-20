import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace UniversalRequest
open Finset

/-- Summing the probability of a fixed number k of hidden positions
over possible prefix lengths, using the crossing of k+1. -/
theorem crossing (n : ℕ) (mass tail : ℕ → ℝ) (p : ℝ)
    (step : ∀ m, tail (m+1)-tail m = p*mass m) (start : 0 ≤ tail 0)
    (finish : tail n ≤ 1) :
    p*(∑ m ∈ range n, mass m) ≤ 1 := by
  rw [mul_sum]
  simp_rw [← step, sum_range_sub]
  linarith

/-- Transfer the reverse budget across sources with different correlations.
    B is the initial information, gap k the information gained from peers,
    mass i k is the chance k positions remain hidden at rank i. -/
theorem transfer {I K : Type} [Fintype I] [Fintype K]
    (gap : K → ℝ) (mass : I → K → ℝ) (B M R p : ℝ)
    (hp : 0 ≤ p) (hg : ∀ k, 0 ≤ gap k)
    (weight : ∀ k, p * (∑ i, mass i k) ≤ 1)
    (mixed : M-B ≤ ∑ i, ∑ k, mass i k * gap k)
    (budget : ∑ k, gap k ≤ R-B) :
    p*M+(1-p)*B ≤ R := by
  have key : p*(M-B) ≤ R-B := by
    calc
      _ ≤ p * ∑ i, ∑ k, mass i k * gap k :=
        mul_le_mul_of_nonneg_left mixed hp
      _ = ∑ k, (p*(∑ i, mass i k)) * gap k := by
        rw [Finset.sum_comm, mul_sum]
        simp_rw [mul_assoc, Finset.sum_mul]
      _ ≤ ∑ k, gap k := Finset.sum_le_sum fun k _ => by
        simpa only [one_mul] using mul_le_mul_of_nonneg_right (weight k) (hg k)
      _ ≤ _ := budget
  linarith

/-- Difference of the two short-type frequencies when the false
    activation d is interior. -/
theorem difference (a g d : ℝ) (ha : 0 ≤ a) (hg : g ≤ 1)
    (eq : g*d = 3/50 + a/5) (hd : 0 < d) :
    (d ≤ 1/5 → 3/50/d ≤ g-a) ∧ (1/5 ≤ d → 5*(13/50-d) ≤ g-a) := by
  constructor
  · intro h
    rw [div_le_iff₀ hd]
    nlinarith [mul_nonneg ha (sub_nonneg.mpr h)]
  · intro h
    nlinarith [mul_nonneg (sub_nonneg.mpr hg) (sub_nonneg.mpr h)]

theorem gap (B M R : ℝ)
    (x : 5309/10000 ≤ B) (y : 7089/10000 ≤ M)
    (bound : (501/1000)*M+(499/1000)*B ≤ R) :
    619/1000 < R := by linarith

#print axioms crossing
#print axioms transfer
#print axioms difference
#print axioms gap
end UniversalRequest
