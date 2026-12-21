import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace GapCompiler

/-- Transfer in the two hidden summands, including a zero weight. -/
theorem blend (x y p : ℝ) (hp : 0 ≤ p) (hq : p ≤ 1) :
    (p*x+(1-p)*y)^2 ≤ p*x^2+(1-p)*y^2 := by
  have h := mul_nonneg (mul_nonneg hp (sub_nonneg.mpr hq)) (sq_nonneg (x-y))
  nlinarith

/-- If u is the old signed discrepancy and v the rounded one, then
    the rounded estimate follows after normalizing by K. -/
theorem rounded (u v d t g slack : ℝ)
    (hu : u^2 ≤ d) (hv : (v-u)^2 ≤ 4*g^2)
    (hd : d ≤ t+g) (ht : 0 ≤ t) (hg : 0 ≤ g)
    (hs : 8*g ≤ slack) (h1 : g ≤ 1) :
    v^2 ≤ 4*(t+slack) := by
  nlinarith [sq_nonneg (v-2*u)]

/-- The same comparison for the finite mesh after dividing by 2K. -/
theorem mesh (u v d t slack : ℝ)
    (hu : u^2 ≤ d+slack) (hv : (v-u)^2 ≤ slack/16)
    (hd : d ≤ t+slack/4) (ht : 0 ≤ t) :
    v^2 ≤ 4*(t+slack) := by
  nlinarith [sq_nonneg (v-2*u)]

/-- Distances are divided by the tolerance before taking the scale. -/
theorem test (d G : ℝ) (lo : 1+32*d ≤ G) (hi : G ≤ 2*(1+32*d)) :
    (G ≤ 5 → d ≤ 1/8) ∧ (d ≤ 1/32 → G ≤ 5) := by
  constructor <;> intro h <;> linarith

/-- Two in-sample fits refer to the same empirical table. -/
theorem compare (a b s : ℝ) (ha : a ≤ b) (hb : b ≤ 2*s) :
    a+b ≤ 4*s := by linarith

#print axioms blend
#print axioms rounded
#print axioms mesh
#print axioms test
#print axioms compare
end GapCompiler
