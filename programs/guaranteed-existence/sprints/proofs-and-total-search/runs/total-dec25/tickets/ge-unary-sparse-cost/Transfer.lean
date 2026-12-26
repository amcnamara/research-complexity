import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace RoutingTransfer
open Finset

def node (A h i : ℕ) := i + A*i^2/h

-- No loss in the denominator of any Lagrange factor, even after rounding.
theorem spacing (A h i j : ℕ) (hh : 0 < h) (hij : i < j) :
    h * node A h i + A*j^2 ≤ h * node A h j + A*i^2 := by
  have hi := Nat.div_mul_le_self (A*i^2) h
  have hj := Nat.lt_mul_div_succ (A*j^2) hh
  have hs := Nat.mul_le_mul_left h (show i+1 ≤ j from hij)
  unfold node
  nlinarith

-- Sum of all noncentral interpolation costs relative to the central weight.
theorem nearEndpoint {ι : Type*} (s : Finset ι) (w inv : ι → ℝ)
    (center b r : ℝ) (hb : 0 ≤ b) (hr : 0 ≤ r) (hc : 0 ≤ center)
    (central : center ≤ Real.exp b)
    (recips : ∑ i ∈ s, inv i ≤ 2*b)
    (weights : ∀ i ∈ s, |w i| ≤ center * Real.exp r * inv i) :
    center + ∑ i ∈ s, |w i| ≤ Real.exp (3*b+r) := by
  have he := Real.exp_pos r
  have h1 : 1 ≤ Real.exp r := by simpa using Real.exp_le_exp.mpr hr
  calc
    _ ≤ center + ∑ i ∈ s, center * Real.exp r * inv i :=
      add_le_add_left (sum_le_sum weights) _
    _ ≤ center + center * Real.exp r * (2*b) := by
      rw [← mul_sum]
      exact add_le_add_left (mul_le_mul_of_nonneg_left recips (mul_nonneg hc he.le)) _
    _ ≤ center * Real.exp r * (2*b+1) := by nlinarith [mul_nonneg hc (sub_nonneg.mpr h1)]
    _ ≤ Real.exp b * Real.exp r * Real.exp (2*b) :=
      mul_le_mul (mul_le_mul_of_nonneg_right central he.le)
        (Real.add_one_le_exp _) (by positivity) (by positivity)
    _ = _ := by rw [← Real.exp_add, ← Real.exp_add]; congr 1; ring

-- An arbitrary normalized moment spectrum need not satisfy this estimate.
-- Apply it to signed displacements of integer-slice weights.
theorem perturb {ι : Type*} (s : Finset ι) (w v f : ι → ℝ) (t cap : ℝ)
    (ht : ∑ i ∈ s, |w i - v i| ≤ t) (hf : ∀ i ∈ s, |f i| ≤ cap) :
    (∑ i ∈ s, w i * f i ^ 2) ≤ (∑ i ∈ s, v i * f i ^ 2) + t * cap ^ 2 := by
  rw [← sub_le_iff_le_add', ← sum_sub_distrib]
  calc
    _ ≤ ∑ i ∈ s, |w i - v i| * cap ^ 2 := by
      refine sum_le_sum (fun i hi => ?_)
      rw [← sub_mul]
      apply mul_le_mul (le_abs_self _) _ (sq_nonneg _) (abs_nonneg _)
      rw [← sq_abs]
      exact pow_le_pow_left₀ (abs_nonneg _) (hf i hi) _
    _ ≤ _ := by rw [← sum_mul]; exact mul_le_mul_of_nonneg_right ht (sq_nonneg _)

#print axioms spacing
#print axioms nearEndpoint
#print axioms perturb
end RoutingTransfer
