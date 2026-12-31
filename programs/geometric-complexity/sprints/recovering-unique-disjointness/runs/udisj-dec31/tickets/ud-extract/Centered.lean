import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace UdisjExtract
open Finset

variable {B I J V : Type} [AddCommGroup V] [Module ℝ V]

/-- Simultaneous tightening described by one maximum witness for each
    inequality. The contracted columns stay in the original affine hull. -/
theorem recenter (f : I → V →ₗ[ℝ] ℝ) (v : B → V) (x d : V)
    (t : ℝ) (ht : 0 < t) :
    (∀ i, ∃ b, f i (x + t • d) ≤ f i (x + t • v b)) ↔
    (∀ i, ∃ b, f i d ≤ f i (v b)) := by
  have cancel (a b : ℝ) : t * a ≤ t * b ↔ a ≤ b :=
    ⟨fun h => le_of_mul_le_mul_left h ht, fun h => mul_le_mul_of_nonneg_left h ht.le⟩
  simp only [map_add, map_smul, smul_eq_mul, add_le_add_iff_left, cancel]

/-- At the selected columns each copy had a common preimage.
    Summing all the tightened right sides cancels the changing scales. -/
theorem frozen [Fintype J] (f : I → V →ₗ[ℝ] ℝ) (g : I → ℝ)
    (y a : J → V) (s t : J → ℝ)
    (total : ∑ j, s j = ∑ j, t j)
    (h : ∀ j i, f i (y j) - s j * g i ≤ f i (a j) - t j * g i) :
    ∀ i, f i (∑ j, y j - ∑ j, a j) ≤ 0 := by
  intro i
  have hsum := sum_le_sum (s := univ) (fun j _ => h j i)
  rw [sum_sub_distrib, sum_sub_distrib, ← sum_mul, ← sum_mul, total] at hsum
  rw [map_sub, map_sum, map_sum]
  linarith

/-- The forward direction of (16) after summing the physically balanced
    multipliers, with caps evaluated in the actual presentation. -/
theorem forward [Fintype I] [Fintype B] (row : I → ℝ) (col add target : B → ℝ)
    (τ : ℝ) (balance : ∑ i, row i = ∑ b, col b)
    (feasible : ∀ b, add b + target b ≤ col b)
    (loss : τ < ∑ b, target b) :
    τ < (∑ i, row i) - ∑ b, add b := by
  have h := sum_le_sum (s := univ) (fun b _ => feasible b)
  rw [sum_add_distrib] at h
  linarith

/-- The logical XOR product is an affine reading of the physical pairs. -/
theorem xorProduct (x y h : ℝ) (bit : h^2 = h) :
    (x + h - 2*x*h)*(y + h - 2*y*h) =
      ((x+h-2*x*h)+(y+h-2*y*h)-(x+y-2*x*y))/2 := by
  linear_combination (1-2*x)*(1-2*y)*bit

#print axioms recenter
#print axioms frozen
#print axioms forward
#print axioms xorProduct
end UdisjExtract
