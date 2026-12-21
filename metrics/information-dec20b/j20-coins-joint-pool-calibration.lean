import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace JointPoolCalibration

/-- The derivative numerator of the long response after division by mass. -/
theorem slope (t : ℝ) (ht : 0 < t) : (1+t)*Real.exp (-t)-1 < 0 := by
  rw [Real.exp_neg, ← div_eq_mul_inv, sub_neg, div_lt_iff₀ (Real.exp_pos t)]
  linarith [Real.add_one_lt_exp ht.ne']

/-- Loss in a no-hit factor under repeated uses of one duration. -/
theorem repeated (x y : ℝ) (hx : |x| ≤ 1) (hy : |y| ≤ 1) (k : ℕ) :
    |x^k - y^k| ≤ (k:ℝ)*|x-y| := by
  induction k with
  | zero => simp
  | succ k ih =>
    have a : |y^k| ≤ 1 := by
      rw [abs_pow]
      exact pow_le_one₀ (abs_nonneg y) hy
    calc
      _ = |(x^k-y^k)*x + y^k*(x-y)| := by congr 1; ring
      _ ≤ |(x^k-y^k)*x| + |y^k*(x-y)| := abs_add_le _ _
      _ ≤ ((k:ℝ)*|x-y|)*1 + 1*|x-y| := by
        rw [abs_mul, abs_mul]
        exact add_le_add (mul_le_mul ih hx (abs_nonneg _) (le_trans (abs_nonneg _) ih))
          (mul_le_mul_of_nonneg_right a (abs_nonneg _))
      _ = _ := by rw [Nat.cast_succ]; ring

theorem extract (a b c : ℝ) (i j k : ℕ) :
    (1-a^(i+1)*b^j*c^k)-(1-a^i*b^j*c^k) = (1-a)*a^i*b^j*c^k := by
  rw [pow_succ]; ring

#print axioms slope
#print axioms repeated
#print axioms extract
end JointPoolCalibration
