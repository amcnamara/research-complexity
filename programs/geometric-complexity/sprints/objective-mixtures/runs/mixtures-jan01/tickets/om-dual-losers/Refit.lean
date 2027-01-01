import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DirectRefit
open Finset

/-- An affine bit, bounded on an entire segment, cannot take
different endpoint values at two internal points. -/
theorem digit (a b t u : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (ht : 0 < t) (ht' : t < 1)
    (hz : (1-t)*a+t*b = 0) :
    (1-u)*a+u*b = 0 := by
  have h₁ := mul_nonneg (sub_nonneg.mpr ht'.le) ha
  have h₂ := mul_nonneg ht.le hb
  have h₃ : a = 0 := (mul_eq_zero.mp (show (1-t)*a = 0 by linarith)).resolve_left
    (sub_ne_zero.mpr (ne_of_gt ht'))
  have h₄ : b = 0 := (mul_eq_zero.mp (show t*b = 0 by linarith)).resolve_left (ne_of_gt ht)
  rw [h₃, h₄]
  ring

/-- In the normalized cone a strict outside sign survives the diameter bound. -/
theorem strict (a g e s k : ℝ) (hs : 0 < s) (hs' : s ≤ 2)
    (h : a*s = -e) (he : 0 < e) (hk : k < e/2) (hgap : g ≤ a+k) : g < 0 := by
  have ha : a < 0 := by
    by_contra hn
    have := mul_nonneg (not_lt.mp hn) hs.le
    linarith
  have := mul_le_mul_of_nonpos_left hs' ha.le
  linarith

/-- The upper and lower caps force an integral label at endpoint bits. -/
theorem bits {I : Type*} (s : Finset I) (x : I → ℝ) (v m : ℝ)
    (hv : 0 ≤ v) (hm : v ≤ m)
    (lo : m - ∑ i ∈ s, x i ≤ v) (hi : ∀ i ∈ s, v ≤ m - x i) :
    ((∀ i ∈ s, x i = 0) → v = m) ∧ ((∃ i ∈ s, x i = m) → v = 0) := by
  constructor
  · intro h
    rw [sum_eq_zero h, sub_zero] at lo
    exact le_antisymm hm lo
  · rintro ⟨i, hi', h⟩
    have hu := hi i hi'
    rw [h, sub_self] at hu
    exact le_antisymm hu hv

/-- If either label forbids a bin, every mass in that bin is zero. -/
theorem forbidden {I : Type*} (s : Finset I) (x : I → ℝ)
    (hx : ∀ i ∈ s, 0 ≤ x i) (ht : ∑ i ∈ s, x i ≤ 0) :
    ∀ i ∈ s, x i = 0 := by
  intro i h
  exact le_antisymm ((single_le_sum hx h).trans ht) (hx i h)

/-- The product distribution has the required marginal capacities. -/
theorem capacity (p q y m : ℝ) (hp : 0 ≤ p) (hy : y ≤ m) :
    y*p*q + y*p*(1-q) ≤ m*p := by
  have := mul_le_mul_of_nonneg_right hy hp
  linarith

/-- Normalizing at a disjoint mask makes every tight-basis entry small. -/
theorem small (b c d e : ℝ) (hb : 0 ≤ b) (he : 0 < e)
    (hcost : (1+e)*b - e*d ≤ -e) (hc : c ≤ b) :
    1 ≤ d ∧ c/d ≤ e := by
  have hx := mul_nonneg he.le hb
  have h : 1 ≤ d := by
    apply le_of_mul_le_mul_left _ he
    linarith
  exact ⟨h, (div_le_iff₀ (by linarith : 0 < d)).mpr (by linarith)⟩

/-- A common threshold creates a rectangle that avoids all small entries. -/
theorem threshold (u v t m : ℝ) (ht : 0 < t) (hm : 0 < m)
    (hu : t ≤ u) (hv : t/m ≤ v) : t*t/m ≤ u*v := by
  rw [mul_div_assoc]
  exact mul_le_mul hu hv (div_nonneg ht.le hm.le) (le_trans ht.le hu)

#print axioms digit
#print axioms strict
#print axioms bits
#print axioms forbidden
#print axioms capacity
#print axioms small
#print axioms threshold
end DirectRefit
