import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/-! The finite leverage split on the payoff columns.
The aggregate Hilbert estimates and projection identities are inputs. -/
namespace PayoffSplit
open Finset
open scoped RealInnerProductSpace

variable {I Y V : Type} [Fintype I] [Fintype Y]
    [NormedAddCommGroup V] [InnerProductSpace ℝ V]

theorem split (e b : I → V) (P : V → V) (H : Finset I)
    (t A B D : ℝ) (ht : 0 ≤ t)
    (unit : ∀ i, ‖e i‖ ≤ 1)
    (adj : ∀ i, ⟪e i, P (b i)⟫ = ⟪P (e i), b i⟫)
    (small : ∀ i, i ∉ H → ‖P (e i)‖ ≤ t)
    (heavy : ∑ i ∈ H, ⟪e i, b i⟫ ≤ A)
    (total : ∑ i, ‖b i‖ ≤ B)
    (residual : ∑ i, ‖b i - P (b i)‖ ≤ D) :
    ∑ i, ⟪e i, b i⟫ ≤ A + t * B + D := by
  classical
  have bd (i : I) (hi : i ∈ Hᶜ) :
      ⟪e i, b i⟫ ≤ t * ‖b i‖ + ‖b i - P (b i)‖ := by
    have h₁ := (real_inner_le_norm _ _).trans
      (mul_le_mul_of_nonneg_right (small i (mem_compl.mp hi)) (norm_nonneg (b i)))
    have h₂ := (real_inner_le_norm _ _).trans
      (mul_le_mul_of_nonneg_right (unit i) (norm_nonneg (b i - P (b i))))
    rw [inner_sub_right, adj i, one_mul] at h₂
    linarith
  have pos (i : I) : 0 ≤ t * ‖b i‖ + ‖b i - P (b i)‖ :=
    add_nonneg (mul_nonneg ht (norm_nonneg _)) (norm_nonneg _)
  have aux := (sum_le_sum bd).trans (sum_le_sum_of_subset_of_nonneg
    (subset_univ Hᶜ) (fun i _ _ => pos i))
  rw [sum_add_distrib, ← mul_sum] at aux
  rw [← sum_add_sum_compl H]
  linarith [mul_le_mul_of_nonneg_left total ht]

theorem exceptions (p q r : Y → ℝ) (bad : Finset Y) (c k : ℝ)
    (hp : ∀ y, 0 ≤ p y) (hq : ∀ y, 0 ≤ q y) (hc : 0 ≤ c)
    (good : ∀ y, y ∉ bad → r y ≤ c * q y)
    (other : ∀ y, r y ≤ k * q y) :
    ∑ y, p y * r y ≤ c * ∑ y, p y * q y + k * ∑ y ∈ bad, p y * q y := by
  classical
  have per (y : Y) : p y * r y ≤
      c * (p y * q y) + (if y ∈ bad then k * (p y * q y) else 0) := by
    by_cases h : y ∈ bad
    · rw [if_pos h]
      exact (show p y * r y ≤ k * (p y * q y) by
        rw [mul_left_comm]
        exact mul_le_mul_of_nonneg_left (other y) (hp y)).trans
        (le_add_of_nonneg_left (mul_nonneg hc (mul_nonneg (hp y) (hq y))))
    · rw [if_neg h, add_zero, mul_left_comm]
      exact mul_le_mul_of_nonneg_left (good y h) (hp y)
  have aux := sum_le_sum (s := univ) (fun y _ => per y)
  simpa only [sum_add_distrib, ← sum_filter, filter_mem_eq_inter,
    univ_inter, ← mul_sum] using aux

#print axioms split
#print axioms exceptions
end PayoffSplit
