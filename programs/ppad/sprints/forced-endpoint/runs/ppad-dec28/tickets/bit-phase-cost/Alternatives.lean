import Std

/-! The discrete recurrence in alternatives.md (2). Indices count alternatives
and free coordinates. The two coefficients may depend on both indices. -/
namespace PhaseCost

theorem remainder (D external hits p pow count : Nat)
    (many : D ≤ 8 * external) (few : 16 * hits ≤ D)
    (covered : external ≤ hits + 4 * p * pow * count) :
    D ≤ 64 * p * pow * count := by
  have scale : 64 * p * pow * count = 16 * (4 * p * pow * count) := by
    simp only [← Nat.mul_assoc]
  rw [scale]
  omega

theorem alternativeCount (I : Nat → Nat → Nat) (T d K : Nat) (pos : 0 < K)
    (empty : ∀ r ≤ d, I 0 r = 0)
    (fixed : ∀ t ≤ T, I t 0 ≤ 1)
    (step : ∀ t < T, ∀ r < d, I (t+1) (r+1) ≤ K * I (t+1) r + K * I t (r+1)) :
    ∀ t ≤ T, ∀ r ≤ d, I t r ≤ (2 * K) ^ (r + t - 1) := by
  have base : 0 < 2 * K := by omega
  intro t
  induction t with
  | zero =>
    intro _ r rd
    rw [empty r rd]
    exact Nat.zero_le _
  | succ t prev =>
    intro ts r
    induction r with
    | zero =>
      intro _
      exact Nat.le_trans (fixed _ ts) (Nat.pow_pos base)
    | succ r left =>
      intro rs
      have a := left (by omega)
      have b := prev (by omega) (r+1) rs
      rw [show r + (t+1) - 1 = r + t by omega] at a
      rw [show r+1 + t - 1 = r + t by omega] at b
      apply Nat.le_trans (step t ts r rs)
      apply Nat.le_trans (Nat.add_le_add (Nat.mul_le_mul_left K a)
        (Nat.mul_le_mul_left K b))
      rw [show r+1 + (t+1) - 1 = r + t + 1 by omega, Nat.pow_succ,
        Nat.mul_comm _ (2*K), Nat.mul_assoc, Nat.two_mul (K * _)]
      exact Nat.le_refl _

#print axioms remainder
#print axioms alternativeCount
end PhaseCost
