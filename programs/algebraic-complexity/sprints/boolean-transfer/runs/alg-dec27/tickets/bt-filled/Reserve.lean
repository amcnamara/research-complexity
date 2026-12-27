import Mathlib.Data.Nat.Choose.Lucas

/-! Exact-count completion over a reserve of 2^t - 1 positions.
The low digit contributes 1 or the complement of the low weight bit.
Each successive digit costs twice as much in the degree estimate. -/

namespace Filled

def digit (j s : ℕ) : ℕ := if j % 2 = 0 then 1 else 1 - s % 2

def multiplier : ℕ → ℕ → ℕ → ℕ
  | 0, _, _ => 1
  | t+1, j, s => digit j s * multiplier t (j / 2) (s / 2)

def digitCost : ℕ → ℕ → ℕ
  | 0, _ => 0
  | t+1, j => j % 2 + 2 * digitCost t (j / 2)

theorem cost_eq (t j : ℕ) (hj : j < 2 ^ t) : digitCost t j = j := by
  induction t generalizing j with
  | zero => simp only [pow_zero] at hj; simp [digitCost, show j = 0 by omega]
  | succ t ih =>
    rw [pow_succ] at hj
    rw [digitCost, ih (j / 2) (by omega), Nat.mod_add_div]

private theorem digit_choose (j s : ℕ) :
    Nat.choose (1 - j % 2) (s % 2) = digit j s := by
  rcases Nat.mod_two_eq_zero_or_one j with h | h <;>
    rcases Nat.mod_two_eq_zero_or_one s with g | g <;> simp [digit, h, g]

/-- Number of reserve completions containing j prescribed positions, mod 2.
Count the omitted positions. The true weight s is unrestricted. -/
theorem reserve_parity (t j s : ℕ) (hj : j < 2 ^ t) :
    Nat.choose (2 ^ t - 1 - j) (s % 2 ^ t) ≡ multiplier t j s [MOD 2] := by
  induction t generalizing j s with
  | zero => simp [multiplier, Nat.mod_one, Nat.ModEq.refl]
  | succ t ih =>
    rw [pow_succ] at hj ⊢
    refine Choose.choose_modEq_choose_mod_mul_choose_div_nat.trans ?_
    rw [Nat.mod_mul_left_mod, Nat.mod_mul_left_div_self,
        show (2 ^ t * 2 - 1 - j) % 2 = 1 - j % 2 by omega,
        show (2 ^ t * 2 - 1 - j) / 2 = 2 ^ t - 1 - j / 2 by omega,
        digit_choose, multiplier]
    exact (ih (j / 2) (s / 2) (by omega)).mul_left _

theorem constants (t s : ℕ) :
    Nat.choose (2 ^ t - 1) (s % 2 ^ t) ≡ 1 [MOD 2] := by
  have h : multiplier t 0 s = 1 := by
    induction t generalizing s with
    | zero => rfl
    | succ t ih => simp [multiplier, digit, ih]
  simpa only [Nat.sub_zero, h] using reserve_parity t 0 s (by positivity)

/-- The elementary symmetric polynomial of degree 2^b on a mask
of weight s gives its b-th bit. -/
theorem weight_bit (b s : ℕ) :
    Nat.choose s (2 ^ b) ≡ s / 2 ^ b % 2 [MOD 2] := by
  induction b generalizing s with
  | zero =>
    simp only [pow_zero, Nat.choose_one_right, Nat.div_one]
    exact (Nat.mod_modEq _ _).symm
  | succ b ih =>
    rw [pow_succ]
    refine Choose.choose_modEq_choose_mod_mul_choose_div_nat.trans ?_
    rw [Nat.mul_mod_left, Nat.choose_zero_right, one_mul,
        Nat.mul_div_cancel _ (by decide : 0 < 2), mul_comm (2 ^ b) 2,
        ← Nat.div_div_eq_div_mul]
    exact ih (s / 2)

#print axioms weight_bit
#print axioms reserve_parity
#print axioms cost_eq
#print axioms constants

end Filled
