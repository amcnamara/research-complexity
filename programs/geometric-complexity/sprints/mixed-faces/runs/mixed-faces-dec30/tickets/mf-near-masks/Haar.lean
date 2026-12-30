import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace NearMasks.Haar
open Finset

/-- A signed payment on one label, conditional on any two prefixes. -/
theorem signed (f g a b c : ℝ) (hf : 0 ≤ f) (hg : 0 ≤ g)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) :
    (f-g)*(a-b)-(f+g)*c ≤ |f-g| * |a+b-c| := by
  have h : |f-g| ≤ f+g := abs_le.mpr ⟨by linarith, by linarith⟩
  have k : |a-b| ≤ a+b := abs_le.mpr ⟨by linarith, by linarith⟩
  have t : (f-g)*(a-b) ≤ |f-g| * |a-b| := by
    rw [← abs_mul]
    exact le_abs_self _
  have u := mul_le_mul_of_nonneg_left k (abs_nonneg (f-g))
  have v := mul_le_mul_of_nonneg_left (le_abs_self (a+b-c)) (abs_nonneg (f-g))
  linarith only [t, u, v, mul_le_mul_of_nonneg_right h hc]

/-- The two pairing integrands have the same conditional expectation,
including a zero cell (where the coefficient is defined to be zero). -/
theorem pair {ι : Type*} (s : Finset ι) (d : ι → ℝ) (p : ℝ) :
    (∑ i ∈ s, d i * (d i / p)) = (∑ i ∈ s, (d i)^2) / p ∧
    p * (∑ i ∈ s, (d i / p)^2) = (∑ i ∈ s, (d i)^2) / p := by
  simp only [div_eq_mul_inv, Finset.sum_mul, Finset.mul_sum]
  constructor
  · exact sum_congr rfl fun i _ => by ring
  · refine sum_congr rfl fun i _ => ?_
    by_cases h : p = 0
    · simp [h]
    · field_simp
      ring

/-- Local contribution from a block which may be the first success. -/
theorem block (s u v : ℝ) (hs : 0 < s) (hs1 : s ≤ 1)
    (hu : u ≤ 1/2) (hv : 0 ≤ v) (hv1 : v ≤ s) :
    s/8 ≤ (s*(1-u))^2/(s+(1-s)*v) := by
  have h : 0 < s+(1-s)*v := add_pos_of_pos_of_nonneg hs
    (mul_nonneg (by linarith) hv)
  apply (le_div_iff₀ h).2
  have ub : s+(1-s)*v ≤ 2*s := by nlinarith
  have lb : s/2 ≤ s*(1-u) := by nlinarith
  nlinarith only [mul_le_mul_of_nonneg_left ub hs.le,
    pow_le_pow_left₀ (by linarith : 0 ≤ s/2) lb 2]

/-- The weighted Cauchy inequality absorbs its own first factor. -/
theorem close (J C : ℝ) (hc : 0 ≤ C) (h : J^2 ≤ J*C) : J ≤ C := by
  by_contra! lt
  nlinarith only [h, mul_lt_mul_of_pos_left lt (hc.trans_lt lt)]

#print axioms signed
#print axioms pair
#print axioms block
#print axioms close
end NearMasks.Haar
