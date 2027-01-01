import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixtureMarked

open Finset

theorem mixed (i j k a b c d : ℝ) :
    (i+j) - (i+k-2*a) - (j+k-2*b) = -2*(k-a-b) ∧
    a+b - (c+d)/2 = a-c/2 + (b-d/2) := by
  constructor <;> ring

/-- The term outside the two displayed edges is bounded by their
    missing mass, also at a fractional point. -/
theorem cap (d y : ℝ) (hd : d ≤ 1) (hy : 0 ≤ y) (hu : y ≤ 1-d) :
    d-y/2 ≤ 1 ∧ d+y/2 ≤ 1 ∧ (d-y/2 = 1 ∨ d+y/2 = 1 → d = 1) := by
  refine ⟨by linarith, by linarith, ?_⟩
  rintro (h|h) <;> linarith

theorem leading (d y z : ℝ) (hy : 0 ≤ y) (hu : y ≤ d) :
    z ≤ z+d-y/2 ∧ z ≤ z+d+y/2 := by
  constructor <;> linarith

/-- A moving part of any positive magnitude survives the comparison. -/
theorem moving (s t a b : ℝ) (hs : s ≤ 1) (ht : 0 < t) (hu : t ≤ 1)
    (h : (1-t)*1+t*a ≤ (1-t)*s+t*b) : a ≤ b := by
  apply le_of_mul_le_mul_left _ ht
  linarith [mul_le_mul_of_nonneg_left hs (show 0 ≤ 1-t by linarith)]

theorem charge {ι : Type*} (S : Finset ι) (w x : ι → ℝ) (m : ℝ)
    (hm : 0 < m) (hx : ∀ i ∈ S, 0 ≤ x i)
    (hw : ∀ i ∈ S, w i ≤ m) (h : m ≤ ∑ i ∈ S, x i * w i) :
    1 ≤ ∑ i ∈ S, x i := by
  have b := sum_le_sum (s := S) fun i hi => mul_le_mul_of_nonneg_left (hw i hi) (hx i hi)
  rw [← sum_mul] at b
  apply le_of_mul_le_mul_right _ hm
  simpa using h.trans b

theorem six {ι : Type*} (S : Finset ι) (x : ι → ℝ)
    (low : ∀ i ∈ S, (1:ℝ) / 3 ≤ x i) (cap : ∑ i ∈ S, x i ≤ 2) :
    S.card ≤ 6 := by
  have h := (sum_le_sum (s := S) low).trans cap
  rw [sum_const, nsmul_eq_mul] at h
  exact_mod_cast (show (S.card : ℝ) ≤ 6 by linarith)

theorem uniform (a b d : ℝ) (ha : d+a = 1) (hb : d+b = 1) (ht : d+a+b ≤ 1)
    (hd : d ≤ 1) : d = 1 := by linarith

#print axioms mixed
#print axioms cap
#print axioms leading
#print axioms moving
#print axioms charge
#print axioms six
#print axioms uniform
end MixtureMarked
