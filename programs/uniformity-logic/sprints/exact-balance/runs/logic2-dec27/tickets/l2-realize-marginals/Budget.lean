import Std

/-! Exact boundaries used in the hand arguments. -/
namespace HistoryBudget

theorem moveTicks (N : Nat) :
    1 + N + (N + 1) + 1 + N + 1 = 3 * N + 4 := by
  omega

theorem separateSides (N M : Nat) : 3 * N + 5 ≠ 3 * M + 6 := by
  omega

theorem deadline (H : Nat) (h : 12 ≤ H) :
    let N := (H - 4) / 3
    1 ≤ N ∧ 3 * N + 4 ≤ H ∧ H < 3 * (N + 1) + 4 ∧ H ≤ 6 * N := by
  dsimp
  omega

theorem suffix (m a : Nat) :
    m * 2 ^ a + (2 ^ a - 1) + 1 = (m + 1) * 2 ^ a := by
  have h : 0 < 2 ^ a := Nat.pow_pos (by decide)
  rw [Nat.add_mul, Nat.one_mul]
  omega

theorem choices (e x a j : Nat) (band : 2 ^ (2 * e + 2 * x + a + 2) ≤ j) :
    e * 2 ^ a ≤ j := by
  have he : e ≤ 2 ^ (2 * e + 2 * x + 2) := by
    have := Nat.lt_two_pow_self (n := 2 * e + 2 * x + 2)
    omega
  have step := Nat.mul_le_mul_right (2 ^ a) he
  rw [← Nat.pow_add, show 2 * e + 2 * x + 2 + a = 2 * e + 2 * x + a + 2 by omega] at step
  exact Nat.le_trans step band

/-- Use expansion at least 1/Q. A medium union cannot be separated by f edges. -/
theorem noCut (N Q a f right near : Nat)
    (medium : N ≤ 4 * a) (few : 8 * (f * Q) < N)
    (mate : right ≤ a + f) (neighbour : near ≤ right + f)
    (expand : a * Q + a ≤ near * Q) : False := by
  have h : near * Q ≤ (a + f + f) * Q :=
    Nat.mul_le_mul_right Q (Nat.le_trans neighbour (Nat.add_le_add_right mate _))
  rw [Nat.add_mul, Nat.add_mul] at h
  omega

theorem balanced (c s : Nat) (hc : 1 ≤ c) (hs : 1 ≤ s) :
    let area := s ^ 2
    1 + (c * area - 1) + c * area = 2 * c * area ∧
    2 * (1 + (c * area - 1)) = 2 * c * area := by
  have h := Nat.mul_pos hc (Nat.pow_pos (n := 2) hs)
  dsimp
  rw [Nat.mul_assoc]
  omega

#print axioms moveTicks
#print axioms separateSides
#print axioms deadline
#print axioms suffix
#print axioms choices
#print axioms noCut
#print axioms balanced
end HistoryBudget
