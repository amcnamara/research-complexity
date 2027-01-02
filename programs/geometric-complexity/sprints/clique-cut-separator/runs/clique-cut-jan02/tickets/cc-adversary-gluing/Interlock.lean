import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset
namespace Interlock

/-- The sign of the selected differing bit moves through the affine
    reading.  The terms that could change sign are all zero. -/
theorem transfer {ι : Type} (I : Finset ι)
    (e c : ι → ℝ) (p : ι → ι → ℝ)
    (cross : ∀ i ∈ I, ∀ k ∈ I, e i ≠ e k → p i k = 0) :
    ∑ i ∈ I, e i * (∑ k ∈ I, c k * p i k) =
      ∑ k ∈ I, e k * c k * (∑ i ∈ I, p i k) := by
  simp only [mul_sum]
  rw [sum_comm]
  refine sum_congr rfl fun k hk => sum_congr rfl fun i hi => ?_
  by_cases h : e i = e k
  · rw [h, mul_assoc]
  · simp [cross i hi k hk h]

/-- Exact directed partition and oriented gap bounds force all signed
    masses at refined mismatches to vanish. -/
theorem eliminate {ι : Type} (I : Finset ι)
    (e c : ι → ℝ) (p : ι → ι → ℝ) (u : ι → ℝ)
    (hne : ∀ i ∈ I, e i ≠ 0)
    (cross : ∀ i ∈ I, ∀ k ∈ I, e i ≠ e k → p i k = 0)
    (gap : ∀ i ∈ I, e i * (∑ k ∈ I, c k * p i k) ≤ e i * u i)
    (mass : ∀ i ∈ I, e i * u i ≤ 0)
    (split : ∀ i ∈ I, ∀ k ∈ I, e i * u i ≤ e i * p i k ∧ e i * p i k ≤ 0)
    (decode : ∑ k ∈ I, e k * c k * (∑ i ∈ I, p i k) = 0) :
    (∀ i ∈ I, u i = 0) ∧ (∀ i ∈ I, ∀ k ∈ I, p i k = 0) := by
  have z := (transfer I e c p cross).trans decode
  have gz := (sum_eq_zero_iff_of_nonpos
    (fun i hi => (gap i hi).trans (mass i hi))).mp z
  have uz : ∀ i ∈ I, e i * u i = 0 := fun i hi =>
    le_antisymm (mass i hi) ((gz i hi) ▸ gap i hi)
  constructor
  · exact fun i hi => (mul_eq_zero.mp (uz i hi)).resolve_left (hne i hi)
  · intro i hi k hk
    obtain ⟨h, h'⟩ := split i hi k hk
    rw [uz i hi] at h
    exact (mul_eq_zero.mp (le_antisymm h' h)).resolve_left (hne i hi)

/-- Inside a correctly identified slice the row and column pieces of
    the excess over the integral unit gap are both nonnegative. -/
theorem excess (row col threshold : ℤ) (hx : threshold ≤ row)
    (hy : col < threshold) :
    0 ≤ row - threshold ∧ 0 ≤ threshold - col - 1 ∧
    row - col = 1 + (row - threshold) + (threshold - col - 1) := by
  omega

/-- The selected bit catches any other simultaneous positive signal
    by membership of both neighborhoods in the same actual group. -/
theorem first {α : Type} [LinearOrder α]
    (active : α → Prop) (check : α → α → Prop)
    (all : ∀ i j, active i → active j → i < j → check j i)
    (i : α) :
    (active i ∧ ∀ j, check i j → j < i → ¬active j) ↔
      (active i ∧ ∀ j, j < i → ¬active j) := by
  constructor
  · rintro ⟨hi, h⟩
    exact ⟨hi, fun j ltj hj => h j (all j i hj hi ltj) ltj hj⟩
  · rintro ⟨hi, h⟩
    exact ⟨hi, fun j _ ltj => h j ltj⟩

#print axioms transfer
#print axioms eliminate
#print axioms excess
#print axioms first
end Interlock
