import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TreeMenu
open Finset

/-- A single sign lowered to -1 on any marked region dominates
the appropriate per-component expectations in the needed direction. -/
theorem common_test {I : Type*} (s : Finset I) (p : I → ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (bad : I → Bool)
    (g : ℝ) (hg : -1 ≤ g) :
    (if ∃ i ∈ s, bad i = true then (-1 : ℝ) else g) * (∑ i ∈ s, p i)
    ≤ ∑ i ∈ s, (if bad i then 0 else g*p i) := by
  classical
  rw [mul_sum]
  apply sum_le_sum
  intro i hi
  by_cases h : bad i = true
  · rw [if_pos (show ∃ i ∈ s, bad i = true from ⟨i,hi,h⟩), if_pos h]
    linarith [hp i hi]
  · rw [if_neg h]
    apply mul_le_mul_of_nonneg_right _ (hp i hi)
    split
    · exact hg
    · exact le_rfl

theorem target_charge {I : Type*} (s : Finset I) (bad : I → Bool)
    (g q : ℝ) (hg : g ≤ 1) (hq : 0 ≤ q) :
    g*q - (if ∃ i ∈ s, bad i = true then (-1 : ℝ) else g)*q
      ≤ 2*(∑ i ∈ s, if bad i then q else 0) := by
  classical
  have hnon : ∀ i ∈ s, (0 : ℝ) ≤ (if bad i then q else 0) := by
    intro i _
    split <;> linarith
  split
  · next h =>
      obtain ⟨j,hj,hb⟩ := h
      have aux := single_le_sum hnon hj
      rw [if_pos hb] at aux
      linarith [mul_le_mul_of_nonneg_right hg hq]
  · linarith [sum_nonneg hnon]

theorem nuclear_product (a b u v t : ℝ) (ha : 0 < a) (hb : 0 < b)
    (hv : 0 ≤ v) (ht : 0 ≤ t) (left : u*b ≤ t*a)
    (right : v*a ≤ t*b) : u*v ≤ t^2 := by
  have h := mul_le_mul left right (mul_nonneg hv ha.le) (mul_nonneg ht ha.le)
  apply le_of_mul_le_mul_right _ (mul_pos ha hb)
  linarith

/-- Evaluate the optimized threshold by multiplying away its denominator.
Here d is TV, b is the signal on the missed labels, u=1+alpha,
r=rank times the operator bound, s^2=u*r and t*s=2*u. -/
theorem optimal (d b u r s t : ℝ) (ht : 0 < t) (hs : 0 < s)
    (sq : s^2=u*r) (choice : t*s=2*u)
    (dual : b*t-4*u-r*t^2 ≤ 2*d*t) :
    b/2-2*s ≤ d := by
  have rt : t*r=2*s := by
    apply mul_right_cancel₀ hs.ne'
    linarith [congrArg (fun z : ℝ => z*r) choice]
  apply le_of_mul_le_mul_right _ ht
  linarith [congrArg (fun z : ℝ => z*t) rt]

#print axioms common_test
#print axioms target_charge
#print axioms nuclear_product
#print axioms optimal
end TreeMenu
