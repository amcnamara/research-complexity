import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SignedReach
open Finset
variable {I J : Type*}

/-- A box with negative even corners and nonnegative odd corners
cannot have alternating sum zero. -/
theorem box (u v : Finset I) (f : I → ℝ) (ne : u.Nonempty)
    (he : ∀ i ∈ u, f i < 0) (ho : ∀ i ∈ v, 0 ≤ f i)
    (h : (∑ i ∈ u, f i) = ∑ i ∈ v, f i) : False := by
  have neg := sum_lt_sum_of_nonempty ne he
  rw [sum_const_zero, h] at neg
  exact (not_lt.mpr (sum_nonneg ho)) neg

/-- Apply to each coordinate of the augmented vector including its
leading one. The same signed coefficients work at every coordinate. -/
theorem substitute (s : Finset I) (d : Finset J) (a : I → ℝ)
    (m : I → J → ℝ) (v : J → ℝ) (u : I → ℝ) (z : ℝ)
    (h : ∀ i ∈ s, ∑ j ∈ d, m i j * v j = u i)
    (hz : ∑ i ∈ s, a i * u i = z) :
    (∑ j ∈ d, (∑ i ∈ s, a i*m i j)*v j) = z := by
  simp_rw [sum_mul, mul_assoc]
  rw [sum_comm, ← hz]
  refine sum_congr rfl fun i hi => ?_
  rw [← mul_sum, h i hi]

theorem scalar (x y z : ℝ) :
    x*y*z ≤ |x| * ((y^2+z^2)/2) := by
  rcases le_total 0 x with h | h
  · rw [abs_of_nonneg h]
    nlinarith only [mul_nonneg h (sq_nonneg (y-z))]
  · rw [abs_of_nonpos h]
    nlinarith only [mul_nonpos_of_nonpos_of_nonneg h (sq_nonneg (y+z))]

/-- Squared norm after passing an interpolating signed measure
through any designated row representations. -/
theorem compose (s : Finset I) (d : Finset J) (a : I → ℝ)
    (m : I → J → ℝ) (C : ℝ) (h : ∀ i ∈ s, ∑ j ∈ d, (m i j)^2 ≤ C) :
    (∑ j ∈ d, (∑ i ∈ s, a i*m i j)^2) ≤ (∑ i ∈ s, |a i|)^2*C := by
  have bound (i : I) (hi : i ∈ s) (k : I) (hk : k ∈ s) :
      (∑ j ∈ d, a i*m i j*(a k*m k j)) ≤ |a i| * |a k| * C := by
    calc
      _ ≤ ∑ j ∈ d, |a i*a k| * ((m i j^2+m k j^2)/2) := by
        apply sum_le_sum
        intro j _
        rw [show a i*m i j*(a k*m k j) = (a i*a k)*m i j*m k j by ring]
        exact scalar _ _ _
      _ ≤ _ := by
        simp_rw [div_eq_mul_inv]
        rw [← mul_sum, abs_mul, ← sum_mul, sum_add_distrib, ← div_eq_mul_inv]
        exact mul_le_mul_of_nonneg_left (by linarith [h i hi, h k hk])
          (mul_nonneg (abs_nonneg _) (abs_nonneg _))
  simp_rw [sq, sum_mul, mul_sum]
  rw [sum_comm]
  apply sum_le_sum
  intro i hi
  rw [sum_comm]
  rw [sum_mul]
  exact sum_le_sum (bound i hi)

#print axioms box
#print axioms substitute
#print axioms scalar
#print axioms compose
end SignedReach
