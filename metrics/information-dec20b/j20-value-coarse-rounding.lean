import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PrefixBarrier

/-- Strip the scalar distance from a squared root discrepancy. -/
theorem strip (a b x y : ℝ) :
    (a*x-b*y)^2 = (a-b)*(a*x^2-b*y^2)+a*b*(x-y)^2 := by ring

/-- On the upper-weight tail, the new density root is at most half the old one. -/
theorem tail (x y : ℝ) (hx : 0 ≤ x) (hy : 2*y ≤ x) :
    x^2 ≤ 4*(x-y)^2 := by
  nlinarith [mul_nonneg (show 0 ≤ x-2*y by linarith) (show 0 ≤ 3*x-2*y by linarith)]

/-- A leaf stores its moment. A split stores the parent moment and local discount. -/
inductive Tree where
  | leaf (m : ℝ)
  | split (m d : ℝ) (l r : Tree)

def moment : Tree → ℝ
  | .leaf m => m
  | .split m _ _ _ => m

def admissible (b : ℝ) : Tree → Prop
  | .leaf m => 0 ≤ m ∧ b ≤ 1-m
  | .split m d l r => 0 ≤ m ∧ 0 ≤ d ∧
      d*(1-moment l*moment r) ≤ 1-m ∧ admissible b l ∧ admissible b r

/-- Expanded sum of the discounted products over all leaf paths. -/
def pathSum : Tree → ℝ
  | .leaf _ => 1
  | .split _ d l r => d*(pathSum l + moment l * pathSum r)

theorem nonnegative (t : Tree) (b : ℝ) (h : admissible b t) : 0 ≤ moment t := by
  cases t <;> exact h.1

theorem telescope (b : ℝ) (t : Tree) (h : admissible b t) :
    b*pathSum t ≤ 1-moment t := by
  induction t with
  | leaf m => simpa [pathSum, moment] using h.2
  | split m d l r il ir =>
    obtain ⟨_, hd, hm, hl, hr⟩ := h
    have hh := mul_le_mul_of_nonneg_left (ir hr) (nonnegative l b hl)
    have he : b*(pathSum l + moment l * pathSum r) ≤ 1-moment l*moment r := by
      linarith [il hl]
    unfold pathSum moment
    rw [mul_left_comm]
    exact le_trans (mul_le_mul_of_nonneg_left he hd) hm

#print axioms strip
#print axioms tail
#print axioms telescope
end PrefixBarrier
