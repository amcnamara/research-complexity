import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace LocalBoards

/-- The offset must survive the multiplicity of the second sample,
including when that multiplicity is even. -/
theorem oddScale (d n : ℤ) :
    (2*d+1)*(2*n+1) = 2*(2*d*n+d+n)+1 := by ring

theorem firstOdd (q c z : ℤ) :
    -(2*q+1)*(2*c+1)-2*z = 2*(-2*q*c-q-c-z-1)+1 := by ring

theorem secondOdd (q w c g z : ℤ) :
    (2*q+1)*(2*w+1)*(2*c+1)*(2*g+1)-2*z =
      2*((2*q*w+q+w)*(2*c+1)*(2*g+1)+(2*c*g+c+g)-z)+1 := by ring

/-- The first central factor is strictly positive on and above the tie.
The second is positive on and below its tie. -/
theorem signs (j n : ℤ) :
    (0 < 1+8*j-10*n ↔ 5*n ≤ 4*j) ∧
    (0 < 1+14*n-2*j ↔ j ≤ 7*n) := by
  constructor
  · constructor
    · intro h
      by_contra! hn
      have := Int.add_one_le_of_lt hn
      linarith
    · intro h
      linarith
  · constructor
    · intro h
      by_contra! hn
      have := Int.add_one_le_of_lt hn
      linarith
    · intro h
      linarith

/-- At least one central score is negative and both subtractions only
decrease the respective scores. -/
theorem reject {n j d w x y : ℤ}
    (hn : 0 < n) (hd : 0 < d) (hw : 0 < w)
    (hx : 0 ≤ x) (hy : 0 ≤ y) :
    -d*(1+8*j-10*n)-x < 0 ∨ d*w*(1+8*j-10*n)*(1+14*n-2*j)-y < 0 := by
  rcases le_or_gt (5*n) (4*j) with h|h
  · left
    have hp := mul_pos hd ((signs j n).1.mpr h)
    linarith
  · right
    have hl := Int.add_one_le_of_lt h
    have hc : 1+8*j-10*n < 0 := by linarith
    have hg : 0 < 1+14*n-2*j := by linarith
    have hp := mul_neg_of_neg_of_pos (mul_neg_of_pos_of_neg (mul_pos hd hw) hc) hg
    linarith

/-- Lower bound on the normalized subtraction, after clearing denominators. -/
theorem tailGap {a t d : ℝ} (ha : 2/3 ≤ a) (hd : 0 < d) (ht : d/2 ≤ t) :
    32*d*(8*9*8) < a*65536*t := by
  have h := mul_le_mul ha ht (by linarith : 0 ≤ d/2) (by linarith)
  linarith

theorem costIdentity (p : ℤ) : 2*(3*p+2)-1 = 3*(1+2*p) := by ring

#print axioms oddScale
#print axioms firstOdd
#print axioms secondOdd
#print axioms signs
#print axioms reject
#print axioms tailGap
#print axioms costIdentity
end LocalBoards
