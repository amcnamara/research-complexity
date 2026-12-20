import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace CutProbe
open Finset

/-- The one-dimensional centered decomposition peels a symbol at a cost of two
times the mass response. No minimum probability or sign choice is assumed. -/
theorem peel {ι : Type*} [Fintype ι] (p z : ι → ℝ) (a b : ℝ)
    (hp : ∑ i, |p i| = 1) (hz : ∑ i, |z i| = 1) :
    ∑ i, |a * p i + b * z i| ≤ |a| + |b| := by
  have h := sum_le_sum (s := univ) (fun i _ => abs_add_le (a * p i) (b * z i))
  simp only [abs_mul, sum_add_distrib, ← mul_sum, hp, hz, mul_one] at h
  exact h

theorem step (u v a b f k : ℝ)
    (big : u ≤ a+b) (small : b-a ≤ v)
    (base : a ≤ f) (ind : v ≤ k*f) : u ≤ (k+2)*f := by linarith

theorem norming (a b m k x : ℝ)
    (ha : |a| ≤ m) (hb : |b| ≤ 2*k*(m+|a|))
    (hk : 0 ≤ k) (hx : x ≤ |a|+|b|) : x ≤ (1+4*k)*m := by
  linarith [mul_le_mul_of_nonneg_left ha hk]

theorem change (h e η ρ k : ℝ)
    (hr : 0 < ρ) (hw : η ≤ ρ)
    (he : 8*k*e ≤ η) (hv : ρ ≤ (h*ρ + 4*e)*k) :
    1 ≤ 2*k*h := by
  apply le_of_mul_le_mul_right _ hr
  linarith

#print axioms peel
#print axioms step
#print axioms norming
#print axioms change
end CutProbe
