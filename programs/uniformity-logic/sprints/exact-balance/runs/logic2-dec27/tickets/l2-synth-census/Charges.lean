import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace CensusCharges

/- The block fields have B chunks of M symbols. Every fresh step
   has a private source of length 2*M and s bits for its stride. -/
theorem seed {N T B M s h : ℕ} (layout : B*M = 2*N)
    (chunks : 4*h*T ≤ B) (stride : s ≤ M) :
    2*N + h*(T-1)*(2*M+s) ≤ 4*N := by
  have cap := Nat.mul_le_mul_right M chunks
  rw [layout] at cap
  have bound : h*(T-1)*(2*M+s) ≤ h*T*(3*M) :=
    Nat.mul_le_mul (Nat.mul_le_mul_left _ (by omega)) (by omega)
  linarith [Nat.zero_le (h*T*M)]

/- Taking h=2*a gives a covariance price (λ^a)^2.
   One error budget per label controls the simultaneous deviation. -/
theorem simultaneous (N T tail l : ℝ) (a : ℕ)
    (small : 48*N*tail ≤ 1)
    (mix : 48*N*T*(T+1)*l^(2*a) ≤ 1) :
    N*(2*tail + 2*T*(T+1)*(l^a)^2) ≤ 1/12 := by
  rw [mul_comm 2 a, pow_mul] at mix
  linarith

/- If the leading exponent 2κ of the trial count is denoted by b,
   then the loss after summing over labels is 1+2b-h(1-3b).
   Use tenths for the concrete exponents. -/
theorem exponents (b h ξ κ : ℝ) (hb : b = 1/5) (hh : h = 4)
    (hs : ξ = 1/10) (hk : κ = 1/10) :
    1+2*b-h*(1-3*b) = -1/5 ∧ 1+ξ+κ+b = 7/5 ∧ 1+ξ+κ+b < 3/2 := by
  rw [hb, hh, hs, hk]
  norm_num

/- Any positive x solving x^3+x^4+x^5=1 has x^5 < 1/4.
   This certifies strict movement-rate slack at 2/5. -/
theorem movement (x : ℝ) (nonneg : 0 ≤ x)
    (eq : x^3+x^4+x^5=1) : 4*x^5 < 1 := by
  by_contra! bad
  have big : (151 : ℝ)/200 < x := by
    by_contra! sm
    have a := pow_le_pow_left₀ nonneg sm 5
    norm_num at a
    linarith
  have a := pow_le_pow_left₀ (by norm_num : (0:ℝ) ≤ 151/200) big.le 3
  have b := pow_le_pow_left₀ (by norm_num : (0:ℝ) ≤ 151/200) big.le 4
  norm_num at a b
  linarith

#print axioms seed
#print axioms simultaneous
#print axioms exponents
#print axioms movement
end CensusCharges
