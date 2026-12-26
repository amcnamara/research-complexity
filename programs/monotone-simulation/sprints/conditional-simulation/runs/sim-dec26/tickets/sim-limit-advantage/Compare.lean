import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace Compare

open Finset

/-- Average of inclusive and strict comparison, in units of half a vote. -/
def votes (x y : ℕ) : ℕ := (if x ≤ y then 1 else 0) + (if x < y then 1 else 0)

theorem ties (x y : ℕ) : votes x y + votes y x = 2 := by
  unfold votes
  split_ifs <;> omega

/-- A synthetic switch is worth exactly half a vote in either adjacent case.
    This covers both placements of the real bit when the other counts match. -/
theorem step (x y : ℕ) : votes x (y+1) =
    votes x y + (if x = y ∨ x = y+1 then 1 else 0) := by
  unfold votes
  split_ifs <;> omega

/-- Ordered weight cuts allow one label-dependent layer on either side. -/
theorem sides (L w : ℕ) :
    ((L ≤ w+1 ∧ ¬ L ≤ w) ↔ L = w+1) ∧
    ((L ≤ w ∧ ¬ L < w) ↔ L = w) := by omega

/-- A high-probability interval forces a collision. The finite sum
    argument works for any subset of the possible counts. -/
theorem collision {ι : Type} (s : Finset ι) (p : ι → ℝ)
    (d : ℝ) (hd : 0 < d) (bound : (s.card : ℝ) ≤ d)
    (mass : 3/4 ≤ ∑ i ∈ s, p i) : 1/2 ≤ d * ∑ i ∈ s, (p i)^2 := by
  have h : 0 ≤ ∑ i ∈ s, ((d * p i - 1)^2) :=
    sum_nonneg fun i _ => sq_nonneg _
  have heq (i : ι) :
      (d * p i - 1)^2 = d*(d*(p i)^2) - (2*d)*p i + 1 := by linarith only
  simp_rw [heq] at h
  rw [sum_add_distrib, sum_sub_distrib, ← mul_sum, ← mul_sum, ← mul_sum,
      sum_const, nsmul_eq_mul, mul_one] at h
  apply le_of_mul_le_mul_left _ hd
  linarith [mul_le_mul_of_nonneg_left mass hd.le]

/-- Union bound for excluding a second switch. -/
theorem uniqueGain (δ c r : ℝ) (pos : 0 ≤ δ) (n : 0 ≤ r)
    (rare : (r-1)*δ ≤ c/2) :
    r*δ*c/4 ≤ r*(δ*(c-(r-1)*δ))/2 := by
  have := mul_le_mul_of_nonneg_left rare (mul_nonneg n pos)
  linarith

#print axioms ties
#print axioms step
#print axioms sides
#print axioms collision
#print axioms uniqueGain

end Compare
