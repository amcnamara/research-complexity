import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace UniformArms

/-- The selected record pays for the informative base even if the
    conditional refinement is charged at a discount. -/
theorem discounted (A T R b t : ℝ) (ht : 0 ≤ t)
    (ha : R ≤ A) (h : A+(1-2*t)*(T-A) ≤ b) :
    T-b ≤ 2*t*(T-R) := by
  nlinarith only [h, mul_nonneg ht (sub_nonneg.mpr ha)]

/-- A ball's common forward test is affordable on its outer shell. -/
theorem shell (B R b c v u t Δ : ℝ)
    (hr : R ≤ B) (hc : 0 ≤ c) (hu : 0 ≤ u) (ht : u ≤ t)
    (disc : B-b ≤ 2*v*Δ) (depth : 2*v*Δ ≤ c*u*R) (hp : 0 ≤ R) :
    (1-c*t)*B ≤ b := by
  have h1 := mul_le_mul_of_nonneg_right ht hp
  have h2 := mul_le_mul_of_nonneg_left hr (hu.trans ht)
  have h3 := mul_le_mul_of_nonneg_left (h1.trans h2) hc
  linarith only [disc, depth, h3]

/-- Mixing toward the no-message experiment on the outer set. -/
theorem outer (R b t f C F : ℝ) (hr : 0 < R) (ht : 0 < t) (hu : 6*t ≤ 1)
    (hb : (1-2*t)*R ≤ b) (hf : F ≤ f) (slack : 6*t*(C-f) ≤ f-F) :
    (1-3*t)*R < b ∧ (1-3*t)*F+3*t*C ≤ f := by
  constructor
  · nlinarith only [hb, mul_pos hr ht]
  · nlinarith only [slack, mul_nonneg (sub_nonneg.mpr hu) (sub_nonneg.mpr hf)]

/-- Moving all tests in a small ball to the same feasible set. -/
theorem shared (r b cost A bump : ℝ) (hb : r + 2*bump ≤ b)
    (hc : cost ≤ r) (hl : A-cost ≤ bump) : A ≤ b-bump := by
  linarith

/-- Price restoration by removing nonrequested information only.
    The requested part remains at most the total forward price. -/
theorem restore (k N P f C : ℝ) (hk : 0 ≤ k)
    (hn : N+P ≤ f) (hp : C ≤ P) :
    (1+k)*N+P+k*C ≤ (1+k)*f := by
  nlinarith only [hn, mul_le_mul_of_nonneg_left (show N+C ≤ f by linarith) hk]

#print axioms discounted
#print axioms shell
#print axioms outer
#print axioms shared
#print axioms restore
end UniformArms
