import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Finite inequalities used in diffuse.md. The variables u, v and z stand for
the nonnegative square roots of the two factor losses and the joint loss. -/
namespace FlatHierarchy
open Finset

theorem excessProduct {x y a b : ℝ}
    (ha : 0 ≤ a) (hb : 0 ≤ b) :
    max (x - a) 0 * max (y - b) 0 ≤ max (x * y - a * b) 0 := by
  by_cases hx : x ≤ a
  · rw [max_eq_right (sub_nonpos.mpr hx), zero_mul]
    exact le_max_right _ _
  by_cases hy : y ≤ b
  · rw [max_eq_right (sub_nonpos.mpr hy), mul_zero]
    exact le_max_right _ _
  rw [max_eq_left (sub_nonneg.mpr (le_of_not_ge hx)),
      max_eq_left (sub_nonneg.mpr (le_of_not_ge hy))]
  apply le_trans _ (le_max_left _ _)
  nlinarith only [mul_nonneg ha (sub_nonneg.mpr (le_of_not_ge hy)),
                  mul_nonneg hb (sub_nonneg.mpr (le_of_not_ge hx))]

/-- The eighth cutoff in the dominant branch gives 4a ≤ 7v²-3.
Allow slack b in this inequality. -/
theorem dominant {a b u v z L : ℝ}
    (ha : a ≤ 1) (hu : 0 ≤ u) (hu' : u ≤ 1)
    (hv : 1/7 ≤ v) (hv' : v ≤ 1)
    (hL : 0 ≤ L) (hz : u*v ≤ z) (h : 4*a ≤ 7*v^2-3+b) :
    a*(L+2*u) + (1-a)*u^2 ≤ L + 2*z + b*u/4 := by
  have step : 1+a ≤ 2*v + b/4 := by
    nlinarith only [h, mul_nonneg (sub_nonneg.mpr hv) (sub_nonneg.mpr hv')]
  have uu : u^2 ≤ u := by nlinarith only [hu, hu']
  linarith only [mul_le_mul_of_nonneg_left uu (sub_nonneg.mpr ha),
    mul_le_mul_of_nonneg_right step hu, hz, mul_le_mul_of_nonneg_right ha hL]

variable {ι : Type*}

/-- Capped profile A, excess profile E. Only the sum and peak matter here. -/
theorem collision (I : Finset ι) (A E : ι → ℝ) {e c : ℝ}
    (sa : ∑ i ∈ I, A i = 1-e) (se : ∑ i ∈ I, E i = e)
    (h : ∀ i ∈ I, 0 ≤ A i ∧ A i ≤ c ∧ 0 ≤ E i) :
    (∑ i ∈ I, ((A i+E i)^2 - (A i)^2)) ≤ 2*c*e + e^2 ∧
    (∑ i ∈ I, (A i+E i)^2) ≤ c*(1+e) + e^2 := by
  have a : (∑ i ∈ I, (A i)^2) ≤ c*(1-e) := by
    rw [← sa, mul_sum]
    exact sum_le_sum fun i hi => by
      obtain ⟨h0, hc, _⟩ := h i hi
      rw [sq]
      exact mul_le_mul_of_nonneg_right hc h0
  have b : (∑ i ∈ I, ((A i+E i)^2 - (A i)^2)) ≤ 2*c*e + e^2 := by
    rw [show 2*c*e + e^2 = (2*c+e)*e by ring, ← se, mul_sum]
    apply sum_le_sum
    intro i hi
    obtain ⟨_, hc, he⟩ := h i hi
    have up : E i ≤ ∑ j ∈ I, E j :=
      single_le_sum (f := E) (fun j hj => (h j hj).2.2) hi
    nlinarith only [mul_le_mul_of_nonneg_right hc he, mul_le_mul_of_nonneg_right up he]
  refine ⟨b, ?_⟩
  rw [sum_sub_distrib] at b
  linarith only [a, b]

/-- u² is the cap loss, t the Cauchy bound, D the profile distance.
This deliberately rounds down the contraction gain in the square-root term. -/
theorem contraction {D u t s d L : ℝ} (hu : 0 ≤ u) (hu' : u ≤ 1/2)
    (hs : 0 ≤ s) (hs' : s ≤ 7/32) (hd : d ≤ u^2/2)
    (ht : t^2 ≤ s*d) (hL : 0 ≤ L) (h : D ≤ 2*u^2+s*L+2*t) :
    D - 2*u ≤ (7/32)*L := by
  have bound : t^2 ≤ (u/2)^2 := by
    nlinarith only [ht, mul_le_mul_of_nonneg_left hd hs,
      mul_le_mul_of_nonneg_right hs' (sq_nonneg u), sq_nonneg u]
  have b : t ≤ u/2 := by
    by_contra! bad
    nlinarith only [bad, bound, hu]
  nlinarith only [h, b, mul_le_mul_of_nonneg_right hs' hL,
      mul_le_mul_of_nonneg_left hu' hu]

#print axioms excessProduct
#print axioms dominant
#print axioms collision
#print axioms contraction

end FlatHierarchy
