import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace ShiftPlacement

/-- For selected columns x and y, the budget b can depend on the target
column. All three weights are independent of the row coordinates x, y. -/
theorem pair (c d b : ℝ) (hb : 3 * (|c| + |d|) ≤ b) :
    ∃ u v w : ℝ, 0 ≤ u ∧ 0 ≤ v ∧ 0 ≤ w ∧ u + v + w = b ∧
      ∀ δ x y : ℝ, |x| ≤ δ → |y| ≤ δ →
        0 ≤ δ + x ∧ 0 ≤ δ + y ∧ 0 ≤ δ - (x+y)/2 ∧
        (δ+x)*u + (δ+y)*v + (δ-(x+y)/2)*w = δ*b + c*x + d*y := by
  let h := (b-c-d)/4
  have hx := le_abs_self c
  have hy := le_abs_self d
  have hx' := neg_le_abs c
  have hy' := neg_le_abs d
  refine ⟨c+h, d+h, 2*h, ?_, ?_, ?_, ?_, ?_⟩
  · unfold h
    linarith
  · unfold h
    linarith
  · unfold h
    linarith [abs_nonneg c, abs_nonneg d]
  · unfold h
    ring
  · intro δ x y px py
    obtain ⟨xl, xr⟩ := abs_le.mp px
    obtain ⟨yl, yr⟩ := abs_le.mp py
    refine ⟨by linarith, by linarith, by linarith, ?_⟩
    unfold h
    ring

theorem number (p : ℕ) :
    p ≤ 4*p/3 ∧ 4*p/3 + (4*p/3 + 1)/2 ≤ 2*p := by
  omega

/-- For one oriented mismatch f*g, reserve the rectangle l*r.
The reverse orientation uses its own unchanged summand. -/
theorem reserve (f g l r : ℝ) (fl : 0 ≤ l) (gr : 0 ≤ r) (lf : l ≤ f) (rg : r ≤ g) :
    0 ≤ (f-l)*g ∧ 0 ≤ l*(g-r) ∧ (f-l)*g + l*(g-r) + l*r = f*g :=
  ⟨mul_nonneg (sub_nonneg.mpr lf) (gr.trans rg),
    mul_nonneg fl (sub_nonneg.mpr rg), by ring⟩

/-- If a body translated by z has support at most t in either direction
before translation, it cannot contain both evaluations q and -q. -/
theorem omitted (q z t : ℝ) (gap : t < q) :
    ¬ (q ≤ z + t ∧ z - t ≤ -q) := by
  rintro ⟨hp, hm⟩
  linarith

#print axioms pair
#print axioms number
#print axioms reserve
#print axioms omitted

end ShiftPlacement
