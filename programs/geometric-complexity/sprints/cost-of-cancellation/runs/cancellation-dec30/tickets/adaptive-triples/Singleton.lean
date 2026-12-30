import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace AdaptiveTriples

open Finset

/-- Bad rows each pay the threshold. Account for every good row, including ties. -/
theorem threshold {ι : Type*} (A : Finset ι) (d : ι → ℝ) (τ : ℝ)
    (hd : ∀ i, 0 ≤ d i) :
    τ * (A.card : ℝ) ≤ (∑ i ∈ A, d i) + τ * ((A.filter (fun i => d i ≤ τ)).card : ℝ) := by
  classical
  induction A using Finset.induction_on with
  | empty => simp
  | @insert i A hi ih =>
    have hn : i ∉ A.filter (fun j => d j ≤ τ) := fun hx => hi (mem_filter.mp hx).1
    by_cases h : d i ≤ τ
    · simp only [card_insert_of_not_mem hi, Nat.cast_add, Nat.cast_one, sum_insert hi,
        filter_insert, if_pos h, card_insert_of_not_mem hn]
      linarith only [ih, hd i]
    · simp only [card_insert_of_not_mem hi, Nat.cast_add, Nat.cast_one, sum_insert hi,
        filter_insert, if_neg h]
      linarith only [ih, h]

/-- Columns have law μ. A k is the set of compatible rows at column k.
The numerator of the conditional average is total * δ. -/
theorem commonPointBound {ι κ : Type*} (cols : Finset κ)
    (μ : κ → ℝ) (A : κ → Finset ι) (d : κ → ι → ℝ)
    (τ total δ cap : ℝ) (ht : 0 ≤ τ) (hp : ∀ k, 0 ≤ μ k)
    (hd : ∀ k i, 0 ≤ d k i) (law : ∑ k ∈ cols, μ k = 1)
    (mass : ∑ k ∈ cols, μ k * ((A k).card : ℝ) = total)
    (cost : ∑ k ∈ cols, μ k * (∑ i ∈ A k, d k i) = total * δ)
    (hcap : ∀ k ∈ cols, (((A k).filter (fun i => d k i ≤ τ)).card : ℝ) ≤ cap) :
    (τ - δ) * total ≤ τ * cap := by
  have one : ∀ k ∈ cols, τ * (μ k * ((A k).card : ℝ)) ≤
      μ k * (∑ i ∈ A k, d k i) + μ k * (τ * cap) := by
    intro k hk
    have part := threshold (A k) (d k) τ (hd k)
    have big := mul_le_mul_of_nonneg_left (hcap k hk) ht
    have step := mul_le_mul_of_nonneg_left
      (part.trans (add_le_add_left big _)) (hp k)
    rw [mul_left_comm τ, ← mul_add]
    exact step
  have bound := Finset.sum_le_sum one
  rw [← Finset.mul_sum, mass, Finset.sum_add_distrib, cost,
      ← Finset.sum_mul, law] at bound
  linarith only [bound]

/-- The cut on 2r(g+1) labels yields the squared intersection slack. -/
theorem paddedCut (r g z : ℝ) :
    (r * (g + 1))^2 - (r * (g + z)) * (2 * r * (g + 1) - r * (g + z)) =
      r^2 * (1 - z)^2 := by ring

/-- Pad every row to shift one when its extra support gap is small enough. -/
theorem rowCorrection (r g d e : ℝ) (hr : 0 ≤ r)
    (he : e ≤ (2 * r * (g + 1)) * d) (hs : 2 * (g + 1) * d ≤ r) :
    0 ≤ r^2 - e := by
  linarith only [he, mul_le_mul_of_nonneg_left hs hr]

#print axioms threshold
#print axioms commonPointBound
#print axioms paddedCut
#print axioms rowCorrection

end AdaptiveTriples
