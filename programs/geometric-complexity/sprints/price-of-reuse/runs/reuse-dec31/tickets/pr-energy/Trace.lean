import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Optimizing clipped energy via the two traces. -/

namespace EnergyTrace
open Matrix Finset

variable {I J U V : Type*} [Fintype I] [Fintype J] [Fintype U] [Fintype V]

/-- When a distinct pair has kernel one, allocating its combined mass to
one member can only improve the energy. c includes the quadratic term. -/
theorem merge (a b u v c : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    min (c + (a+b)*u) (c + (a+b)*v) ≤ c + a*u + b*v := by
  rcases le_total u v with huv | hvu
  · exact (min_le_left _ _).trans (by nlinarith)
  · exact (min_le_right _ _).trans (by nlinarith)

/-- L and R are changes of list. Y is an unnormalized nonnegative
weight matrix in transposed orientation. -/
theorem pullback [DecidableEq U] [DecidableEq I] (A : Matrix I J ℝ) (L : Matrix U I ℝ)
    (R : Matrix J V ℝ) (Y : Matrix V U ℝ)
    (hL : ∀ i j, 0 ≤ L i j) (hR : ∀ i j, 0 ≤ R i j) (hY : ∀ i j, 0 ≤ Y i j) :
    (∀ i j, 0 ≤ (R * Y * L) i j) ∧
    trace (L * A * R * Y) = trace (A * (R * Y * L)) ∧
    trace ((L * A * R * Y)^2) = trace ((A * (R * Y * L))^2) := by
  constructor
  · intro i j
    simp only [Matrix.mul_apply]
    exact sum_nonneg fun k _ => mul_nonneg
      (sum_nonneg fun l _ => mul_nonneg (hR i l) (hY l k)) (hL k j)
  have first : ∀ M : Matrix I U ℝ, trace (L * M) = trace (M * L) :=
    fun M => trace_mul_comm L M
  constructor
  · simp only [Matrix.mul_assoc]
    rw [first]
    simp only [Matrix.mul_assoc]
  · simp only [pow_two, Matrix.mul_assoc]
    rw [first]
    simp only [Matrix.mul_assoc]

/-- Each crossed reading occurs with the original common weights. -/
theorem denominator [DecidableEq I] (A : Matrix I J ℝ) (Y : Matrix J I ℝ) :
    trace ((A * Y)^2) =
      ∑ i, ∑ k, ∑ j, ∑ l, Y j i * Y l k * (A i l * A k j) := by
  simp only [trace, diag_apply, pow_two, Matrix.mul_apply, sum_mul, mul_sum]
  exact sum_congr rfl fun i _ => sum_congr rfl fun k _ =>
    sum_congr rfl fun l _ => sum_congr rfl fun j _ => by ring

#print axioms merge
#print axioms pullback
#print axioms denominator
end EnergyTrace
