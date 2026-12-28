import Std

/-! Rounding down the positive digit factor and taking a second floor. -/
namespace ClockDigits

-- The known product has already been divided by the factorial.
theorem recoverCount (a h d u : Nat) (lo : d ≤ a)
    (hi : a < d + u) (scale : h*u ≤ d) (hd : 0 < d) :
    (a*h)/d = h := by
  apply Nat.le_antisymm
  · by_cases hz : h = 0
    · simp [hz]
    · have h₁ := Nat.mul_lt_mul_of_pos_right hi (show 0 < h by omega)
      rw [Nat.add_mul, Nat.mul_comm u h] at h₁
      have h₂ : a*h < (h+1)*d := by
        rw [Nat.add_mul, Nat.one_mul, Nat.mul_comm h d]
        omega
      have := (Nat.div_lt_iff_lt_mul hd).2 h₂
      omega
  · apply (Nat.le_div_iff_mul_le hd).2
    rw [Nat.mul_comm h d]
    exact Nat.mul_le_mul_right h lo

theorem leading (a h u : Nat) (hu : 0 < u) (hn : 0 < a/u)
    (hh : h ≤ a/u) : (a*h)/((a/u)*u) = h := by
  have hi := Nat.mod_lt a hu
  have hd := Nat.mod_add_div a u
  rw [Nat.mul_comm u (a/u)] at hd
  exact recoverCount a h _ u (by omega) (by omega)
    (Nat.mul_le_mul_right u hh) (Nat.mul_pos hn hu)

#print axioms recoverCount
#print axioms leading
end ClockDigits
