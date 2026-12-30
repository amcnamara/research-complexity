import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ConditionalFaces

/-- A selector chooses one code threshold. -/
theorem score (c k j : ℝ) : c * (-k) + c * j = c * (j-k) := by ring

noncomputable def tri (N k : ℝ) := (N-k)*(N-k-1)/2

/-- The discrete sum drops by the number of remaining strict winners. -/
theorem step (N k : ℝ) : tri N k - tri N (k+1) = N-k-1 := by
  unfold tri
  ring

/-- Before normalization by the number of selectors and the two code factors. -/
theorem deficit (N k l : ℝ) :
    (tri N k + tri N l)/2 - tri N ((k+l)/2) = (k-l)^2/8 := by
  unfold tri
  ring

/-- Arbitrary added supports have nonnegative midpoint deficit. -/
theorem summand (a b c d e f t : ℝ) (ha : t ≤ (a+b)/2-c) (hb : f ≤ (d+e)/2) :
    t ≤ ((a+d)+(b+e))/2-(c+f) := by linarith

/-- One affine choice cannot approximate both endpoints and the midpoint. -/
theorem collision (a b c x y z D err : ℝ) (defect : D ≤ (a+b)/2-c)
    (lin : z=(x+y)/2) (left : a-err ≤ x) (right : b-err ≤ y)
    (mid : z ≤ c+err) : D ≤ 2*err := by linarith

/-- An outer approximation does not incur the endpoint error. -/
theorem outer (a b c x y z D : ℝ) (defect : D ≤ (a+b)/2-c)
    (lin : z=(x+y)/2) (left : a ≤ x) (right : b ≤ y) :
    D ≤ z-c := by linarith

/-- A shared pivot profile makes every secondary support a linear readout. -/
theorem readout (A wB H t base : ℝ) (ht : 0 < t)
    (ray : base + t*A = base + t*(wB+H)) : A-wB = H := by
  apply mul_left_cancel₀ ht.ne'
  linarith

/-- Endpoints on one consistent branch give the same branch at the midpoint. -/
theorem hinge (a b : ℝ) (h : (0 ≤ a ∧ 0 ≤ b) ∨ (a ≤ 0 ∧ b ≤ 0)) :
    max ((a+b)/2) 0 = (max a 0 + max b 0)/2 := by
  rcases h with ⟨ha,hb⟩|⟨ha,hb⟩
  · rw [max_eq_left (by linarith : 0 ≤ (a+b)/2), max_eq_left ha, max_eq_left hb]
  · rw [max_eq_right (by linarith : (a+b)/2 ≤ 0), max_eq_right ha, max_eq_right hb]
    ring

end ConditionalFaces
