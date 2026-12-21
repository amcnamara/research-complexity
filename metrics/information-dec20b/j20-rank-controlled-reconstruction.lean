import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace ControlledReconstruction
open Finset

/-- Even when each future length has a different maximizing continuation,
    the weighted sum yields a common one-step estimate. -/
theorem policyShift (n : ℕ) (a b : ℕ → ℝ) (h : b n ≤ b 0)
    (step : ∀ j < n, a j ≤ b (j+1)) :
    (∑ j ∈ range n, a j) ≤ ∑ j ∈ range n, b j := by
  have h' := sum_le_sum (s := range n) (fun j hj => step j (mem_range.mp hj))
  have eq := sum_range_succ b n
  rw [sum_range_succ'] at eq
  linarith

/-- Ignoring the sign, each path dominates scaled absolute weight. -/
theorem forget (p q m : ℝ) (hp : 0 ≤ p) (hq : 0 ≤ q) (hm : p-q=m) :
    |m| ≤ p+q := by
  rw [abs_le]
  constructor <;> linarith

/-- A whole policy tree's overlap from pointwise domination. -/
theorem overlap {ι : Type} (s : Finset ι) (p m q : ι → ℝ)
    (c : ℝ) (hc : 0 ≤ c) (hc' : c ≤ 1) (hp : ∀ i ∈ s, 0 ≤ p i)
    (mass : ∑ i ∈ s, p i = 1) (dom : ∀ i ∈ s, c*|m i| ≤ q i) :
    c*(1 - ∑ i ∈ s, |p i - m i|) ≤ ∑ i ∈ s, min (p i) (q i) := by
  rw [← mass, ← sum_sub_distrib, mul_sum]
  refine sum_le_sum (fun i hi => le_min ?_ ?_)
  · exact (mul_le_mul_of_nonneg_left (sub_le_self _ (abs_nonneg _)) hc).trans
      (by simpa using (mul_le_mul_of_nonneg_right hc' (hp i hi)))
  · have h : p i - |p i - m i| ≤ |m i| := by
      linarith only [le_abs_self (p i - m i), le_abs_self (m i)]
    exact (mul_le_mul_of_nonneg_left h hc).trans (dom i hi)

/-- Uniform conversion of overlap to error. -/
theorem price (e s : ℝ) (he : 0 ≤ e) (hs : 0 ≤ s) :
    1 - (1-s)/(1+e)*(1-e) ≤ s+2*e := by
  have h : 0 < 1+e := by linarith
  field_simp
  apply (div_le_iff₀ h).mpr
  nlinarith [mul_nonneg he hs]

#print axioms policyShift
#print axioms forget
#print axioms overlap
#print axioms price
end ControlledReconstruction
