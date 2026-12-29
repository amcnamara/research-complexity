import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! Exact inequalities for postselecting only matching answers and then
placing copies on the seam. The variables u and v count fixed faces. -/
namespace Margin

lemma grow (a b p : ℕ) (hab : b ≤ a) (h : (p+2)*b ≤ p*a) (i : ℕ) :
    (p+2*i)*b^i ≤ p*a^i := by
  induction i with
  | zero => simp
  | succ i ih =>
    calc
      _ = ((p+2)*b + 2*i*b)*b^i := by ring
      _ ≤ (p*a + 2*i*a)*b^i :=
        Nat.mul_le_mul_right _ (Nat.add_le_add h (Nat.mul_le_mul_left (2*i) hab))
      _ = ((p+2*i)*b^i)*a := by ring
      _ ≤ p*a^i*a := Nat.mul_le_mul_right _ ih
      _ = _ := by ring

/-- A relative difference at least 1/p gives a factor of three after p copies. -/
theorem triple (a b p : ℕ) (pos : 0 < p) (hab : b ≤ a)
    (gap : a+b ≤ p*(a-b)) : 3*b^p ≤ a^p := by
  have aux : (p+2)*b ≤ p*a := by
    rw [Nat.mul_sub] at gap
    by_cases z : a+b = 0
    · have : b = 0 := by omega
      simp [this]
    have h : a+b + p*b ≤ p*a := by omega
    nlinarith
  apply Nat.le_of_mul_le_mul_left _ pos
  calc
    p*(3*b^p) = (p+2*p)*b^p := by ring
    _ ≤ _ := grow a b p hab aux p

/-- Across t groups, both counts are exact powers. -/
theorem amplify (a b p t : ℕ) (pos : 0 < p) (hab : b ≤ a)
    (gap : a+b ≤ p*(a-b)) : 2^t*b^(p*t) ≤ a^(p*t) := by
  have h : 2*b^p ≤ a^p := by
    have := triple a b p pos hab gap
    omega
  rw [pow_mul, pow_mul, ← mul_pow]
  exact Nat.pow_le_pow_left h _

/-- a is the larger amplified count. The geometry adds u, v fixed votes.
Either order of (1,2) is covered. The relative deficit is at most 4/c. -/
theorem overhead (a b c u v : ℕ) (pa : 1 ≤ a) (pc : 8 ≤ c)
    (h : c*b ≤ a) (hv : v ≤ 2) :
    let big := 2*c*a + u
    let small := 2*c*b + v
    small < big ∧ c*(2*small) ≤ 4*(big+small) := by
  dsimp
  have h₁ : c * (2*c*b+v) ≤ 4*c*a := by
    have h₂ := Nat.mul_le_mul_left (2*c) h
    have h₃ := Nat.mul_le_mul_left c hv
    have h₄ := Nat.mul_le_mul_left c pa
    nlinarith
  constructor
  · have h₂ := Nat.mul_le_mul_right (2*c*b+v) pc
    have h₃ : 0 < c*a := by positivity
    nlinarith
  · nlinarith

/-- If all full faces lie in one half the absolute difference is one. -/
theorem literal (lp lm rp rm : ℤ) (total : lp-lm+rp-rm=1)
    (same : (lp=0 ∧ lm=0) ∨ (rp=0 ∧ rm=0)) :
    |(rp+lm)-(rm+lp)| = 1 := by
  rcases same with h|h
  · rw [show rp+lm-(rm+lp) = 1 by omega, abs_of_pos (by decide : (0:ℤ) < 1)]
  · rw [show rp+lm-(rm+lp) = -1 by omega, abs_neg, abs_of_pos (by decide : (0:ℤ) < 1)]

/-- On the dense strip, e of M replicated words are wrong. Even if both
fixed votes of the same kind are wrong, the deficit is at most 1/L. -/
theorem dense (M e L : ℕ) (accuracy : 4*L*e ≤ M) (copies : 4*L ≤ M) :
    L*(2*(2*e+2)) ≤ 2*M+3 ∧ 4*4*(72*M) ≤ 576*(2*M+3) := by
  constructor <;> nlinarith

#print axioms triple
#print axioms amplify
#print axioms overhead
#print axioms literal
#print axioms dense
end Margin
