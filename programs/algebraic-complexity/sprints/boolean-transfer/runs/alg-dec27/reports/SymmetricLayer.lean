import Mathlib.Data.Nat.Choose.Lucas

/-! Numeric part of the symmetric-layer calculation. The recurrence operates
on integer weights. Its base case has degree one less than the word length. -/
namespace SymmetricLayer

theorem central (t : ℕ) :
    Nat.choose (2 * 2 ^ t - 1) (2 ^ t - 1) ≡ 1 [MOD 2] := by
  induction t with
  | zero => decide
  | succ t ih =>
    have hp : 0 < 2 ^ t := by positivity
    rw [pow_succ]
    refine Choose.choose_modEq_choose_mod_mul_choose_div_nat.trans ?_
    rw [show (2 * (2 ^ t * 2) - 1) % 2 = 1 by omega,
        show (2 ^ t * 2 - 1) % 2 = 1 by omega,
        show (2 * (2 ^ t * 2) - 1) / 2 = 2 * 2 ^ t - 1 by omega,
        show (2 ^ t * 2 - 1) / 2 = 2 ^ t - 1 by omega,
        Nat.choose_self, one_mul]
    exact ih

def selected : ℕ → ℕ → ℕ → ℕ
  | 0, n, w => Nat.choose w (n - 1)
  | t+1, n, w =>
      (if n % 2 = 0 then 1 else w % 2) * selected t (n / 2) (w / 2)

def gates : ℕ → ℕ → ℕ
  | 0, n => n - 2
  | t+1, n => n / 2 + gates t (n / 2) + n % 2

theorem width (t n : ℕ) (h : 2 * 2 ^ t ≤ n) : gates t n = n - 2 := by
  induction t generalizing n with
  | zero => rfl
  | succ t ih =>
    have hp : 0 < 2 ^ t := by positivity
    rw [pow_succ] at h
    rw [gates, ih (n/2) (by omega)]
    omega

theorem exactBit (t n w : ℕ) (h : 2 * 2 ^ t ≤ n) :
    Nat.choose w (n - 2 ^ t) ≡ selected t n w [MOD 2] := by
  induction t generalizing n w with
  | zero => simp only [pow_zero, selected, Nat.ModEq.refl]
  | succ t ih =>
    rw [pow_succ] at h ⊢
    refine Choose.choose_modEq_choose_mod_mul_choose_div_nat.trans ?_
    rw [show (n - 2 ^ t * 2) % 2 = n % 2 by omega,
        show (n - 2 ^ t * 2) / 2 = n / 2 - 2 ^ t by omega, selected]
    have hd : Nat.choose (w % 2) (n % 2) = (if n % 2 = 0 then 1 else w % 2) := by
      rcases Nat.mod_two_eq_zero_or_one n with h0 | h1
      · simp [h0]
      · simp [h1]
    rw [hd]
    exact (ih (n/2) (w/2) (by omega)).mul_left _

#print axioms central
#print axioms width
#print axioms exactBit
end SymmetricLayer
