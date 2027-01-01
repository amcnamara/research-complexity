import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Strict chord calculation for the slot geometry. -/
namespace MixtureGrid
open Finset

theorem crossCoordinate (u v u' v' t : ℝ)
    (h : u + t * (v-u) = u' + t * (v'-u')) :
    v-u' = (1-t) * (v-u) + t * (v'-u') := by
  linarith

theorem strictChord {ι : Type*} (s : Finset ι) (d e : ι → ℝ)
    (heq : ∑ i ∈ s, (d i)^2 = ∑ i ∈ s, (e i)^2)
    (hne : ∃ j ∈ s, d j ≠ e j) (t : ℝ) (ht : 0 < t) (ht' : t < 1) :
    ∑ i ∈ s, ((1-t)*d i + t*e i)^2 < ∑ i ∈ s, (d i)^2 := by
  have hid (i : ι) :
      ((1-t)*d i + t*e i)^2 =
        (1-t)*(d i)^2 + t*(e i)^2 - t*(1-t)*(d i - e i)^2 := by ring
  have hpos : 0 < ∑ i ∈ s, (d i - e i)^2 := by
    obtain ⟨j, hj, hh⟩ := hne
    exact sum_pos' (fun i _ => sq_nonneg _) ⟨j, hj, sq_pos_of_ne_zero (sub_ne_zero.mpr hh)⟩
  simp only [hid, sum_sub_distrib, sum_add_distrib, ← mul_sum, ← heq]
  linarith [mul_pos (mul_pos ht (sub_pos.mpr ht')) hpos]

theorem twoCoincidences (u v u' v' s t : ℝ) (hst : s ≠ t)
    (hs : u + s * (v-u) = u' + s * (v'-u'))
    (ht : u + t * (v-u) = u' + t * (v'-u')) :
    u = u' ∧ v = v' := by
  have h : (s-t) * ((v-u) - (v'-u')) = 0 := by linarith
  have hd := sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_left (sub_ne_zero.mpr hst))
  rw [hd] at hs
  constructor <;> linarith

theorem slotLoss {ι : Type*} [DecidableEq ι] (s : Finset ι)
    (i : ι) (hi : i ∈ s) (hits : ι → ℝ)
    (hoff : ∀ j ∈ s, j ≠ i → hits j = 1 ∨ hits j = 2) :
    ∑ j ∈ s, (hits j - 1) * (hits j - 2) / 2 =
        (hits i - 1) * (hits i - 2) / 2 := by
  apply sum_eq_single_of_mem i hi
  intro j hj hji
  rcases hoff j hj hji with h | h <;> rw [h] <;> ring

#print axioms crossCoordinate
#print axioms strictChord
#print axioms twoCoincidences
#print axioms slotLoss
end MixtureGrid
