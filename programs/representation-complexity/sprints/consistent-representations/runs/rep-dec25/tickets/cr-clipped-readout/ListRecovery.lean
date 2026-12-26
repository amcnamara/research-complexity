import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace RotationList

/-- A cancellation giving the Dirichlet sum times (1-z). -/
theorem cancel {R : Type*} [CommRing R] (z : R) (n : ℕ) :
    (1-z) * ∑ k ∈ Finset.range (2*n+1), z^k = 1-z^(2*n+1) := by
  suffices h : ∀ m : ℕ, (1-z) * ∑ k ∈ Finset.range m, z^k = 1-z^m from h _
  intro m
  induction m with
  | zero => simp
  | succ m ih =>
    rw [Finset.sum_range_succ, mul_add, ih, pow_succ]
    ring

/-- Character bound after summing the other plane. The norm of g-I
    is at most twice the larger eigenvalue displacement. -/
theorem ratio (j d x dist u : ℝ)
    (hd : 6*d = (2*j+3)*(j+1)*(j+2)) (hu : 0 ≤ u)
    (hs : dist ≤ 2*x) (h : x*u ≤ (j+1)*(j+2)) (hj : 0 ≤ j) :
    (2*j+3)*dist*u ≤ 12*d := by
  have h₁ := mul_le_mul_of_nonneg_right hs hu
  have h₂ : dist*u ≤ 2*((j+1)*(j+2)) := by linarith
  have h₃ := mul_le_mul_of_nonneg_left h₂ (show 0 ≤ 2*j+3 by linarith)
  linarith

/-- Conditional diffuse slots. All exponents are in thousandths. -/
theorem exponents : (999-990 : ℤ) ≥ 8 ∧
    (12000*8-4*21000 : ℤ) = 12000 ∧
    (10*990-10 : ℤ) = 9890 := by
  norm_num

/-- Lower tail from variance at most the mean, allowing 1 margin. -/
theorem countTail (p m : ℝ) (hm : 12499 ≤ m)
    (h : p*(m-12000)^2 ≤ m) : p < 0.051 := by
  have hb : 0 < (m-12000)^2 := by nlinarith [sq_nonneg (m-12499)]
  apply lt_of_mul_lt_mul_right _ hb.le
  nlinarith [sq_nonneg (m-12499)]

/-- Average decoding success summed over individual summary values.
    w is the joint mass of the message and a list hit. -/
theorem listCharge {I : Type*} (s : Finset I)
    (w : I → ℝ) (K V : ℝ) (h : ∀ i ∈ s, w i ≤ K*V)
    (ha : 1/2 ≤ ∑ i ∈ s, w i) :
    1/2 ≤ (s.card : ℝ)*K*V := by
  have hl := ha.trans (Finset.sum_le_sum h)
  rw [Finset.sum_const, nsmul_eq_mul, ← mul_assoc] at hl
  exact hl

#print axioms cancel
#print axioms ratio
#print axioms exponents
#print axioms countTail
#print axioms listCharge
end RotationList
