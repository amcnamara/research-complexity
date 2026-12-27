import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Preview
open Finset

/-- Centering the entropy contribution keeps the tail bound zero
    at zero divergence. Logarithms in this file are natural. -/
lemma centeredNonneg (x : ℝ) (p : 0 ≤ x) : 0 ≤ x * Real.log x - (x-1) := by
  rcases p.eq_or_lt with h|h
  · subst x
    simp
  have t := Real.log_le_sub_one_of_pos (inv_pos.mpr h)
  rw [Real.log_inv] at t
  have g := mul_le_mul_of_nonneg_left t h.le
  rw [mul_sub, mul_inv_cancel₀ h.ne', mul_one] at g
  linarith

/-- Finite density tail. q is the reference mass, L the likelihood
    ratio, and a the log threshold. Both measures have total mass one. -/
theorem tail {ι : Type} (s : Finset ι) (q L : ι → ℝ) (a : ℝ)
    (qp : ∀ i ∈ s, 0 ≤ q i) (lp : ∀ i ∈ s, 0 ≤ L i)
    (ref : ∑ i ∈ s, q i = 1) (law : ∑ i ∈ s, q i * L i = 1) :
    (a-1) * (∑ i ∈ s.filter (fun i => Real.log (L i) > a), q i * L i)
    ≤ ∑ i ∈ s, q i * L i * Real.log (L i) := by
  have each (i : ι) (hi : i ∈ s) :
      (if Real.log (L i) > a then (a-1) * (q i * L i) else 0)
      ≤ q i * L i * Real.log (L i) - q i * L i + q i := by
    split
    · rename_i gt
      have pos := qp i hi
      have ht := mul_le_mul_of_nonneg_left gt.le (mul_nonneg pos (lp i hi))
      linarith
    · have h := mul_nonneg (qp i hi) (centeredNonneg _ (lp i hi))
      linarith
  have total := sum_le_sum (s := s) (fun i hi => each i hi)
  rw [← sum_filter, ← mul_sum, sum_add_distrib, sum_sub_distrib, law, ref,
      sub_add_cancel] at total
  exact total

/-- Tangent bound for the comparison with conditionally independent
    arrays. The witness value v can depend on the whole execution. -/
theorem test (x v : ℝ) (hx : 0 ≤ x) (hv : 0 < v) :
    x * Real.log v + x - v ≤ x * Real.log x := by
  rcases hx.eq_or_lt with h|h
  · subst x
    simp [hv.le]
  have t := Real.log_le_sub_one_of_pos (div_pos hv h)
  rw [Real.log_div hv.ne' h.ne'] at t
  have g := mul_le_mul_of_nonneg_right t h.le
  rw [sub_mul, sub_mul, div_mul_cancel₀ _ h.ne', one_mul] at g
  linarith

#print axioms tail
#print axioms test
end Preview
