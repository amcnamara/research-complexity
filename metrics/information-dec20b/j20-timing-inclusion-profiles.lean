import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace ReverseProfile

/-- All signals in one test see the same two profile errors. -/
theorem profile {ι : Type} [Fintype ι] (m x y : ι → ℝ) (a b e : ℝ)
    (mass : ∑ i, m i = 1) (pos : ∀ i, 0 ≤ m i)
    (center : a-b ≤ e) (cell : ∀ i, y i-x i ≤ e) :
    (a - ∑ i, m i*x i) - (b - ∑ i, m i*y i) ≤ 2*e := by
  have h : (∑ i, m i*(y i - x i)) ≤ ∑ i, m i*e :=
    Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (cell i) (pos i)
  simp_rw [mul_sub, Finset.sum_sub_distrib, ← Finset.sum_mul, mass, one_mul] at h
  linarith

/-- At a mixture of tests, concavity controls a common reverse cap. -/
theorem cell {ι : Type} [Fintype ι] (m price : ι → ℝ) (a t e : ℝ)
    (mass : ∑ i, m i = 1) (pos : ∀ i, 0 ≤ m i)
    (osc : ∀ i, a ≤ price i + e) (avg : (∑ i, m i*price i) ≤ t) :
    a ≤ t + e := by
  have h : (∑ i, m i*a) ≤ ∑ i, m i*(price i + e) :=
    Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (osc i) (pos i)
  simp_rw [mul_add, Finset.sum_add_distrib, ← Finset.sum_mul, mass, one_mul] at h
  linarith

/-- A pointwise envelope of both input laws transfers any nonnegative
concave information payoff without a cardinality error. -/
theorem envelope (x y z v : ℝ) (hv : 0 ≤ v) (hz : 0 ≤ z)
    (hc : x/(1+v)+v/(1+v)*z ≤ y) :
    x ≤ (1+v)*y := by
  have hp : 0 < 1+v := by linarith
  have hn := mul_nonneg (div_nonneg hv hp.le) hz
  rw [mul_comm, ← div_le_iff₀ hp]
  linarith

/-- Mixing the membership strategy restores the exact forward budget. -/
theorem restore (v f d a : ℝ) (hv : 0 ≤ v) (hf : 0 ≤ f) (hd : 0 < d)
    (ha : a*(d+v*f) = v*f) :
    (1-a)*((1+v)*f) + a*(f-d) = f ∧ a*d ≤ v*f := by
  have hp : 0 < d+v*f := add_pos_of_pos_of_nonneg hd (mul_nonneg hv hf)
  have h : 0 ≤ a := nonneg_of_mul_nonneg_left (ha.symm ▸ mul_nonneg hv hf) hp
  constructor
  · linarith
  · nlinarith [mul_nonneg h (mul_nonneg hv hf)]

#print axioms profile
#print axioms cell
#print axioms envelope
#print axioms restore
end ReverseProfile
