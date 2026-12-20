import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

open Finset
namespace FitCost

theorem charge {α : Type*} [Fintype α] (p e c d : α → ℝ)
    (err cap D tail : ℝ)
    (prob : ∀ i, 0 ≤ p i) (mass : ∑ i, p i = 1)
    (ind : ∀ i, d i ≤ e i + c i + tail) (ht : 0 ≤ tail)
    (raw : D ≤ err + ∑ i, p i * d i) (bounded : D ≤ cap) :
    D ≤ min cap (err + ∑ i, p i * (e i + c i)) + tail := by
  rw [← min_add_add_right]
  apply le_min (by linarith)
  have h : ∑ i, p i * d i ≤ ∑ i, p i * (e i + c i + tail) :=
    sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (ind i) (prob i)
  simp only [mul_add, sum_add_distrib, ← sum_mul, mass, one_mul] at h ⊢
  linarith

theorem mix {α : Type*} [Fintype α] (p c d : α → ℝ)
    (D cost tail δ : ℝ) (prob : ∀ i, 0 ≤ p i) (mass : ∑ i, p i = 1)
    (fit : D ≤ δ + ∑ i, p i * d i)
    (ind : ∀ i, d i ≤ c i + tail)
    (budget : ∑ i, p i * c i ≤ cost + δ) :
    D ≤ cost + tail + 2 * δ := by
  have h : ∑ i, p i * d i ≤ ∑ i, p i * (c i + tail) :=
    sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (ind i) (prob i)
  simp only [mul_add, sum_add_distrib, ← sum_mul, mass, one_mul] at h
  linarith

#print axioms charge
#print axioms mix
end FitCost
