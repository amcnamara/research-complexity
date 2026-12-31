import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Adjacent

noncomputable def pos (x : ℝ) : ℝ := max x 0

theorem split (x : ℝ) : pos x - pos (-x) = x := by
  unfold pos
  rcases le_total 0 x with h|h
  · rw [max_eq_left h, max_eq_right (neg_nonpos.mpr h), sub_zero]
  · rw [max_eq_right h, max_eq_left (neg_nonneg.mpr h), zero_sub, neg_neg]

/-- The two closing hinges work at every real wall parameter. -/
theorem close (t v u : ℝ) :
    let r := max (pos (t + v) - pos t) u
    r + pos (v - r - pos t) + pos (-r - pos (-t)) = max (max v 0) u := by
  intro r
  have ru : u ≤ r := le_max_right _ _
  have rp : pos (t + v) - pos t ≤ r := le_max_left _ _
  have lo : 0 ≤ pos (t + v) := le_max_right _ _
  have hi : t + v ≤ pos (t + v) := le_max_left _ _
  have s := split t
  rcases le_total 0 t with h|h
  · have p : pos t = t := max_eq_left h
    have n : pos (-t) = 0 := max_eq_right (neg_nonpos.mpr h)
    have c : pos (v - r - pos t) = 0 := max_eq_right (by linarith)
    rw [c, add_zero, n, sub_zero]
    have rv : v ≤ r := by linarith
    have bound : r ≤ max (max v 0) u := by
      apply max_le _ (le_max_right _ _)
      rcases le_total 0 (t + v) with h'|h'
      · rw [show pos (t + v) = t + v from max_eq_left h', p]
        linarith [le_max_left (max v 0) u, le_max_left v 0]
      · rw [show pos (t + v) = 0 from max_eq_right h', p]
        linarith [le_max_left (max v 0) u, le_max_right v 0]
    rcases le_total 0 r with hr|hr
    · rw [show pos (-r) = 0 from max_eq_right (neg_nonpos.mpr hr), add_zero]
      exact le_antisymm bound (max_le (max_le rv hr) ru)
    · rw [show pos (-r) = -r from max_eq_left (neg_nonneg.mpr hr), add_neg_cancel]
      exact le_antisymm (le_trans (le_max_right v 0) (le_max_left _ _))
        (max_le (max_le (rv.trans hr) le_rfl) (ru.trans hr))
  · have p : pos t = 0 := max_eq_right h
    have c : pos (-r - pos (-t)) = 0 := max_eq_right (by linarith)
    rw [c, add_zero, p, sub_zero]
    have rn : 0 ≤ r := by linarith
    have bound : r ≤ max (max v 0) u := by
      apply max_le _ (le_max_right _ _)
      rw [p, sub_zero]
      exact le_trans (max_le_max_right 0 (show t + v ≤ v by linarith)) (le_max_left _ _)
    rcases le_total v r with hr|hr
    · rw [show pos (v - r) = 0 from max_eq_right (sub_nonpos.mpr hr), add_zero]
      exact le_antisymm bound (max_le (max_le hr rn) ru)
    · rw [show pos (v - r) = v - r from max_eq_left (sub_nonneg.mpr hr)]
      have eq : r + (v - r) = v := by ring
      rw [eq]
      exact le_antisymm (le_trans (le_max_left v 0) (le_max_left _ _))
        (max_le (max_le le_rfl (rn.trans hr)) (ru.trans hr))

/-- On parallel segments about opposite centers a linear function plus
one hinge through the origin has equal second differences. -/
theorem opposite (z w a b : ℝ) :
    ((a+b) + pos (z+w)) + ((a-b) + pos (z-w)) - 2*(a + pos z) =
    ((-a+b) + pos (-z+w)) + ((-a-b) + pos (-z-w)) - 2*(-a + pos (-z)) := by
  have e := split (z+w)
  have f := split (z-w)
  rw [show -z+w = -(z-w) by ring, show -z-w = -(z+w) by ring]
  linarith [split z]

theorem even_sq (x : ℝ) : (pos x + pos (-x))^2 = x^2 := by
  unfold pos
  rcases le_total 0 x with h|h
  · rw [max_eq_left h, max_eq_right (neg_nonpos.mpr h), add_zero]
  · rw [max_eq_right h, max_eq_left (neg_nonneg.mpr h), zero_add, neg_sq]

/-- Test the even part of a directional function on both coordinate
axes and both diagonals. A single hinge cannot give two nonzero bends. -/
theorem twoBends (x y c d : ℝ)
    (hx : pos x + pos (-x) = c) (hy : pos y + pos (-y) = d)
    (hp : pos (x+y) + pos (-(x+y)) = c+d)
    (hm : pos (x-y) + pos (-(x-y)) = c+d) :
    c = 0 ∨ d = 0 := by
  have h₁ := even_sq (x+y)
  have h₂ := even_sq (x-y)
  rw [hp] at h₁
  rw [hm] at h₂
  have h : x*y = 0 := by linarith
  rcases mul_eq_zero.mp h with e|e
  · left
    rw [← hx, e]
    simp [pos]
  · right
    rw [← hy, e]
    simp [pos]

#print axioms close
#print axioms opposite
#print axioms twoBends

end Adjacent
