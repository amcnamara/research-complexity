import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace RadialSection

theorem recover (w e mass minimum reduced : ℝ)
    (he : e ≠ 0) (hm : mass = -minimum * e) (hr : reduced = w - minimum) :
    reduced - mass/e = w := by
  rw [hr, hm]
  field_simp
  ring

theorem reading (x y a b : ℝ) (pos : 0 < a) :
    0 ≤ x - y/a*b ↔ 0 ≤ a*x - b*y := by
  rw [← mul_nonneg_iff_of_pos_left pos]
  have h : a*(x - y/a*b) = a*x - b*y := by field_simp; ring
  rw [h]

theorem size (f x n : ℝ) (hfn : f ≤ n^4) (hxn : x ≤ n^4)
    (hf : 0 ≤ f) (hx : 0 ≤ x) : 2*f*x ≤ 2*n^8 := by
  have hh := mul_le_mul hfn hxn hx (hf.trans hfn)
  nlinarith

theorem prefixSign (target guess err C H : ℝ)
    (hc : 0 < C) (hh : H < C) (he : C * |err| ≤ H)
    (hform : target = guess + err) (ht : 0 ≤ target)
    (int : guess ≤ -1 ∨ 1 ≤ guess) : 1 ≤ guess := by
  rcases int with h|h
  · have h1 : 1 ≤ err := by linarith
    have hl := mul_le_mul_of_nonneg_left (h1.trans (le_abs_self err)) hc.le
    linarith
  · exact h

theorem sign (raw prod digit scale err : ℝ)
    (hp : 0 < prod) (hs : 0 < scale) (hd : 1 ≤ digit)
    (h : prod*raw = scale*digit + err) (he : |err| < scale) :
    0 < raw := by
  have hlo := (abs_lt.mp he).1
  apply pos_of_mul_pos_right _ hp.le
  nlinarith

#print axioms recover
#print axioms reading
#print axioms size
#print axioms prefixSign
#print axioms sign
end RadialSection
