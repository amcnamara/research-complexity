import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SparseGroups
open Finset

/-- Comparing one binomial ratio to one after clearing denominators. -/
theorem layer {q m t j : ℝ} (h : m < q) :
    (m-j)*(q-t) ≤ (q-j)*(m-t) ↔ t ≤ j := by
  constructor
  · intro hl
    by_contra! hh
    nlinarith [mul_pos (sub_pos.mpr h) (sub_pos.mpr hh)]
  · intro hj
    nlinarith [mul_nonneg (sub_nonneg.mpr (le_of_lt h)) (sub_nonneg.mpr hj)]

/-- Centered projections cost a factor one half on each side. -/
theorem group {a b x y u : ℝ} (ha : 0 ≤ a) (ha' : a ≤ 1)
    (hx : 0 ≤ x) (hy : 0 ≤ y) (hu : 0 ≤ u) (hu' : u ≤ 1/8)
    (hb : b ≤ u+u^2) :
    x^2+y^2/4+b*(a*x^2+x*y+y^2/4) ≤ (1+u*a+8*u^2)*(x^2+y^2) := by
  have h₁ := mul_le_mul_of_nonneg_right hb (mul_nonneg ha (sq_nonneg x))
  have h₂ := mul_le_mul_of_nonneg_right (show b ≤ 2*u by nlinarith)
    (mul_nonneg hx hy)
  have h₃ := mul_le_mul_of_nonneg_right (show b ≤ 1 by nlinarith) (sq_nonneg y)
  have h₄ := mul_le_mul_of_nonneg_right ha' (sq_nonneg (u*x))
  have h₅ := mul_nonneg (mul_nonneg hu ha) (sq_nonneg y)
  linarith only [h₁,h₂,h₃,h₄,h₅,sq_nonneg (2*u*x-y/2),
    sq_nonneg (u*x),sq_nonneg (u*y),sq_nonneg y]

/-- Cost of the sparse degree allowance in the exponential moment estimate. -/
theorem cutoff {r d m t : ℝ} (hr : 0 < r)
    (hd : d ≤ r/10^6) (ht : m*t^2 = r) :
    2*d - m*t^2/(256*8) + 8*m*t^2/(256^2) < -r/10^4 := by linarith

theorem broad {x y z t a : ℝ} (hx : x-y ≤ a) (hy : y-z ≤ t) :
    x-z ≤ a+t := by linarith

/-- One can afford a small absolute loss in each of the two integrals. -/
theorem perturb {a b c d : ℝ} (hb : 0 < b) (ha : 64*a ≤ 23*b)
    (hc : c ≤ a+b/128) (hd : b-b/128 ≤ d) :
    c - (3/8)*d < 0 := by linarith

theorem select {ι : Type} (s : Finset ι) (q : ι → ℝ)
    (h : ∑ i ∈ s, q i < 0) : ∃ i ∈ s, q i < 0 := by
  by_contra! hh
  exact (not_le.mpr h) (sum_nonneg hh)

theorem transport {a b c : ℝ} (ha : 23/64-2/128 ≤ a)
    (hb : 23/64-2/128 ≤ b) (hc : 23/64-2/128 ≤ c) :
    1 < a+b+c := by linarith

theorem degrees : (16:ℕ)+240 < (290+232)/2 ∧ 230 < 232 ∧ 232 < 2*117 := by
  decide

#print axioms layer
#print axioms group
#print axioms cutoff
#print axioms broad
#print axioms perturb
#print axioms select
#print axioms transport
#print axioms degrees
end SparseGroups
