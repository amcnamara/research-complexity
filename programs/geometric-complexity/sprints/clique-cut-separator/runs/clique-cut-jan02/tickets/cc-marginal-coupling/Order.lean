import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MarginalOrder

/-- One flip changes the difference in the requested direction.
    Its cost splits into the fixed price and a common sign error. -/
theorem flip_price (p q u v τ : ℝ) (h : u + v = τ) :
    p*u + q*v = (p-q)/2 * (u-v) + τ*(p+q)/2 := by
  rw [← h]
  ring

/-- Of the two initial bit values one pays for half the absolute weight. -/
theorem orientation {E : Type*} [Fintype E] (b : E → ℝ) :
    (∑ i, |b i|) ≤ 2 * (∑ i, max (b i) 0) ∨
    (∑ i, |b i|) ≤ 2 * (∑ i, max (-b i) 0) := by
  have h : (∑ i, |b i|) = (∑ i, max (b i) 0) + (∑ i, max (-b i) 0) := by
    rw [← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro i _
    rcases le_total 0 (b i) with hi | hi
    · rw [abs_of_nonneg hi, max_eq_left hi, max_eq_right (neg_nonpos.mpr hi), add_zero]
    · rw [abs_of_nonpos hi, max_eq_right hi, max_eq_left (neg_nonneg.mpr hi), zero_add]
  by_contra! hh
  linarith

/-- The repair and discount at an actual corner force a strict comparison. -/
theorem outranks (bad high low err bill discount : ℝ)
    (hb : bad < 0) (hc : err ≤ bill / 2) (hd : bill ≤ 2 * discount)
    (hr : 0 ≤ bad + (high - low) + err - discount) : low < high := by
  linarith

/-- Equations on the two legal repairs and their union hold at the signed base. -/
theorem equation (base a b : ℝ) (ha : base + a = 0) (hb : base + b = 0)
    (hab : base + a + b = 0) : base = 0 := by linarith

#print axioms flip_price
#print axioms orientation
#print axioms outranks
#print axioms equation
end MarginalOrder
