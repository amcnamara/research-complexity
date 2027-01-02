import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TripleSwitch
open Finset

/-- The interpolated point lies on the losing side. The other endpoint
has signed gap H and actual deficit D, which may be much larger. -/
theorem crossing (a d H D z : ℝ)
    (ha : 0 < a) (ha' : a < 1) (he : d < a*H)
    (hh : H ≤ D) (hz : (1-a)*z + a*H = d) :
    z < 0 ∧ 0 < a*D-d ∧ (1-a)*0 + a*D - (a*D-d) = d := by
  refine ⟨?_, ?_, by ring⟩
  · by_contra! h
    linarith [mul_nonneg (sub_nonneg.mpr ha'.le) h]
  · linarith [mul_le_mul_of_nonneg_left hh ha.le]

variable {ι : Type*}

/-- Positivity at a winning zero-word column forces a zero coefficient
for every representation of the endpoint. -/
theorem forced_zero (I : Finset ι) (f c : ι → ℝ)
    (hf : ∀ i ∈ I, 0 ≤ f i) (hc : ∀ i ∈ I, 0 ≤ c i)
    (he : ∑ i ∈ I, c i * f i = 0)
    (j : ι) (hj : j ∈ I) (hp : 0 < f j) : c j = 0 := by
  have ht := single_le_sum (f := fun i => c i * f i)
    (fun i hi => mul_nonneg (hc i hi) (hf i hi)) hj
  rw [he] at ht
  exact le_antisymm (le_of_mul_le_mul_right (by simpa using ht) hp) (hc j hj)

/-- A possibly different endpoint pair per factor, with the same target
price. The conclusion measures the change against the actual losing
deficit, without assuming the common drop has the same magnitude. -/
theorem fraction (I : Finset ι) (f c left right : ι → ℝ) (a d : ℝ)
    (hs : I.Nonempty) (hd : 0 < d)
    (he : ∑ i ∈ I, c i * f i = d)
    (hl : ∀ i ∈ I, left i = 0) (hr : ∀ i ∈ I, right i = 0) :
    ∃ i ∈ I, 0 < c i * f i ∧
      d ≤ (I.card : ℝ) * ((c i - ((1-a)*left i + a*right i))*f i) := by
  have h : ∃ i ∈ I, d ≤ (I.card : ℝ) * (c i * f i) := by
    by_contra! hn
    have ht := sum_lt_sum_of_nonempty hs hn
    rw [← mul_sum, he, sum_const, nsmul_eq_mul] at ht
    exact lt_irrefl _ ht
  obtain ⟨i, hi, h⟩ := h
  refine ⟨i, hi, ?_, by simpa [hl i hi, hr i hi] using h⟩
  by_contra! hc
  exact not_lt_of_ge (mul_nonpos_of_nonneg_of_nonpos
    (Nat.cast_nonneg I.card) hc) (lt_of_lt_of_le hd h)

/-- Effect of an arbitrarily amplified comparison in the two-score
example. Here d is the new entry and r the change of absolute value. -/
theorem amplification (T d r : ℝ) (ht : 0 ≤ T) (hr : d ≤ r) :
    (1+T)*d ≤ (2+T)*r-d := by
  linarith [mul_le_mul_of_nonneg_left hr ht]

#print axioms crossing
#print axioms forced_zero
#print axioms fraction
#print axioms amplification
end TripleSwitch
