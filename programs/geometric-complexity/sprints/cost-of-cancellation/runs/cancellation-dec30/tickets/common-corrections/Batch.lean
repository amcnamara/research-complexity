import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CommonCorrections
open Finset

theorem selector_arc {ι : Type} [Fintype ι] (u v : ι → ℝ) (z : ℝ)
    (overlap : z ≤ ∑ i, min (u i) (v i)) :
    (∑ i, max 0 (u i - v i)) ≤ (∑ i, u i) - z := by
  have each : ∀ i, max 0 (u i - v i) = u i - min (u i) (v i) := by
    intro i
    rcases le_total (u i) (v i) with le | le
    · rw [min_eq_left le, max_eq_left (by linarith), sub_self]
    · rw [min_eq_right le, max_eq_right (by linarith)]
  simp_rw [each]
  rw [sum_sub_distrib]
  linarith

theorem mix_bound {ι : Type} [Fintype ι] (mass score : ι → ℝ) (a : ℝ)
    (total : ∑ i, mass i = 1) (pos : ∀ i, 0 ≤ mass i) (cap : ∀ i, score i ≤ a) :
    (∑ i, mass i * score i) ≤ a := by
  calc
    _ ≤ ∑ i, mass i * a := sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (cap i) (pos i)
    _ = a := by rw [← sum_mul, total, one_mul]

theorem force_bound (x y z : ℝ) (up : z ≤ y) (lo : x+y-1 ≤ z) :
    0 ≤ y-z ∧ y-z ≤ 1-x := by constructor <;> linarith

theorem force_payment {ι : Type} [Fintype ι] (δ : ℝ) (w a : ι → ℝ)
    (pos : ∀ i, 0 ≤ a i) (cap : ∀ i, a i ≤ δ) :
    0 ≤ (∑ i, |w i|)*δ + ∑ i, w i * a i := by
  rw [sum_mul, ← sum_add_distrib]
  apply sum_nonneg
  intro i _
  have h := mul_le_mul_of_nonneg_left (cap i) (abs_nonneg (w i))
  have g := mul_le_mul_of_nonneg_right (neg_le_abs (w i)) (pos i)
  rw [neg_mul] at g
  linarith

#print axioms selector_arc
#print axioms mix_bound
#print axioms force_bound
#print axioms force_payment
end CommonCorrections
