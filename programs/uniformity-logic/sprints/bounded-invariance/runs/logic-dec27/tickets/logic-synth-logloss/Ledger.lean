import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace LogLoss

-- m sites, u used time arrows, r remaining time sites and z fillers.
-- p = log r and q = log m are supplied as finite real numbers, with
-- p chosen as zero at r = 0. A = 2^20 has been evaluated below.
theorem sites {m u r z a c d s L R p q : ℝ}
    (split : m = u+r+z) (ar : a ≤ r)
    (cp : R ≤ c) (dp : 0 ≤ d) (lp : 0 ≤ L) (cl : c ≤ 2*L)
    (main : R*u ≤ r*p + 32*2^20*L*d)
    (spines : s ≤ r*(q-p) + 12*L*d)
    (receipts : R*z ≤ (c-R)*(a+d) + s + R*d) :
    R*m ≤ r*(c+q) + 64*2^20*L*d := by
  rw [split]
  nlinarith [mul_nonneg (sub_nonneg.mpr cp) (sub_nonneg.mpr ar),
    mul_le_mul_of_nonneg_right cl dp, mul_nonneg lp dp]

-- The allowance condition implies L(n - 2b) ≤ 2n. No divisibility
-- assumption on n or on the unused vertices is needed here.
theorem required {m b n d a y L C R : ℝ}
    (L2 : 2 ≤ L) (cp : 12 ≤ C) (rp : 0 < R) (dp : 0 ≤ d)
    (size : C*m-2*y ≤ n) (roots : y ≤ 2*d)
    (votes : 2*R*b ≤ R*C*(m-d)-2*C*a)
    (passes : L*(n-2*b) ≤ 2*n) :
    L*a + R*L*d/3 ≤ R*m := by
  have lp : 0 ≤ L := by linarith
  have pos : 0 < C := by linarith
  have low : C*m - 4*d ≤ n := by linarith
  have z0 := mul_le_mul_of_nonneg_left low
    (mul_nonneg rp.le (sub_nonneg.mpr L2))
  have z1 := mul_le_mul_of_nonneg_left votes lp
  have z2 := mul_le_mul_of_nonneg_left passes rp.le
  have z3 := mul_le_mul_of_nonneg_right cp (show 0 ≤ R*L*d by positivity)
  apply le_of_mul_le_mul_left _ pos
  nlinarith [show 0 ≤ R*d by positivity]

theorem contradiction {m r a d L R p : ℝ}
    (mp : 0 < m) (rn : 0 ≤ r) (dp : 0 ≤ d)
    (lp : 2 ≤ L) (big : 3*(64*2^20+2) < R)
    (term : r ≤ a+d)
    (price : L*a + R*L*d/3 ≤ R*m)
    (cap : R*m ≤ r*p+64*2^20*L*d)
    (rounding : r*p ≤ r*L+d)
    (strict : d = 0 → p < L) : False := by
  have rp : 0 < R := by linarith
  have Lp : 0 < L := by linarith
  have h := mul_le_mul_of_nonneg_right term Lp.le
  rcases dp.eq_or_lt with zero | pos
  · subst d
    have sl := strict rfl
    rcases rn.eq_or_lt with r0 | rr
    · subst r
      nlinarith [mul_pos rp mp]
    · nlinarith [mul_lt_mul_of_pos_left sl rr]
  · have high := mul_lt_mul_of_pos_right big (mul_pos Lp pos)
    nlinarith [mul_le_mul_of_nonneg_right lp pos.le]

/-- Given the indicated exponent, removing two vertices changes the
denominator by one. -/
theorem shift {L : ℕ} (h : 2 ≤ L) :
    (2^L-2 : ℕ).log2 + 1 = L ∧ (2^L : ℕ).log2 + 1 = L+1 := by
  obtain ⟨j, rfl⟩ : ∃ j, L = j+2 := ⟨L-2, by omega⟩
  have hj : 0 < (2:ℕ)^j := Nat.pow_pos (by decide)
  have h1 : (2:ℕ)^(j+2)-2 ≠ 0 := by rw [pow_succ, pow_succ]; omega
  have h2 : (2:ℕ)^(j+2) ≠ 0 := (Nat.pow_pos (by decide)).ne'
  have a := (Nat.log2_lt h1 (k := j+2)).mpr
    (by rw [pow_succ, pow_succ]; omega)
  have b : ¬ ((2:ℕ)^(j+2)-2).log2 < j+1 := by
    rw [Nat.log2_lt h1]
    rw [pow_succ, pow_succ]
    omega
  have w := (Nat.log2_lt h2 (k := j+3)).mpr
    (by rw [pow_succ 2 (j+2)]; omega)
  have z : ¬ ((2:ℕ)^(j+2)).log2 < j+2 := by
    rw [Nat.log2_lt h2]
    omega
  omega

theorem floorLoss {L A : ℕ} (l : 2 ≤ L) (a : 1 ≤ A) :
    (L*A-2)/L = A-1 ∧ (L*A)/(L+1) < A := by
  obtain ⟨j, rfl⟩ : ∃ j, A = j+1 := ⟨A-1, by omega⟩
  rw [Nat.mul_add, Nat.mul_one, Nat.add_sub_cancel]
  have lp : 0 < L := by omega
  constructor
  · apply Nat.le_antisymm
    · apply Nat.le_of_lt_succ
      rw [Nat.div_lt_iff_lt_mul lp, Nat.succ_mul, Nat.mul_comm j L]
      omega
    · rw [Nat.le_div_iff_mul_le lp, Nat.mul_comm]
      omega
  · rw [Nat.div_lt_iff_lt_mul (by omega), Nat.mul_add, Nat.mul_one, Nat.add_mul j 1 L, Nat.one_mul, Nat.mul_comm j L]
    omega

#print axioms sites
#print axioms required
#print axioms contradiction
#print axioms shift
#print axioms floorLoss
end LogLoss
