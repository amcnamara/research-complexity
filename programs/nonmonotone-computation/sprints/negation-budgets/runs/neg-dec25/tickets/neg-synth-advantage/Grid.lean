import Std

/- Finite rounding and copy extraction in calibration.md and universal.md. -/
namespace Grid

/-- A one-NOT list certifies width exactly K-1 by the SHARE estimate
    if and only if its signed vote count sits in this interval. -/
theorem window {K H w : Nat} (pos : 1 ≤ K) (hw : 0 < w) :
    H / w = K-1 ↔ (K-1)*w ≤ H ∧ H < K*w := by
  have a := Nat.le_div_iff_mul_le hw (x := K-1) (y := H)
  have b := Nat.div_lt_iff_lt_mul hw (y := K) (x := H)
  omega

theorem exists_grid {K : Nat} (pk : 4 ≤ K) :
    let H := 2*K*K
    let w := 2*(K+1)
    let e := K*K-K-1
    H = 2*e+w ∧ H / w = K-1 := by
  dsimp
  have large := Nat.mul_le_mul_right K pk
  rw [window (by omega) (by omega)]
  have expand : (K-1)*(2*(K+1)) + 2 = 2*K*K := by
    rw [← Nat.mul_assoc, Nat.mul_comm (K-1), Nat.mul_assoc]
    have eq : (K-1)*(K+1)+1 = K*K := by
      rw [Nat.mul_add, Nat.mul_one, Nat.sub_mul]
      omega
    rw [show 2*K*K = 2*(K*K) by ac_rfl, ← eq, Nat.mul_add 2 ((K-1)*(K+1)) 1]
  have step : K*(2*(K+1)) = 2*K*K + 2*K := by
    rw [← Nat.mul_assoc, Nat.mul_comm K 2, Nat.mul_add, Nat.mul_one]
  rw [step, Nat.mul_assoc 2 K K]
  rw [Nat.mul_assoc 2 K K] at expand
  omega

/-- A dyadic list has an even positive margin when its length is
    greater than one. -/
theorem least_tape {p h w : Nat} (pp : 2 ≤ p) (pw : 0 < w)
    (even : 0 < h → ∃ v, w = 2*v)
    (price : 2^h / w = 2^p-1) : 2*p+1 ≤ h := by
  have four : 4 ≤ 2^p := Nat.pow_le_pow_right (show 0 < 2 by decide) pp
  obtain ⟨lo, hi⟩ := (window (by omega) pw).mp price
  by_cases small : h = 0
  · rw [small, Nat.pow_zero] at lo
    have := Nat.mul_le_mul_left (2^p-1) (show 1 ≤ w by omega)
    omega
  obtain ⟨v, hv⟩ := even (by omega)
  have bigger : p < h := by
    by_cases test : h ≤ p
    · have pow := Nat.pow_le_pow_right (show 0 < 2 by decide) test
      have := Nat.mul_le_mul_left (2^p-1) (show 2 ≤ w by omega)
      omega
    · omega
  let q := 2^(h-p)
  have form : 2^h = 2^p*q := by
    rw [show 2^p*q = 2^(p+(h-p)) from (Nat.pow_add ..).symm]
    congr 1
    omega
  rw [form] at lo hi
  have qlt := Nat.lt_of_mul_lt_mul_left hi
  have qe : q = 2*2^(h-p-1) := by
    unfold q
    rw [← Nat.pow_succ']
    congr 1
    omega
  have step := Nat.mul_le_mul_left (2^p-1) (show q+2 ≤ w by omega)
  rw [Nat.mul_add, Nat.sub_mul, Nat.one_mul] at step
  have bound : 2^p < q := by omega
  have : p < h-p := by
    apply Nat.lt_of_not_ge
    intro le
    exact Nat.not_le_of_lt bound (Nat.pow_le_pow_right (by decide) le)
  omega

/-- Keep the strict inequality when applying quota extraction at
    the smaller length. Here r is the width demanded by a single bit. -/
theorem transfer {r T J W K : Nat} (pos : 0 < W)
    (quota : T*r ≤ J/W) (margin : J < T*K*W) : r < K := by
  have bound := (Nat.le_div_iff_mul_le pos).mp quota
  apply Nat.lt_of_not_ge
  intro high
  exact Nat.not_le_of_lt margin
    (Nat.le_trans (Nat.mul_le_mul_right W (Nat.mul_le_mul_left T high)) bound)

#print axioms transfer
#print axioms window
#print axioms exists_grid
#print axioms least_tape
end Grid
