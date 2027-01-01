import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace LocalGuard

/-- A max with equal increments on the two arms transports that increment. -/
theorem translate (x y s : ℝ) : max (x+s) (y+s) = max x y + s := by
  rcases le_total x y with h|h
  · rw [max_eq_right (add_le_add_right h s), max_eq_right h]
  · rw [max_eq_left (add_le_add_right h s), max_eq_left h]

/-- Nonnegativity on the whole line forces a constant increment. -/
theorem flat (x a : ℝ) (h : ∀ t : ℝ, 0 ≤ x + t*a) : a = 0 := by
  by_contra ha
  have e := h ((-x-1)/a)
  rw [div_mul_cancel₀ _ ha] at e
  linarith

/-- At the first exit a strict outside gap closes. This is the
    multiplication step in the section argument. -/
theorem exit {x v t : ℝ} (hv : v < 0) (ht : t ≤ x/(-v)) :
    0 ≤ x+t*v := by
  have := (le_div_iff₀ (neg_pos.mpr hv)).mp ht
  linarith

theorem equality {x v : ℝ} (hv : v < 0) :
    x + (x/(-v))*v = 0 := by
  have h := div_mul_cancel₀ x (neg_pos.mpr hv).ne'
  linarith

/-- If the peak coordinate is negative, every singleton and pair
    coordinate is negative. The added gate tests height exactly. -/
theorem protect {l v a : ℝ} (h : l < 0) (hv : v ≤ l) :
    max a (2*max v 0 - max l 0) = max a 0 := by
  rw [max_eq_right (le_trans hv h.le), max_eq_right h.le]
  ring_nf

theorem off {l v : ℝ} (h : 0 ≤ l) :
    max l 0 - l = 0 ∧
    max (v+2*(max l 0 - l)) 0 - max v 0 = 0 := by
  rw [max_eq_left h]
  simp

theorem onBand {v : ℝ} (h : 0 < v) (hv : v < 1) :
    let l : ℝ := -1
    let y := -2+v
    let t := max l 0 - l
    t = 1 ∧ max (y + 2*t) 0 - max y 0 = v := by
  dsimp
  rw [max_eq_right (by norm_num : (-1 : ℝ) ≤ 0),
      max_eq_left (by linarith : (0 : ℝ) ≤ -2+v+2*(0- -1)),
      max_eq_right (by linarith : -2+v ≤ 0)]
  constructor <;> ring

#print axioms translate
#print axioms flat
#print axioms exit
#print axioms equality
#print axioms protect
#print axioms off
#print axioms onBand
end LocalGuard
