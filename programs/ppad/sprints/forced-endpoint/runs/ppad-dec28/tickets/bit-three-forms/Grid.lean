import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PowerGrid

/-- Determinant-one coordinates let the doubled halves stay on the grid. -/
theorem splitHalf (a b i j p q : ℤ) :
    ((a-i-1)*p + (b-j-1)*q) + ((a-i+1)*p + (b-j+1)*q)
    = 2*((a-i)*p + (b-j)*q) := by ring

theorem slopeBudget {k l r a b : ℝ}
    (hd : 10^20*l ≤ k*b) (hr : a*k^2 ≤ 8*10^16*b*r)
    (ha : 0 ≤ a) (hk : 0 ≤ k) (hb : 0 ≤ b) (hn : 0 ≤ r) :
    128*k*l*a ≤ b^2*r := by
  have h₁ := mul_le_mul_of_nonneg_right hd (mul_nonneg hk ha)
  have h₂ := mul_le_mul_of_nonneg_left hr hb
  have h₃ := mul_nonneg (sq_nonneg b) hn
  linarith

/-- The potentially large linear trend cancels in the norm ratio. -/
theorem ratio {a b c u v w r : ℝ} (h : u+v = 2*w)
    (ha : a-u ≤ 4*r) (hb : b-v ≤ 4*r) (hc : -(4*r) ≤ c-w) :
    (a+b)/2-c ≤ 8*r := by linarith

theorem three {a b c : ℝ}
    (ha : 3/8 - 2/64 ≤ a) (hb : 3/8 - 2/64 ≤ b)
    (hc : 3/8 - 2/64 ≤ c) : 1 < a+b+c := by linarith

theorem edge {v : ℝ} (hv : 1/64 ≤ v) : (1:ℝ)/1024 ≤ 4*v^2 := by
  nlinarith [sq_nonneg (v-1/64)]

theorem row {x y z t r s m n : ℝ} (hx : x ≤ 4*r) (hy : -(4*r) ≤ y)
    (hz : -(4*r) ≤ z) (ht : t ≤ 4*r)
    (hl : y-x ≤ s*m) (hr : s*n ≤ t-z) : s*(n-m) ≤ 16*r := by linarith

theorem excess {s r : ℝ} (hs : 0 < s) (hr : 10^8*r ≤ s^2) :
    64*r < s^2/4096 := by
  linarith [mul_pos hs hs]

theorem disagreement {q m e : ℝ} (hq : q < 3/8)
    (hm : m ≤ 1/9) (he : 1-2*q ≤ m+2*e) : 5/72 < e := by linarith

#print axioms splitHalf
#print axioms slopeBudget
#print axioms ratio
#print axioms three
#print axioms edge
#print axioms row
#print axioms excess
#print axioms disagreement
end PowerGrid
