import Mathlib.Data.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace GridRepair
open Finset
variable {ι κ : Type*}

/-- Forcing one deletion and summing over its possible locations.
w is the joint mass of a sample and failure. -/
theorem forced (samples : Finset ι) (bits : Finset κ)
    (hit : ι → κ → ℝ) (w : ι → ℝ) (bad : κ → ℝ) (p : ℝ)
    (h : ∀ j ∈ bits, p * bad j = ∑ i ∈ samples, w i * hit i j) :
    p * ∑ j ∈ bits, bad j = ∑ i ∈ samples, w i * ∑ j ∈ bits, hit i j := by
  rw [mul_sum, sum_congr rfl h, sum_comm]
  simp_rw [mul_sum]

/-- The size bias in (14), from a variance bound r² for the deletion count.
The function z is the indicator of failure, and m the mean count. -/
theorem sizeBias (S : Finset ι) (w y z : ι → ℝ) {r m : ℝ}
    (hr : 0 < r) (nw : ∀ i ∈ S, 0 ≤ w i)
    (varBound : ∑ i ∈ S, w i * (y i - m)^2 ≤ r^2)
    (indicator : ∑ i ∈ S, w i * (z i)^2 ≤ 1) :
    ∑ i ∈ S, w i * y i * z i ≤ m * (∑ i ∈ S, w i * z i) + r := by
  have step : ∀ i ∈ S, (2*r) * (w i * y i * z i) ≤
      w i * (y i - m)^2 + r^2 * (w i * (z i)^2) + (2*r*m) * (w i * z i) := by
    intro i hi
    linarith only [mul_nonneg (nw i hi) (sq_nonneg (y i - m - r * z i))]
  have agg := sum_le_sum step
  rw [sum_add_distrib, sum_add_distrib, ← mul_sum, ← mul_sum, ← mul_sum] at agg
  apply le_of_mul_le_mul_left _ (show 0 < 2*r by positivity)
  linarith only [agg, varBound, mul_le_mul_of_nonneg_left indicator (sq_nonneg r)]

/-- A set avoiding any previously used labels exists up to a capacity.
A maximal disjoint packing therefore has many members. -/
theorem packing (allowed : Finset ι → Prop) (t m : ℕ)
    (avoid : ∀ A : Finset ι, A.card ≤ t →
      ∃ U, allowed U ∧ Disjoint U A)
    (bounded : ∀ U, allowed U → U.card ≤ m)
    (family : Finset (Finset ι)) [DecidableEq ι]
    (valid : ∀ U ∈ family, allowed U)
    (maximal : ∀ U, allowed U → ¬ Disjoint U (family.biUnion id)) :
    t < family.card * m := by
  have total : (family.biUnion id).card ≤ family.card * m := by
    calc
      _ ≤ ∑ U ∈ family, (id U).card := card_biUnion_le
      _ ≤ ∑ _ ∈ family, m := sum_le_sum (fun U hU => bounded U (valid U hU))
      _ = _ := by simp
  by_contra! h
  obtain ⟨U, ok, disj⟩ := avoid (family.biUnion id) (total.trans h)
  exact maximal U ok disj

#print axioms forced
#print axioms sizeBias
#print axioms packing
end GridRepair
