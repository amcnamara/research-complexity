import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace ConsistentCheck

/-- Split the quadratic score by complete pairs. A disagreement is
    charged to one half while integrating over the other half. -/
theorem boundary (t e f w : ℝ)
    (flip : (|t| ≤ w ∧ w < |t + (e + f)|) ∨ (w < |t| ∧ |t + (e + f)| ≤ w)) :
    abs (|t| - w) ≤ 2 * |e| ∨ abs (|t| - w) ≤ 2 * |f| := by
  have hh : abs (|t| - w) ≤ |e| + |f| := by
    have hu := abs_add_le t (e+f)
    have hl := abs_add_le (t+(e+f)) (-(e+f))
    rw [add_neg_cancel_right, abs_neg] at hl
    have h := abs_add_le e f
    rcases flip with ⟨h₁, h₂⟩ | ⟨h₁, h₂⟩
    · rw [abs_of_nonpos (sub_nonpos.mpr h₁)]
      linarith
    · rw [abs_of_pos (sub_pos.mpr h₁)]
      linarith
  rcases le_total |e| |f| with h | h
  · right; linarith
  · left; linarith

/-- Eliminate a prefix-local score using two conditionally accepted suffixes. -/
theorem eliminate (x y a b c w : ℝ)
    (p : |x+a+b| ≤ w) (q : |y+a+c| ≤ w) : |(x-y)+(b-c)| ≤ 2*w := by
  rw [abs_le] at *
  constructor <;> linarith

/-- Conditioning onto two ordered quantile intervals costs their
    inverse areas. The upper cell supplies the density caps. -/
theorem cap (x y u v n budget : ℝ)
    (hx : 0 ≤ x) (hy : 0 ≤ y) (hu : x ≤ u) (hv : y ≤ v)
    (h : u * v ≤ budget) : (n*x)*(n*y) ≤ n^2*budget := by
  have a := mul_le_mul hu hv hy (hx.trans hu)
  linarith [mul_le_mul_of_nonneg_left (a.trans h) (sq_nonneg n)]

#print axioms boundary
#print axioms eliminate
#print axioms cap
end ConsistentCheck
