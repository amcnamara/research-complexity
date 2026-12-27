import Mathlib.NumberTheory.SumFourSquares
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Arithmetic for eight headless squares. N denotes half of the graph size. -/
namespace Headless

def pair (a p m x : ℕ) := (a + p * (m - x)) ^ 2 + (a + p * (m + x)) ^ 2

def area (a p m x y z w : ℕ) :=
  pair a p m x + pair a p m y + pair a p m z + pair a p m w

private lemma symmetric (a p m x : ℕ) (hx : x ≤ m) :
    pair a p m x = 2 * (a + p * m) ^ 2 + 2 * p ^ 2 * x ^ 2 := by
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le hx
  unfold pair
  rw [Nat.add_sub_cancel_left]
  ring

private lemma interval (c a p N : ℕ) (hc : 0 < c) (hp : 0 < p)
    (hN : 8 * c * (a + p * max a 17) ^ 2 ≤ N) :
    ∃ m : ℕ, max a 17 ≤ m ∧ 8 * c * (a + p * m) ^ 2 ≤ N ∧
      N < 8 * c * (a + p * m + p) ^ 2 := by
  have someUpper : ∃ k : ℕ, N < 8 * c * (a + p * k) ^ 2 := by
    refine ⟨N + 1, ?_⟩
    have h : N + 1 ≤ a + p * (N + 1) :=
      le_trans (Nat.le_mul_of_pos_left _ hp) (Nat.le_add_left _ _)
    have h' := Nat.le_mul_of_pos_left ((a + p * (N + 1)) ^ 2)
      (show 0 < 8 * c by positivity)
    nlinarith [Nat.pow_le_pow_left h 2]
  have hi := Nat.find_spec someUpper
  have hlo : max a 17 < Nat.find someUpper := by
    by_contra! h
    have h' := Nat.mul_le_mul_left (8 * c)
      (Nat.pow_le_pow_left (Nat.add_le_add_left (Nat.mul_le_mul_left p h) a) 2)
    omega
  let m := Nat.find someUpper - 1
  have hm : m + 1 = Nat.find someUpper := by omega
  have hmin := Nat.find_min someUpper (show m < Nat.find someUpper by omega)
  refine ⟨m, by omega, le_of_not_gt hmin, ?_⟩
  rw [← hm, Nat.mul_succ, ← add_assoc] at hi
  exact hi

/-- Positive fixed step p suffices. All eight indices m ± offset are nonnegative.
    The remainder is in units of votes. -/
theorem pack (c a p N : ℕ) (hc : 0 < c) (hp : 0 < p)
    (hN : 8 * c * (a + p * max a 17) ^ 2 ≤ N) :
    ∃ m x y z w r : ℕ, x ≤ m ∧ y ≤ m ∧ z ≤ m ∧ w ≤ m ∧
      r < 2 * c * p ^ 2 ∧ N = c * area a p m x y z w + r := by
  obtain ⟨m, hm, low, high⟩ := interval c a p N hc hp hN
  let L := 2 * c * p ^ 2
  let R := N - 8 * c * (a + p * m) ^ 2
  have hL : 0 < L := by unfold L; positivity
  have hR : R + 8 * c * (a + p * m) ^ 2 = N := Nat.sub_add_cancel low
  let q := R / L
  have hq : R % L + L * q = R := Nat.mod_add_div _ _
  have ha : a ≤ p * m := le_trans (by omega : a ≤ m) (Nat.le_mul_of_pos_left _ hp)
  have span : R ≤ L * (16 * m + 4) := by
    have gap := Nat.mul_le_mul_left (16 * c * p) ha
    unfold L
    linarith only [gap, high, hR]
  have small : q ≤ 16 * m + 4 :=
    Nat.le_of_mul_le_mul_left (by omega : L * q ≤ L * (16 * m + 4)) hL
  have bound : q ≤ m ^ 2 := by
    have h17 : 17 ≤ m := by omega
    nlinarith
  obtain ⟨x, y, z, w, hs⟩ := Nat.sum_four_squares q
  have fits : ∀ t : ℕ, t ^ 2 ≤ q → t ≤ m := by
    intro t ht
    by_contra! h
    nlinarith
  have hx := fits x (by omega)
  have hy := fits y (by omega)
  have hz := fits z (by omega)
  have hw := fits w (by omega)
  refine ⟨m, x, y, z, w, R % L, hx, hy, hz, hw, Nat.mod_lt _ hL, ?_⟩
  rw [← hq] at hR
  unfold area
  rw [symmetric _ _ _ _ hx, symmetric _ _ _ _ hy, symmetric _ _ _ _ hz,
      symmetric _ _ _ _ hw, ← hR, ← hs]
  unfold L
  ring

/-- Graph accounting hypotheses: one short block per corner and all eight
    corner tails silent. The remaining isolates never vote. -/
theorem ledger (c N S r n b : ℕ) (p : ℕ) (packed : N = c * S + r)
    (residue : r < 2 * c * p ^ 2) (vertices : n + 8 = 2 * (c * S) + (8 + 2 * r))
    (votes : b + 8 * c = c * S) :
    n = 2 * N ∧ N = b + (8 * c + r) ∧ N - b ≤ 8 * c + 2 * c * p ^ 2 - 1 := by
  omega

#print axioms pack
#print axioms ledger
end Headless
