import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Finite promotion estimates. Each of a calls fixes at most c new triples.
   m is the final size of the list. b is the threshold for promotion. -/
namespace Promotion

theorem costs {h b c a m : ℕ} (hh : 1 ≤ h) (hc : 1 ≤ c)
    (threshold : b = 32 * h^2 * c)
    (promoted : m*b ≤ 2*h*b + c*a)
    (called : a ≤ h + h^2 * (m + 2*(b+c))) :
    a ≤ 16 * b * h^2 ∧ m ≤ 3 * b := by
  have one : 1 ≤ h^2 := Nat.one_le_pow _ _ hh
  have ch : h ≤ h^2 := by nlinarith
  have hb : 2*h ≤ b := by
    nlinarith [Nat.mul_le_mul_left (h^2) hc]
  have cb : c ≤ b := by
    nlinarith [Nat.mul_le_mul_left c one]
  have e : 32 * m * h^2 ≤ 64 * h * h^2 + a := by
    apply Nat.le_of_mul_le_mul_right _ (show 0 < c by omega)
    nlinarith [show m * b = m * (32 * h^2 * c) by rw [threshold],
      show 2*h*b = 2*h*(32*h^2*c) by rw [threshold]]
  have lo : h ≤ b * h^2 := by nlinarith
  have extra := Nat.mul_le_mul_left (h^2) cb
  have extra' := Nat.mul_le_mul_left (h^2) hb
  have cash : a ≤ 16 * b * h^2 := by nlinarith
  refine ⟨cash, ?_⟩
  apply Nat.le_of_mul_le_mul_right _ (show 0 < h^2 by omega)
  nlinarith

theorem three {h a m : ℕ} (hh : 1 ≤ h)
    (promoted : m*(32*h^3) ≤ 2*h*(32*h^3)+5*h*a)
    (called : a ≤ h+h^2*(m+2*(32*h^3+5*h))) :
    a ≤ 100*h^5 ∧ m ≤ 18*h^3 := by
  have one : 1 ≤ h^2 := Nat.one_le_pow _ _ hh
  have h3 : h ≤ h^3 := by simpa using Nat.pow_le_pow_right hh (show 1 ≤ 3 by decide)
  have h5 : h^3 ≤ h^5 := Nat.pow_le_pow_right hh (by decide)
  have e : 32*m*h^2 ≤ 64*h^3+5*a := by
    apply Nat.le_of_mul_le_mul_right _ (show 0 < h by omega)
    nlinarith
  have cash : a ≤ 100*h^5 := by nlinarith
  refine ⟨cash, ?_⟩
  apply Nat.le_of_mul_le_mul_right _ (show 0 < h^2 by omega)
  nlinarith

#print axioms costs
#print axioms three
end Promotion
