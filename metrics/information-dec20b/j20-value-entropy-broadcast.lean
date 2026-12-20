import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace EntropyBroadcast
open Finset

theorem translate {ι : Type*} [Fintype ι] (p c q : ι → ℝ)
    (hp : ∑ i, p i = 1) (b : ℝ) :
    b + (∑ i, p i*q i) + ∑ i, p i*(c i-b-q i) = ∑ i, p i*c i := by
  simp_rw [mul_sub, sum_sub_distrib]
  rw [← sum_mul, hp]
  ring

/-- Unnormalized quartic density f, its first two derivatives and curvature. -/
theorem curvature (d x : ℝ) (h : x^2 < d) :
    (-4*x*(d-x^2))^2 / ((d-x^2)^2) - (12*x^2 - 4*d)
       = 4*(d+x^2) := by
  have hn := ne_of_gt (sub_pos.mpr h)
  field_simp
  ring

/-- Directional score with covariance at most the matching quadratic form. -/
theorem conditionalBound (a v loss : ℝ) (hl : 0 ≤ loss)
    (hv : v ≤ a) (hcs : a^2 ≤ loss*v) : a ≤ loss := by
  by_contra! h
  have hpos := hl.trans_lt h
  have h1 := mul_le_mul_of_nonneg_left hv hl
  have h2 := mul_lt_mul_of_pos_right h hpos
  nlinarith

/-- Triangle inequality in the inverse-matrix norm charges the derivative error. -/
theorem transfer (t a b : ℝ) (ht : 1 ≤ t) (ha : t ≤ a^2)
    (hb : 0 ≤ b) (he : a ≤ b + 1/2) (hp : 0 ≤ a) :
    t/4 ≤ b^2 := by
  have h1 : 1 ≤ a := by nlinarith
  have h2 : a/2 ≤ b := by linarith
  nlinarith

#print axioms translate
#print axioms curvature
#print axioms conditionalBound
#print axioms transfer
end EntropyBroadcast
