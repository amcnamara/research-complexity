import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Numerical implications in the equal-width and fine-count comparisons.
The hypotheses on the labels come from separate arguments about the gaps.
-/
namespace UnaryWindow

-- At step one the gap is odd after division by d. At step two it is even.
theorem distinct {d a b u v : ℕ} (hd : 0 < d)
    (h : b = a + 1 ∨ b = a + 2) (h' : v = u + 1 ∨ v = u + 2)
    (equal : d * b^2 - d * a^2 = d * v^2 - d * u^2) :
    a = u ∧ b = v := by
  have one (x : ℕ) : d * (x + 1)^2 - d * x^2 = d * (2*x + 1) := by
    rw [show d * (x + 1)^2 = d * (2*x + 1) + d * x^2 by ring, Nat.add_sub_cancel]
  have two (x : ℕ) : d * (x + 2)^2 - d * x^2 = d * (4*x + 4) := by
    rw [show d * (x + 2)^2 = d * (4*x + 4) + d * x^2 by ring, Nat.add_sub_cancel]
  rcases h with rfl|rfl <;> rcases h' with rfl|rfl <;>
    simp only [one, two] at equal <;>
    have reduced := Nat.eq_of_mul_eq_mul_left hd equal <;> omega

-- If P and R are powers of two, every label count from K to M+1
-- has the same fixed bit width. M+1 is independent of the payload.
theorem interval {P R s d k K M : ℕ}
    (hp : 0 < P) (hd : P ≤ d) (ratio : 32*d ≤ 33*P)
    (big : 128 ≤ R) (lo : 9*R < 8*s) (hi : 8*s < 10*R)
    (left : s ≤ k+1) (right : k ≤ s+3)
    (kgap : d * (k-2)^2 < K) (last : M < d * (k+2)^2) :
    P * R^2 < K ∧ M+1 < 2 * P * R^2 := by
  constructor
  · have hk : R < k-2 := by omega
    have hsq : R^2 < (k-2)^2 := Nat.pow_lt_pow_left hk (by decide)
    exact lt_of_lt_of_le (Nat.mul_lt_mul_of_pos_left hsq hp)
      (le_trans (Nat.mul_le_mul_right _ hd) kgap.le)
  · have hk : 3*(k+2) < 4*R := by omega
    have hsq : (3*(k+2))^2 < (4*R)^2 := Nat.pow_lt_pow_left hk (by decide)
    have bound : 8*(M+1) < 8*(2*P*R^2) := calc
      8*(M+1) ≤ 8 * (d * (k+2)^2) := Nat.mul_le_mul_left _ last
      _ = 8*d * (k+2)^2 := by ring
      _ ≤ 9*P * (k+2)^2 := Nat.mul_le_mul_right _ (by omega)
      _ = P * (3*(k+2))^2 := by ring
      _ < P * (4*R)^2 := Nat.mul_lt_mul_of_pos_left hsq hp
      _ = 8*(2*P*R^2) := by ring
    omega

theorem margin {d s e : ℕ} (hd : 0 < d) (hs : 128 ≤ s)
    (err : e^2 ≤ d * s^2) : 2*e < 4*d*(s-4) := by
  have u : e ≤ d*s := by
    have h : e^2 ≤ (d*s)^2 := calc
      _ ≤ d * s^2 := err
      _ ≤ d^2 * s^2 := Nat.mul_le_mul_right _ (by nlinarith)
      _ = _ := by ring
    by_contra! bad
    exact (not_lt_of_ge h) (Nat.pow_lt_pow_left bad (by decide))
  calc
    2*e ≤ 2*(d*s) := by omega
    _ = d*(2*s) := by ring
    _ < d*(4*(s-4)) := Nat.mul_lt_mul_of_pos_left (by omega) hd
    _ = _ := by ring

theorem threshold {L K z e gap : ℕ} {hit : Prop} (sep : 2*e < gap)
    (yes : hit → L+1 ≤ K) (no : ¬hit → K + gap = L + 1)
    (near : K ≤ z+e ∧ z ≤ K+e) : 2*L+1 < 2*z+gap ↔ hit := by
  constructor
  · intro high
    by_contra miss
    have low := no miss
    omega
  · intro h
    have high := yes h
    omega

#print axioms distinct
#print axioms interval
#print axioms margin
#print axioms threshold
end UnaryWindow
