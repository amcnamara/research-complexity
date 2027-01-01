import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixtureCover

/-- Common contacts have a nonzero weight somewhere on the pattern. -/
theorem obstruction {I J : Type} [Fintype I] [Fintype J]
    (a t : I → ℝ) (b u : J → ℝ)
    (ha : ∀ i, 0 ≤ a i) (ht : ∀ i, 0 ≤ t i)
    (hb : ∀ j, 0 ≤ b j) (hu : ∀ j, 0 < u j) (mass : ∃ j, 0 < b j) :
    0 < (∑ i, a i * t i) + ∑ j, b j * u j := by
  obtain ⟨j, hj⟩ := mass
  apply add_pos_of_nonneg_of_pos
  · exact Finset.sum_nonneg fun i _ => mul_nonneg (ha i) (ht i)
  · exact Finset.sum_pos' (fun k _ => mul_nonneg (hb k) (hu k).le)
      ⟨j, Finset.mem_univ _, mul_pos hj (hu j)⟩

/-- At a matched face a scaled signed triangle is optimal precisely at
    the base with the three signed coordinates saturated. -/
theorem contact (w x y z a : ℝ) (ha : 0 < a)
    (hw : w ≤ 1) (hx : x ≤ w) (hy : y ≤ w) (hz : z ≤ w) :
    a * (5/2) ≤ a * (x + y + z - w/2) ↔
      w = 1 ∧ x = 1 ∧ y = 1 ∧ z = 1 := by
  rw [mul_le_mul_left ha]
  constructor
  · intro h
    refine ⟨?_, ?_, ?_, ?_⟩ <;> linarith
  · rintro ⟨rfl, rfl, rfl, rfl⟩
    norm_num

/-- Product signs are globally consistent on a single triangle. -/
theorem balanced (i j k : ℝ) (hi : i^2 = 1) (hj : j^2 = 1) (hk : k^2 = 1) :
    (i*j)*(i*k)*(j*k) = 1 := by
  calc
    _ = i^2 * j^2 * k^2 := by ring
    _ = 1 := by rw [hi, hj, hk]; norm_num

/-- Relative signs on two edges determine the third. -/
theorem complete (x y z : ℝ) (hx : x^2 = 1) (hy : y^2 = 1)
    (h : x*y*z = 1) : x*y = z := by
  calc
    _ = x*y*(x*y*z) := by rw [h, mul_one]
    _ = x^2*y^2*z := by ring
    _ = z := by rw [hx, hy]; ring

/-- A positive rectangle has one charge per factor however many zero
    or extra repeated column copies there may be. -/
theorem price (rows cols width : ℝ) (hc : 0 < cols)
    (h : rows * (cols/4) ≤ width * (5*cols/8)) :
    2 * rows ≤ 5 * width := by
  apply le_of_mul_le_mul_right _ hc
  linarith

#print axioms obstruction
#print axioms contact
#print axioms balanced
#print axioms complete
#print axioms price

end MixtureCover
