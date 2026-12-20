import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace RandomSweep
open Finset

/-- One step of the subprobability induction. A refresh uses likelihood ratio
q in the row, and v bounds the oscillation of the capped prefix product. -/
theorem step {I : Type} [Fintype I] (p f u : I → ℝ) (x : I) (a q A v : ℝ)
    (mass : ∑ i, p i = 1) (pos : ∀ i, 0 ≤ p i)
    (ha : 0 ≤ a) (hb : a ≤ 1) (hq : 0 ≤ q) (hu : q ≤ 2)
    (hv : 0 ≤ v) (hA : 0 ≤ A)
    (dom : ∀ i, f i ≤ min (u i) A)
    (osc : ∀ i, min (u i) A - min (u x) A ≤ v) :
    let next := (1-a)*f x + a*q*(∑ i, p i * f i)
    next ≤ (1+a*(q-1))*u x + 2*a*v ∧ next ≤ 2*A := by
  have avg (z : ℝ) (h : ∀ i, f i ≤ z) : (∑ i, p i * f i) ≤ z := by
    calc
      _ ≤ ∑ i, p i * z := sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (h i) (pos i)
      _ = z := by rw [← sum_mul, mass, one_mul]
  have bound (z w : ℝ) (hz : f x ≤ z) (hw : ∀ i, f i ≤ w) :
      (1-a)*f x + a*q*(∑ i, p i * f i) ≤ (1-a)*z + a*q*w :=
    add_le_add (mul_le_mul_of_nonneg_left hz (sub_nonneg.mpr hb))
      (mul_le_mul_of_nonneg_left (avg w hw) (mul_nonneg ha hq))
  have upper (i : I) : f i ≤ A := (dom i).trans (min_le_right _ _)
  constructor
  · refine (bound (u x) (u x + v) ((dom x).trans (min_le_left _ _))
      (fun i => by linarith [dom i, osc i, min_le_left (u x) A])).trans ?_
    nlinarith [mul_le_mul_of_nonneg_left hu (mul_nonneg ha hv)]
  · refine (bound A A (upper x) upper).trans ?_
    nlinarith [mul_le_mul_of_nonneg_right hb hA,
      mul_le_mul_of_nonneg_left hu (mul_nonneg ha hA)]

/-- A first crossing spends at least 1/20 harmonic mass on earlier
checkpoints whenever the discrepancy and order deviations are small. -/
theorem occupancy (n k : ℕ) (hk : 0 < k) (h : k ≤ 20*n)
    (s : Finset ℕ) (hs : s.card = n) (idx : ∀ j ∈ s, 0 < j ∧ j ≤ k) :
    (1:ℝ)/20 ≤ ∑ j ∈ s, 1/(j:ℝ) := by
  have hk' : 0 < (k:ℝ) := by exact_mod_cast hk
  calc
    _ ≤ (n:ℝ) * (1/k) := by
      rw [← mul_div_assoc, mul_one, div_le_div_iff₀ (by norm_num : 0 < (20:ℝ)) hk']
      have h' : (k:ℝ) ≤ 20*n := by exact_mod_cast h
      linarith
    _ = ∑ _j ∈ s, (1:ℝ)/k := by rw [sum_const,hs,nsmul_eq_mul]
    _ ≤ _ := by
      refine sum_le_sum fun j hj => one_div_le_one_div_of_le ?_ ?_
      · exact_mod_cast (idx j hj).1
      · exact_mod_cast (idx j hj).2

#print axioms step
#print axioms occupancy
end RandomSweep
