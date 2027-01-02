import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ResetProjection
open Finset

/-- Rounding two marginals at a terminal state, for either tie rule. -/
theorem rounded (h k z a b : ℝ) (l : 0 ≤ z) (u : z ≤ h) (v : z ≤ k)
    (w : h+k-1 ≤ z) (ha : a = 0 ∨ a = 1) (hb : b = 0 ∨ b = 1) :
    |z-a*b| ≤ |h-a| + |k-b| := by
  have ah := le_abs_self (h-a)
  have bh := neg_le_abs (h-a)
  have ak := le_abs_self (k-b)
  have bk := neg_le_abs (k-b)
  have ch := abs_nonneg (h-a)
  have ck := abs_nonneg (k-b)
  rw [abs_le]
  rcases ha with rfl|rfl <;> rcases hb with rfl|rfl <;>
    constructor <;> linarith

/-- Nonnegative correction with two products per coordinate, no sign
    restriction on the coefficient or the error. -/
theorem correction (a e τ : ℝ) (he : |e| ≤ τ) :
    0 ≤ max a 0 * (τ-e) ∧ 0 ≤ max (-a) 0 * (τ+e) ∧
    max a 0 * (τ-e) + max (-a) 0 * (τ+e) = τ*|a|-a*e := by
  rw [abs_le] at he
  refine ⟨mul_nonneg (le_max_right _ _) (by linarith),
    mul_nonneg (le_max_right _ _) (by linarith), ?_⟩
  rcases le_total 0 a with ha | ha
  · rw [max_eq_left ha, max_eq_right (neg_nonpos.mpr ha), abs_of_nonneg ha]
    ring
  · rw [max_eq_right ha, max_eq_left (neg_nonneg.mpr ha), abs_of_nonpos ha]
    ring

theorem exactColumn {ι : Type*} (s : Finset ι) (a e : ι → ℝ) (τ L q : ℝ)
    (he : ∀ i ∈ s, |e i| ≤ τ) :
    (q + ∑ i ∈ s, a i * e i) + L*τ + τ*(L - ∑ i ∈ s, |a i|) +
      (∑ i ∈ s, (max (a i) 0 * (τ-e i) + max (-a i) 0 * (τ+e i))) =
      q + 2*L*τ := by
  have h := sum_congr (s₁ := s) rfl (fun i hi => (correction (a i) (e i) τ (he i hi)).2.2)
  rw [h, sum_sub_distrib, ← mul_sum]
  ring

/-- The penalty coefficient needed for an arbitrary incidence set. -/
theorem penalized (cross loss : ℝ) (hn : 0 ≤ cross) (hl : 0 ≤ loss)
    (h : 1 ≤ cross ∨ 1 ≤ loss) : 0 ≤ cross - 1 + loss := by
  rcases h with ha|ha <;> linarith

theorem shifted (a u : ℝ) (h : u = 0) :
    (u - 1/4 + 1/8) / a^2 = -(1 / (8*a^2)) := by
  rw [h, ← div_div]
  ring

#print axioms rounded
#print axioms correction
#print axioms exactColumn
#print axioms penalized
#print axioms shifted
end ResetProjection
