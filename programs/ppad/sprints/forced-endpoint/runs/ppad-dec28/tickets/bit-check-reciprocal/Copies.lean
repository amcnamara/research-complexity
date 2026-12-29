import Mathlib.Tactic.Ring

namespace Reciprocal

/-- For positive field width h, one marker plus m bits require
    1 + floor(m / h) chunks. Using only the failed previous width
    avoids comparing rounded message sizes at two successive widths. -/
theorem copies (m R B h : ℕ) (hm : 2 ≤ m) (hr : 2 ≤ R) (hh : 2 ≤ h)
    (buckets : B ≤ 2 * R^2)
    (prev : 2^(h-1) < 64 * B * (m / (h-1) + 1) * 4^(R-1)) :
    (m*R+1) * (2^h)^2 ≤ 32768 * m^3 * R^5 * 16^R := by
  have width : 2^h ≤ 128 * m * R^2 * 4^R := by
    have hp : 2^h = 2 * 2^(h-1) := by
      rw [← Nat.pow_succ', Nat.succ_eq_add_one, Nat.sub_add_cancel (by omega : 1 ≤ h)]
    have rp : 4^R = 4^(R-1) * 4 := by
      rw [← Nat.pow_succ, Nat.succ_eq_add_one, Nat.sub_add_cancel (by omega : 1 ≤ R)]
    have blocks : m / (h-1) + 1 ≤ 2*m := by
      have := Nat.div_le_self m (h-1)
      omega
    calc
      _ = 2 * 2^(h-1) := hp
      _ ≤ 2 * (64 * B * (m / (h-1) + 1) * 4^(R-1)) :=
        Nat.mul_le_mul_left _ prev.le
      _ ≤ 2 * (64 * (2 * R^2) * (2*m) * 4^(R-1)) :=
        Nat.mul_le_mul_left _ (Nat.mul_le_mul_right _
          (Nat.mul_le_mul (Nat.mul_le_mul_left _ buckets) blocks))
      _ = _ := by rw [rp]; ring
  have maps : m * R + 1 ≤ 2 * m * R := by
    have := Nat.mul_le_mul hm hr
    rw [Nat.mul_assoc]
    omega
  have sq : (4^R)^2 = 16^R := by rw [← pow_mul, Nat.mul_comm R, pow_mul]; rfl
  calc
    _ ≤ (2 * m * R) * (128 * m * R^2 * 4^R)^2 :=
      Nat.mul_le_mul maps (Nat.pow_le_pow_left width 2)
    _ = _ := by rw [← sq]; ring

#print axioms copies
end Reciprocal
