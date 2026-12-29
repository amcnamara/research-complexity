import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/- Local real inequalities for an alternative check of the equality case.
   Bounds for the two ends of a midpoint segment come from the dominating
   price mixture. The four-point bound is justified in the review. -/
namespace EqualityCheck

theorem saturated {x b q u v : ℝ} (lo : -x ≤ b) (hi : b ≤ x)
    (hu : 0 ≤ u) (hv : 0 ≤ v)
    (up : u ≤ q + b/2) (vp : v ≤ q - b/2)
    (cn : q^2 + x^2/4 ≤ (u^2 + v^2)/2) :
    (b = x ∨ b = -x) ∧ u = q + b/2 ∧ v = q - b/2 := by
  have a := mul_nonneg (sub_nonneg.mpr up) (show 0 ≤ q + b/2 + u by linarith)
  have c := mul_nonneg (sub_nonneg.mpr vp) (show 0 ≤ q - b/2 + v by linarith)
  have d := mul_nonneg (sub_nonneg.mpr hi) (sub_nonneg.mpr lo)
  have e : (x-b)*(b - -x) = 0 := by nlinarith only [a, c, cn, d]
  refine ⟨?_, ?_, ?_⟩
  · rcases mul_eq_zero.mp e with h | h
    · exact Or.inl (by linarith)
    · exact Or.inr (by linarith)
  · by_contra h
    have s := lt_of_le_of_ne up h
    have w := mul_pos (sub_pos.mpr s) (show 0 < q + b/2 + u by linarith)
    nlinarith only [cn, c, d, w]
  · by_contra h
    have s := lt_of_le_of_ne vp h
    have w := mul_pos (sub_pos.mpr s) (show 0 < q - b/2 + v by linarith)
    nlinarith only [cn, a, d, w]

/-- Orient the signs so that each difference of row or column means
    is nonnegative. Triangle inequalities bound each column difference. -/
theorem anchorPair {a b c d x y q : ℝ}
    (tot : 4*q = a+b+c+d) (row : 2*x = a+b-c-d)
    (col : 2*y = a+c-b-d) (one : a-c ≤ x) (two : b-d ≤ x) (low : 0 ≤ d) :
    d = q - (x+y)/2 ∧ (x+y)/2 ≤ q := by
  constructor <;> linarith

/-- In the four-point inequality take the two segments to be the
    central anchor interval and the interval between the other centers. -/
theorem opposite {x y z q r s price : ℝ} (pos : 0 < x)
    (cross : (q+x/2)^2 + (r+x/2)^2 ≤
      (q-x/2)^2 + (r-x/2)^2 + 2*x*s)
    (one : (x+y)/2 ≤ q) (two : (x+z)/2 ≤ r) (dom : s ≤ price) :
    x + (y+z)/2 ≤ price := by
  have h : q+r ≤ s := by
    apply le_of_mul_le_mul_left _ pos
    nlinarith only [cross]
  linarith

#print axioms saturated
#print axioms anchorPair
#print axioms opposite
end EqualityCheck
