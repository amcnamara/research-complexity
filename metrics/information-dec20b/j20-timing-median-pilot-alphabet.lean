import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset
namespace PilotAlphabet

theorem miss (p q u : ℝ) (hq : 0 < q) (hu : 0 ≤ u) (h : u ≤ 1) :
    q*(p/(2*q)) + (1/2)*(u*p) = ((1+u)/2)*p ∧ (1+u)/2 ∈ Set.Icc (0:ℝ) 1 := by
  constructor
  · field_simp
    ring
  · constructor <;> linarith

theorem coordinate {ι κ : Type*} (S : Finset ι) (A : Finset κ)
    (x : ι → κ → ℝ) (j : ι → κ) (mem : ∀ i ∈ S, j i ∈ A)
    (d : ι → ℝ) (hd : ∀ i ∈ S, 1/2 ≤ d i) :
    (∑ i ∈ S, (x i (j i)/d i)^2) ≤
      4 * ∑ i ∈ S, ∑ r ∈ A, (x i r)^2 := by
  rw [mul_sum]
  apply sum_le_sum
  intro i hi
  have single := single_le_sum (f := fun r => (x i r)^2)
    (fun r _ => sq_nonneg (x i r)) (mem i hi)
  have di := hd i hi
  have dp : 0 < d i := by linarith
  rw [div_pow, div_le_iff₀ (sq_pos_of_pos dp)]
  have pos : 0 ≤ ∑ r ∈ A, (x i r)^2 := le_trans (sq_nonneg _) single
  have dd : 1 ≤ 4*(d i)^2 := by nlinarith
  refine single.trans ?_
  have h := mul_le_mul_of_nonneg_right dd pos
  rw [one_mul, mul_right_comm] at h
  exact h

#print axioms miss
#print axioms coordinate
end PilotAlphabet
