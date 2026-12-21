import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace BinarySquare

-- Scalar two-Cauchy deduction for the randomized row test.
theorem moment (a b c d : ℝ) (hb : 0 < b)
    (h1 : b^2 ≤ a*c) (h2 : c^2 ≤ b*d) (h4 : d ≤ 3*b^2) :
    b ≤ 3*a^2 := by
  have hh := mul_self_le_mul_self (sq_nonneg b) h1
  have ht : c^2 ≤ b*(3*b^2) :=
    h2.trans (mul_le_mul_of_nonneg_left h4 hb.le)
  have hp : b*b*b*b ≤ a^2*(b*(3*b^2)) := by
    nlinarith [mul_le_mul_of_nonneg_left ht (sq_nonneg a)]
  apply le_of_mul_le_mul_right _ (show 0 < b*b*b from mul_pos (mul_pos hb hb) hb)
  linarith

theorem pins (k a c tau : ℝ)
    (ha : 0 < a) (h : k*a^2 ≤ 3*c^2)
    (t : 12*c^2*tau ≤ a^2) (ht : 0 ≤ tau) :
    4*k*tau ≤ 1 := by
  apply le_of_mul_le_mul_right _ (show 0 < a^2 from sq_pos_of_pos ha)
  nlinarith [mul_le_mul_of_nonneg_right h ht]

theorem entropyMargin (C p H : ℝ) (hc : 0 ≤ C) (hp : 0 ≤ p)
    (hh : 4*(C+1)*p ≤ H) :
    2*p ≤ 3/4*H-2*p*C-4*(p/16) := by nlinarith

theorem threshold (u v t p L : ℝ)
    (hv : 0 ≤ v) (hp : 0 < p) (hL : 0 < L)
    (ht : t^2 ≤ u) (h : 2*p ≤ u + v + L*t) :
    min p (p^2/L^2) ≤ u + v := by
  by_cases hg : p ≤ u+v
  · exact (min_le_left _ _).trans hg
  refine (min_le_right _ _).trans ?_
  rw [div_le_iff₀ (sq_pos_of_pos hL)]
  have hpt : p ≤ L*t := by linarith
  have hs := mul_self_le_mul_self hp.le hpt
  nlinarith [mul_le_mul_of_nonneg_right (show t^2 ≤ u+v by linarith) (sq_nonneg L)]

-- At a first differing position j ≥ 2, 4*u = 2^j.
theorem oddShift (a u v p : ℤ) (h : v = 2*p+1) :
    (2*a+1+4*u*v)^2 - (2*a+1)^2 =
      8*u*(2*(a*v+p+u*v^2)+1) := by
  rw [h]
  ring

theorem evenShift (a u v : ℤ) :
    (2*a+4*u*v)^2 - (2*a)^2 =
      16*u*(a*v+u*v^2) := by ring

theorem seed (p k : ℤ) :
    (2*p+1)^2 = 4*p*(p+1)+1 ∧
    (2*(p+2*k))^2 = 4*p^2 + 16*(k*p+k^2) := by
  constructor <;> ring

theorem countBound (n : ℚ) (h : 2 ≤ n) :
    (n^2-1)/3 + 1 ≤ n^2/2 ∧
    2*(n^2-1)/3 ≥ n^2/2 := by
  constructor <;> nlinarith

#print axioms oddShift
#print axioms evenShift
#print axioms seed
#print axioms countBound
#print axioms moment
#print axioms pins
#print axioms entropyMargin
#print axioms threshold
end BinarySquare
