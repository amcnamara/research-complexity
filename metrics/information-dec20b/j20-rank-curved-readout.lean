import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CurvedReadout

/-- Strict support for the farthest point. -/
theorem expose (normSq otherSq dot distSq : ℝ)
    (hm : otherSq ≤ normSq) (hd : 0 < distSq)
    (h : distSq = normSq + otherSq - 2*dot) : dot < normSq := by
  linarith

/-- Cross Gram normalization of the two environmental embeddings. -/
theorem cross (r c : ℝ) (h : 0 < r) : r * (c/r) = c := by
  exact mul_div_cancel₀ c (ne_of_gt h)

/-- A saturating pair has identical unit environments. -/
theorem saturate (r envInner distSq : ℝ) (h : 0 < r)
    (hs : r * envInner = r) (hd : distSq = 2 - 2*envInner) :
    distSq = 0 := by
  have he : envInner = 1 := mul_left_cancel₀ (ne_of_gt h) (by simpa using hs)
  rw [he] at hd
  linarith

/-- Both diagonal corrections preserve the off-diagonal coefficient. -/
theorem recover (x y crossTerm a b c : ℝ) :
    c*(x + y + crossTerm) + (a-c)*x + (b-c)*y =
      a*x + b*y + c*crossTerm := by ring

#print axioms expose
#print axioms cross
#print axioms saturate
#print axioms recover
end CurvedReadout
