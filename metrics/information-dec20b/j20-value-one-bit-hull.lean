import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

namespace BitHull

/-- One edge of a monotone side. u,v are consecutive heights in
increasing order, and r,s their Lipschitz weights. -/
theorem edge (u v r s : ℝ) (hu : 0 ≤ u) (h : r-1 ≤ s) :
    s*(v-u) ≤ s*v - r*u + u := by
  linarith [mul_le_mul_of_nonneg_right h hu]

/-- Summing channel contrasts on disjoint pairs costs at most twice
the total variance under uniform input. -/
theorem contrast {ι : Type*} (s : Finset ι) (x y : ι → ℝ) (c : ℝ)
    (hx : ∀ i ∈ s, 0 ≤ x i ∧ x i ≤ 1)
    (hy : ∀ i ∈ s, 0 ≤ y i ∧ y i ≤ 1) :
    ∑ i ∈ s, (x i-y i)^2 ≤
    2 * ∑ i ∈ s, ((x i + y i)*(1-2*c) + 2*c^2) := by
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i hi
  obtain ⟨ha,hb⟩ := hx i hi
  obtain ⟨hc,hd⟩ := hy i hi
  nlinarith [sq_nonneg (x i+y i-2*c), mul_nonneg ha (sub_nonneg.mpr hb),
    mul_nonneg hc (sub_nonneg.mpr hd)]

theorem prices (d e f v : ℝ) (hd : d ≤ 1/100) (he : e ≤ 3/1000)
    (hf : f ≤ 3/1000) (hv : v ≤ 3*d+2*e+2*f) :
    v ≤ 42/1000 ∧ v + 1/50 < 7/100 ∧ 7/100 < (1:ℝ)/10 - 1/50 := by
  constructor
  · linarith
  constructor <;> linarith

/-- A joint upper on expected Hamming loss if the TV estimate succeeds
on at least two thirds of samples. -/
theorem hamming (p g b : ℝ) (hp : 2/3 ≤ p) (hq : p ≤ 1)
    (hg : g ≤ 2*(6/100)/(3/4)) (hb : b ≤ 1) :
    p*g+(1-p)*b ≤ 11/25 := by
  nlinarith [mul_le_mul_of_nonneg_left hg (show 0 ≤ p by linarith),
    mul_le_mul_of_nonneg_left hb (sub_nonneg.mpr hq)]

#print axioms edge
#print axioms contrast
#print axioms prices
#print axioms hamming
end BitHull
