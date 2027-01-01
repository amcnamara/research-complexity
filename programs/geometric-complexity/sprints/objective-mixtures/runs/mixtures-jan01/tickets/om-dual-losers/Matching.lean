import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixtureMatching

/-- The shifted integer quadratic used on masks missing the prescribed pins. -/
theorem four (j : ℕ) :
    4*(j : ℤ) ≤ (j : ℤ)*((j : ℤ)-1)/2 + 10 := by
  have h : 0 ≤ ((j : ℤ)-4)*((j : ℤ)-5) := by
    rcases le_or_gt (j : ℤ) 4 with h|h
    · exact mul_nonneg_of_nonpos_of_nonpos (by linarith) (by linarith)
    · exact mul_nonneg (by linarith) (by linarith)
  have hp : 2 * (4*(j : ℤ)-10) ≤ (j : ℤ)*((j : ℤ)-1) := by linarith
  have hh := (Int.le_ediv_iff_mul_le (by decide : (0 : ℤ) < 2)).mpr
    (show (4*(j : ℤ)-10)*2 ≤ (j : ℤ)*((j : ℤ)-1) by linarith)
  linarith

/-- A uniform separation of the one-third mean from zero. -/
theorem margin (c p n b : ℝ)
    (hc : 0 ≤ c) (hn : 0 ≤ n) (hb : 0 ≤ b)
    (hv : 4*p ≤ b+10*c) :
    (2/99 : ℝ)*(c+p+n+b) ≤ c-(p-n)/3+b/9 := by
  linarith

/-- Mass survives the three deterministic errors. -/
theorem retain (t x q d e : ℝ) (ht : 999/1000 ≤ t)
    (hx : 2*t/99 < x) (hq : q ≤ 1/1000)
    (hd : d ≤ t/200+1/1000) (he : e ≤ t/1000) :
    t/100 < x-q-d-e := by linarith

/-- A long matching is necessary after averaging the quantized contributions. -/
theorem matching (t d k m x : ℝ)
    (hm : 0 < m) (hk : 0 < k) (hd : 0 ≤ d) (ht : 0 < t)
    (hu : m*d ≤ k*t) (hx : t/100 < 6*d*x) :
    m < 1000*k*x := by
  have hp : 0 < x := by
    by_contra! h
    linarith [mul_nonpos_of_nonneg_of_nonpos hd h]
  have h₁ := mul_lt_mul_of_pos_left hx hm
  have h₂ := mul_le_mul_of_nonneg_right hu hp.le
  apply lt_of_mul_lt_mul_left _ ht.le
  linarith [mul_pos (mul_pos hk ht) hp]

/-- Conditional pool inclusion turns the centered bit into the column bit. -/
theorem conditional (w : ℝ) : 2*(w+(1-w)/2)-1 = w := by ring

theorem centered_pair : ((2*(2/3 : ℝ)-1)*(2*(2/3)-1)) = 1/9 := by ring

/-- The charge tilt turns each fair position into a two-thirds position. -/
theorem tilt (x y : ℝ) :
    (x+2*y)/2 = (3/2)*((1-2/3)*x+(2/3)*y) := by ring

/-- Entries with a hit in the prescribed set need no suffix hit table. -/
theorem pin_shift (j t : ℝ) :
    (j+t-1)*(j+t-2)/2 =
      (j-1)*(j-2)/2+(j-1)*t+t*(t-1)/2 := by ring

#print axioms four
#print axioms margin
#print axioms retain
#print axioms matching
#print axioms conditional
#print axioms centered_pair
#print axioms tilt
#print axioms pin_shift
end MixtureMatching
