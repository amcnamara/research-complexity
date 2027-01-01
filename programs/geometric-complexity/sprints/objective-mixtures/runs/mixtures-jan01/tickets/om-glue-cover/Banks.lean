import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace MixtureBanks

/-- Half a balanced class remains on either side before any of at
    most 2r prescribed placements, up to the prescribed losses. -/
theorem quarter (size used lost r : ℕ)
    (hs : 8*r ≤ size) (he : 2*(size/2) = size)
    (hl : lost ≤ used) (hu : used ≤ 2*r) :
    size-used ≤ 4*(size/2-lost) := by omega

theorem compare (p q u v : ℝ)
    (a : (p+q)+(p+u)+(q+u) = 0)
    (b : (p+q)+(p+v)+(q+v) = 0) : u = v := by linarith

theorem zero (u : ℝ) (a : (u+u)+(u+u)+(u+u) = 0) : u = 0 := by linarith

/-- When all edges within a bank are fixed, one opposite in that
    bank gives zero on every additional edge to the bank. -/
theorem outside (x y : ℝ) (h : x + y + 0 = 0)
    (e : x = y) : x = 0 ∧ y = 0 := by
  constructor <;> linarith

#print axioms quarter
#print axioms compare
#print axioms zero
#print axioms outside
end MixtureBanks
