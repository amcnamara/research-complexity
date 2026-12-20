import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace SideLibrary
open Finset

/-- Independent retained contributions. v is their sum of variances.
The squared cap h² is on each density contribution, including the
side-word probability and the reciprocal number of indices. -/
theorem variance {ι : Type*} (S : Finset ι) (m v : ι → ℝ) (h : ℝ)
    (mass : ∑ i ∈ S, m i ≤ 1)
    (bound : ∀ i ∈ S, v i ≤ h ^ 2 * m i) :
    ∑ i ∈ S, v i ≤ h ^ 2 := by
  refine (sum_le_sum bound).trans ?_
  rw [← mul_sum]
  simpa using mul_le_mul_of_nonneg_left mass (sq_nonneg h)

/-- Expected deficit at one output, over the random library.
μ is its mean retained density, x is the realized density. -/
theorem deficit {ι : Type*} (S : Finset ι) (p x : ι → ℝ) (μ h : ℝ)
    (hp : ∀ i ∈ S, 0 ≤ p i) (hh : 0 < h) (hμ : μ ≤ 1)
    (mass : ∑ i ∈ S, p i = 1)
    (mean : ∑ i ∈ S, p i * x i = μ)
    (var : ∑ i ∈ S, p i * (x i - μ)^2 ≤ h^2) :
    1 - ∑ i ∈ S, p i * min (x i) 1 ≤ 1 - μ + h / 2 := by
  have point (i : ι) :
      4*h*(x i - min (x i) 1) ≤ (x i - μ)^2 + 2*h*(x i - μ) + h^2 := by
    rcases le_total (x i) 1 with hi | hi
    · rw [min_eq_left hi]
      nlinarith [sq_nonneg (x i - μ + h)]
    · rw [min_eq_right hi]
      nlinarith [sq_nonneg (x i - μ - h), mul_nonneg hh.le (sub_nonneg.mpr hμ)]
  have aux := sum_le_sum (s := S) (fun i hi =>
    mul_le_mul_of_nonneg_left (point i) (hp i hi))
  simp only [mul_add (p _), mul_left_comm (p _) (4 * h),
    mul_left_comm (p _) (2*h), ← mul_sum, mul_sub (p _),
    sum_sub_distrib, sum_add_distrib, ← sum_mul, mean, mass, one_mul,
    sub_self, mul_zero, add_zero] at aux
  by_contra! bad
  nlinarith [mul_lt_mul_of_pos_left bad hh]

/-- One step of the conditional information decomposition. hx, hz and
hxz are one-site entropies conditioned on both pasts and the transcript.
ax and az condition only on their respective pasts and the transcript. -/
theorem split (ax az hx hz hxz : ℝ) :
    ax + az - hxz = (ax - hx) + (az - hz) + (hx + hz - hxz) := by
  linarith

#print axioms variance
#print axioms deficit
#print axioms split
end SideLibrary
