import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Counts for the mixed construction and the common retained-pair induction. -/
namespace PairSchedule

/-- There are three sets of size H in addition to the padding and the bank.
The prefix bounds hold with slack, even when the order is odd. -/
theorem roles (v : ℕ) (large : 4096 ≤ v) :
    let h := (v + 1) / 2
    let H := v / 10
    let s := h - H
    let B := v - h - 2 * H
    let a := B / 16
    s + 3 * H + B = v ∧ 3 * H ≤ B ∧ B ≤ 3 * H + 4 ∧
    64 * a ≥ v ∧ 3 * (H - 1 + a) ≥ B ∧ 2 * (H + B / 8) ≤ B ∧
    2048 * (a * a) ≥ B * v ∧ v * (v - 1) / 2 ≤ 64 * (H * H) := by
  dsimp only
  refine ⟨by omega, by omega, by omega, by omega, by omega, by omega, ?_, ?_⟩
  · have le : v ≤ 64 * ((v - (v + 1) / 2 - 2 * (v / 10)) / 16) := by omega
    have half : v - (v + 1) / 2 - 2 * (v / 10) ≤
        32 * ((v - (v + 1) / 2 - 2 * (v / 10)) / 16) := by omega
    nlinarith [Nat.mul_le_mul half le]
  · have small : v ≤ 11 * (v / 10) := by omega
    have sq := Nat.mul_le_mul small small
    have lower : 2 * (v * (v - 1) / 2) ≤ v * (v - 1) := by omega
    nlinarith [Nat.mul_le_mul_left v (Nat.sub_le v 1)]

def sync (base H a p m r : ℕ) : ℕ :=
  base + H * (a + r * m) + 2 * H * (p + r * (m - 1)) + r * H

/-- A core row and the corresponding outside row at synchronization have
the same degree. The full-block weight includes every scheduled step. -/
theorem block (base H a s m r t b : ℕ) (pos : 0 < m)
    (core : 2 * t ≤ H) (matchings : b * t ≤ H) :
    let p := H - 1 + a
    let L := 2 * m + b * (2 * m - 1)
    s + (H - 1) + (a + r * m) = s + (p + r * (m - 1)) + r ∧
    sync base H a p m (r + 1) = sync base H a p m r + H * (3 * m - 1) ∧
    sync base H a p m r + t * L ≤ sync base H a p m (r + 1) := by
  obtain ⟨j, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : m ≠ 0)
  dsimp only [sync]
  rw [show 2 * (j + 1) - 1 = 2 * j + 1 by omega,
      show 3 * (j + 1) - 1 = 3 * j + 2 by omega, show j.succ - 1 = j by omega,
      Nat.succ_eq_add_one j]
  refine ⟨by ring, by ring, ?_⟩
  nlinarith [Nat.mul_le_mul_right (j + 1) core,
             Nat.mul_le_mul_right (2 * j + 1) matchings]

def retained (keep : ℕ → Bool) : ℕ → ℕ
  | 0 => 0
  | i + 1 => retained keep i + if keep i then 1 else 0

/-- Good states are the available yes graphs just before the next step.
On a hit the chosen name is at most the old weight, the no still meets
the lower cut, and a tied rank would bound its weight by that same name.
The next state can include a synchronization gap after the restoration. -/
theorem obstruction {G : Type} (K : ℕ) (keep : ℕ → Bool)
    (good : ℕ → G → Prop) (rank weight : G → ℕ)
    (initial : ∃ x, good 0 x)
    (budget : ∀ x, rank x < retained keep K)
    (fill : ∀ i x, i < K → good i x →
      ∃ z, good (i+1) z ∧ rank x ≤ rank z)
    (hit : ∀ i x, i < K → good i x → keep i = true → rank x = retained keep i →
      ∃ j y z, j ≤ weight x ∧ weight x < weight y ∧ rank x ≤ rank y ∧
        (rank y = rank x → weight y ≤ j) ∧ rank y ≤ rank z ∧ good (i+1) z) :
    False := by
  have progress : ∀ i, i ≤ K → ∃ x, good i x ∧ retained keep i ≤ rank x := by
    intro i
    induction i with
    | zero =>
      obtain ⟨x, hx⟩ := initial
      exact fun _ => ⟨x, hx, Nat.zero_le _⟩
    | succ i ih =>
      intro hi
      obtain ⟨x, hx, hr⟩ := ih (by omega)
      rw [retained]
      by_cases h : keep i = true ∧ rank x = retained keep i
      · obtain ⟨j, y, z, hj, hy, hlo, tie, hup, hz⟩ := hit i x hi hx h.1 h.2
        have neq : rank y ≠ rank x := fun he => by have := tie he; omega
        exact ⟨z, hz, by rw [if_pos h.1]; omega⟩
      · obtain ⟨z, hz, hup⟩ := fill i x hi hx
        refine ⟨z, hz, ?_⟩
        split
        · next k =>
            have ne : rank x ≠ retained keep i := fun eq => h ⟨k, eq⟩
            omega
        · omega
  obtain ⟨x, _, exceed⟩ := progress K le_rfl
  exact (Nat.not_lt_of_ge exceed) (budget x)

#print axioms roles
#print axioms block
#print axioms obstruction
end PairSchedule
