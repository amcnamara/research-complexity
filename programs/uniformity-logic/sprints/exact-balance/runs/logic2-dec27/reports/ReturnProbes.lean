import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

namespace ReturnProbes

-- Two candidate starting indices lo, hi for a length-(p+1) word.
-- Their common conflict is covered by every intervening candidate.
theorem splitCoordinate (w : ℕ → Bool) (p h lo hi : ℕ)
    (diff : lo < hi) (near : hi ≤ lo + h)
    (rare : ∀ t, 0 < t → t ≤ h → ∃ j, j+t ≤ p ∧ w j ≠ w (j+t)) :
    ∃ z, w (z-hi) ≠ w (z-lo) ∧ ∀ c, lo ≤ c → c ≤ hi → c ≤ z ∧ z ≤ c+p := by
  obtain ⟨j, hj, hw⟩ := rare (hi-lo) (by omega) (by omega)
  refine ⟨hi+j, ?_, ?_⟩
  · rw [show hi+j-hi = j by omega, show hi+j-lo = j+(hi-lo) by omega]
    exact hw
  · intro c hl hr
    omega

theorem minority (left right : ℕ) (a : 0 < left) (b : 0 < right) :
    0 < min left right ∧ 2 * min left right ≤ left + right := by omega

-- If probes of a nonempty family were needed for d successive halvings.
theorem probes (d size final : ℕ) (bound : size < 2^(d+1))
    (steps : 2^d * final ≤ size) : final ≤ 1 := by
  by_contra! h
  have : 2^d * 2 ≤ 2^d * final := Nat.mul_le_mul_left _ (by omega)
  rw [pow_succ] at bound
  omega

-- x = hT/t. Bound a noninitial band's contribution after scaling by x.
theorem band (x z t j h T : ℚ) (xt : x*t=h*T) (le : 0 ≤ x)
    (start : j*h ≤ z) (pj : 0 ≤ j) (root : 0 < z) (pos : 0 ≤ T) :
    j * (x * (t/z - 1)) ≤ T := by
  have aux := mul_le_mul_of_nonneg_right start pos
  apply le_of_mul_le_mul_right _ root
  calc
    _ = j*(x*t) - j*x*z := by field_simp; ring
    _ ≤ j*(x*t) := sub_le_self _ (by positivity)
    _ = j*h*T := by rw [xt]; ring
    _ ≤ T*z := by linarith

-- g and k bound the absolute product of the linear factors and
-- the absolute normalized Chebyshev quotient respectively.
theorem tail (g x k n : ℚ) (T : ℕ) (hg : 0 ≤ g) (hn : 0 < n)
    (hx : 0 ≤ x) (ux : x ≤ 1) (hk : 0 ≤ k) (uk : k*4 ≤ x)
    (prodBound : g * x^(2*T) ≤ n^2 * 16^T)
    (scale : n^3 < (16:ℚ)^T) :
    n * (g * k^(4*T)) < 1 := by
  have t : (k*4)^(4*T) ≤ x^(2*T) :=
    (pow_le_pow_left₀ (by positivity) uk _).trans
      (pow_le_pow_of_le_one hx ux (by omega))
  have s : n * (g * (k*4)^(4*T)) < (4:ℚ)^(4*T) := by
    have l := (mul_le_mul_of_nonneg_left t hg).trans prodBound
    calc
      _ ≤ n * (n^2 * 16^T) := mul_le_mul_of_nonneg_left l hn.le
      _ = n^3 * 16^T := by ring
      _ < 16^T * 16^T := mul_lt_mul_of_pos_right scale (by positivity)
      _ = (4:ℚ)^(4*T) := by rw [← mul_pow, pow_mul]; norm_num
  rw [mul_pow, ← mul_assoc, ← mul_assoc] at s
  exact lt_of_mul_lt_mul_right (by simpa only [one_mul, mul_assoc] using s) (by positivity)

#print axioms splitCoordinate
#print axioms minority
#print axioms probes
#print axioms band
#print axioms tail
end ReturnProbes
