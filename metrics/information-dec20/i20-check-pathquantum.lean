import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace PathCheck

/-- k is the number of prefixes at the split, j the deeper refinement
    factor and m the word universe. Each compatible old sample costs k*j/m. -/
theorem hazard (hits k j m B : ℝ) (hk : 0 < k) (hj : 0 < j) (hm : 0 < m)
    (cap : hits ≤ 257*B/j) : hits*(k*j/m) ≤ 257*B*k/m := by
  calc
    _ ≤ (257*B/j)*(k*j/m) :=
      mul_le_mul_of_nonneg_right cap (div_nonneg (mul_pos hk hj).le hm.le)
    _ = _ := by
      field_simp
      ring

theorem total (a b c e : ℝ)
    (orig : a ≤ 1/4096) (shallow : b ≤ 2/4096)
    (deep : c ≤ 257/4096) (tails : e ≤ 512/256^2+1/256) :
    a+b+c+e < 1/3 := by
  linarith

/-- Mean squared multiplicative factor after weighting by one positive
    path probability, from a binomial empirical frequency. -/
theorem factor (p k : ℝ) (hp : 0 < p) (hk : 0 < k) :
    p * ((p^2 + p*(1-p)/k)/p^2) = p+(1-p)/k := by
  field_simp
  ring

#print axioms hazard
#print axioms total
#print axioms factor
end PathCheck
