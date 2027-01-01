import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Scalar verification of the segment control. The choice of masks,
   count of factors and lift geometry are in segments.md. -/
namespace SegmentPayments

/-- The auxiliary intervals supply exactly the common threshold. -/
theorem threshold (p : ℝ) :
    max (2*p-1) 0 - p = -min p (1-p) := by
  rcases le_total p (1-p) with hp|hp
  · rw [max_eq_right (by linarith : 2*p-1 ≤ 0), min_eq_left hp]
    ring
  · rw [max_eq_left (by linarith : 0 ≤ 2*p-1), min_eq_right hp]
    ring

/-- The contribution from a variable interval includes its actual loss
    at every point of the interval, even if the coefficient vanishes. -/
theorem interval (p h R : ℝ) :
    -R*min p (1-p) - ((2*p-1)*h-p*R) =
    max (2*p-1) 0 * (R-h) + max (1-2*p) 0 * h := by
  rcases le_total p (1-p) with hp|hp
  · rw [min_eq_left hp, max_eq_right (by linarith : 2*p-1 ≤ 0),
        max_eq_left (by linarith : 0 ≤ 1-2*p)]
    ring
  · rw [min_eq_right hp, max_eq_left (by linarith : 0 ≤ 2*p-1),
        max_eq_right (by linarith : 1-2*p ≤ 0)]
    ring

/-- If the unweighted sign is near a tie, the weighted one has a margin. -/
theorem margin (a b t e : ℝ) (ha : 1 ≤ a) (ha' : a ≤ 2)
    (hb : 1 ≤ b) (hb' : b ≤ 2) (ht : 0 ≤ 1-2*t) (ht' : 1-2*t ≤ e)
    (sep : 8*e ≤ |a-b|) : e ≤ |(1-t)*a-t*b| := by
  have lo := mul_nonneg ht (show 0 ≤ a+b by linarith)
  have hi := mul_le_mul_of_nonneg_left (show a+b ≤ 4 by linarith) ht
  rcases le_abs.mp sep with h|h
  · exact le_trans (by linarith : e ≤ (1-t)*a-t*b) (le_abs_self _)
  · exact le_trans (by linarith : e ≤ -((1-t)*a-t*b)) (neg_le_abs _)

/-- Mismatches of two provisional masks can be subtracted together. -/
theorem two (k a b u v x y pay : ℝ)
    (hk : 0 ≤ k) (hb : 0 ≤ b) (hs : a+b = 1)
    (hx : y ≤ x + u + v) (hp : k*x + k*b*(u+v) ≤ pay) :
    0 ≤ pay - k*(a*x+b*y) := by
  have h := mul_le_mul_of_nonneg_left hx (mul_nonneg hk hb)
  have eq := congrArg (fun z : ℝ => k*z*x) hs
  dsimp at eq
  linarith

theorem pair (a b x y u v : ℝ)
    (ha : 0 ≤ a) (ha' : a ≤ 1) (hy : 0 ≤ y) (hy' : y ≤ 1)
    (hu : 0 ≤ u) (hu' : u ≤ 1) (hv : 0 ≤ v) (hv' : v ≤ 1) :
    0 ≤ |a-x| + |b-y| + (a*b-x*y)*u*v := by
  have h1 := mul_le_mul_of_nonneg_left (neg_le_abs (b-y)) ha
  have h2 := mul_le_mul_of_nonneg_left (neg_le_abs (a-x)) hy
  have h3 := mul_le_mul_of_nonneg_right ha' (abs_nonneg (b-y))
  have h4 := mul_le_mul_of_nonneg_right hy' (abs_nonneg (a-x))
  have h : -(a*b - x*y) ≤ |a-x| + |b-y| := by linarith
  have h5 := mul_le_mul_of_nonneg_right h (mul_nonneg hu hv)
  have h6 := mul_le_mul_of_nonneg_left
    (show u*v ≤ 1 by nlinarith) (add_nonneg (abs_nonneg (a-x)) (abs_nonneg (b-y)))
  linarith

theorem cuts (r j : ℝ) :
    4*r^2 - (j*(r+j)+(r-j)^2) ≤ 25*r^2/8 := by
  nlinarith [sq_nonneg (4*j-r)]

#print axioms threshold
#print axioms interval
#print axioms margin
#print axioms two
#print axioms pair
#print axioms cuts
end SegmentPayments
