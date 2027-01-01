import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace Half
open Finset

-- Work on the finite partition defined by the common threshold.
-- Use twice, once with scores x and once with scores -x.
theorem forced {I : Type} [Fintype I] (w x : I → ℝ) (a : ℝ)
    (hw : ∀ i, 0 ≤ w i) (ha : 0 ≤ a)
    (side : (∀ i, 0 ≤ x i) ∨ (∀ i, x i ≤ 0))
    (granular : ∀ i, 0 < x i → 1 ≤ 2 * x i)
    (mean : ∑ i, w i * x i ≤ a) :
    (∑ i, w i * (if 0 < x i then (1 : ℝ) else 0)) ≤ 2 * a := by
  rcases side with pos | neg
  · apply le_trans _ (mul_le_mul_of_nonneg_left mean (show (0 : ℝ) ≤ 2 by linarith))
    rw [mul_sum]
    apply sum_le_sum
    intro i _
    rw [mul_left_comm]
    apply mul_le_mul_of_nonneg_left _ (hw i)
    split
    · next h => exact granular i h
    · linarith [pos i]
  · simp only [if_neg (not_lt.mpr (neg _)), mul_zero, sum_const_zero]
    linarith

-- p and n are probabilities of forced selection and forced exclusion.
-- Resolve zero-score ties by using the same fraction t in every tie.
theorem resolve (p n a : ℝ)
    (hp : p ≤ 2*a) (hn : n ≤ 2*(1-a)) :
    ∃ t b : ℝ, (0 ≤ t ∧ t ≤ 1) ∧ (0 ≤ b ∧ b ≤ 1) ∧
       2*a = p + (1-p-n)*t + b := by
  by_cases h : 2*a-1 ≤ p
  · exact ⟨0, 2*a-p, ⟨le_rfl, zero_le_one⟩, ⟨by linarith, by linarith⟩, by ring⟩
  have pos : 0 < 1-p-n := by linarith
  refine ⟨(2*a-1-p)/(1-p-n), 1, ⟨div_nonneg (by linarith) pos.le,
    (div_le_one pos).mpr (by linarith)⟩, ⟨zero_le_one, le_rfl⟩, ?_⟩
  rw [mul_div_cancel₀ _ pos.ne']
  ring

-- The width transfer combines one paid word and a nonnegative multiple
-- of an original deficit, both using the same row dictionary.
theorem interpolate (L d h u v loss : ℝ) (pos : 0 < d) (one : d ≤ 1) (hL : 0 ≤ L) :
    0 ≤ L*(1-d)/d ∧
    loss + L*(h-u) + (L*(1-d)/d)*(h-v) =
      loss + (L/d)*(h - (d*u+(1-d)*v)) := by
  refine ⟨div_nonneg (mul_nonneg hL (sub_nonneg.mpr one)) pos.le, ?_⟩
  field_simp
  ring

#print axioms forced
#print axioms resolve
#print axioms interpolate
end Half
