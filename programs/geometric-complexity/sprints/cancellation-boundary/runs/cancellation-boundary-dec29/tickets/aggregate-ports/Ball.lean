import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace BallFace

/-- At integer slopes the two endpoint choices may tie from a neighboring
    index, but only at the same endpoint. -/
theorem tangent (z : ℤ) :
    0 ≤ z^2-z ∧ (z^2-z = 0 → z = 0 ∨ z = 1) := by
  constructor
  · by_cases h : z ≤ 0
    · nlinarith [sq_nonneg z]
    · have h' : 1 ≤ z := by omega
      nlinarith [mul_nonneg (show 0 ≤ z by omega) (sub_nonneg.mpr h')]
  · intro e
    have h : z*(z-1) = 0 := by linarith
    rcases mul_eq_zero.mp h with h0 | h1
    · exact Or.inl h0
    · exact Or.inr (by omega)

/-- The chord of the square on a mesh interval exceeds the square by
    at most a quarter of the squared mesh width. -/
theorem mesh (a b t : ℝ) (l : a ≤ t) (r : t ≤ b) :
    t^2 ≤ (a+b)*t-a*b ∧ (a+b)*t-a*b ≤ t^2+(b-a)^2/4 := by
  constructor
  · linarith [mul_nonneg (sub_nonneg.mpr l) (sub_nonneg.mpr r)]
  · linarith [sq_nonneg (a+b-2*t)]

/-- x and y are the norms of (1,a) and (1,b). The last hypothesis
    is the squared consequence of affine interpolation between two lower
    ball bounds and an upper ball bound at the midpoint. -/
theorem width (a b x y e : ℝ) (ha : a^2 ≤ 1) (hb : b^2 ≤ 1)
    (hx : x^2 = 1+a^2) (hy : y^2 = 1+b^2) (lx : 1 ≤ x) (ly : 1 ≤ y)
    (he : 0 ≤ e) (hm : (1-e)*(x+y)^2 ≤ 4+(a+b)^2) :
    (a-b)^2 ≤ 16*e := by
  have ab : a*b ≤ 1 := by linarith [sq_nonneg (a-b)]
  have xy : x*y ≤ 2 := by linarith [sq_nonneg (x-y)]
  have hi : 0 ≤ 4-(x*y+(1+a*b)) := by linarith
  have h : 0 ≤ 8-(x+y)^2 := by linarith
  have gap : x*y-(1+a*b) ≤ 4*e := by linarith [mul_nonneg he h]
  have eq : (x*y-(1+a*b))*(x*y+(1+a*b)) = (a-b)^2 := by
    calc
      _ = x^2*y^2-(1+a*b)^2 := by ring
      _ = _ := by rw [hx, hy]; ring
  have lo : 0 ≤ x*y-(1+a*b) := by
    by_contra! hn
    have pos : 0 < x*y+(1+a*b) := by
      linarith [mul_nonneg (sub_nonneg.mpr lx) (sub_nonneg.mpr ly)]
    linarith only [eq, mul_neg_of_neg_of_pos hn pos, sq_nonneg (a-b)]
  linarith only [eq, gap, mul_nonneg lo hi]

#print axioms tangent
#print axioms mesh
#print axioms width
end BallFace
