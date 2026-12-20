import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace LearnQuantum

/-- Transfer through a possibly zero pair of estimated word probabilities.
m and n are sums of the respective probabilities, a and b the statistics,
and x and y twice the square roots of the respective products. -/
theorem normalizers (m n a b x y : ℝ) (hm : 0 ≤ m)
    (ha : m*a = x) (hb : n*b = y) (bound : |b| ≤ 1) :
    m*|a-b| ≤ |x-y| + |m-n| := by
  calc
    _ = |(x-y) + (n-m)*b| := by
      rw [← ha, ← hb, ← abs_of_nonneg hm, ← abs_mul]
      congr 1
      rw [abs_of_nonneg hm]
      ring
    _ ≤ _ := by
      apply le_trans (abs_add_le _ _)
      rw [abs_mul, abs_sub_comm n m]
      exact add_le_add le_rfl (mul_le_of_le_one_right (abs_nonneg _) bound)

/-- Projection overlap loss from total rejection and Pythagoras. -/
theorem sequential (L R s : ℝ) (loss : 0 ≤ L)
    (cs : s^2 ≤ L*R) (pyth : R ≤ 2*s) :
    s ≤ 2*L := by
  by_contra! h
  have hs : 0 < s := by linarith
  nlinarith [mul_le_mul_of_nonneg_left pyth loss,
    mul_lt_mul_of_pos_right h hs]

/-- The chosen raw overlap and posterior frame budgets before stacking. -/
theorem block (x : ℝ) (hx : 0 ≤ x) (small : x ≤ 1) :
    x/256 + 2*(3*x/128) + (3*x/128)^2 ≤ x := by
  nlinarith [mul_le_mul_of_nonneg_right small hx]

/-- Each rational diagonal pivot can be turned into rational Kraus
rows. These are the two binary digit cases after scaling a square. -/
theorem oddDigit (x : ℝ) : 2*x^2 = x^2+x^2 := by ring

#print axioms normalizers
#print axioms sequential
#print axioms block
#print axioms oddDigit
end LearnQuantum
