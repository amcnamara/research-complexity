import Std

/- The hypotheses on exact spectra and length selection are inputs.
   The two window arguments below concern sizes only. -/
namespace BalanceBands

def ticks (d i : Nat) := (i+2)^d + 2*(i+2)
def half (c d i : Nat) := c * (ticks d i)^2

variable {a c d i j : Nat}

theorem growing (hc : 0 < c) (h : i < j) : half c d i < half c d j := by
  have h₁ := Nat.pow_le_pow_left (Nat.add_le_add_right (Nat.le_of_lt h) 2) d
  have h₂ : ticks d i < ticks d j := by unfold ticks; omega
  exact Nat.mul_lt_mul_of_pos_left (Nat.pow_lt_pow_left h₂ (by decide : 2 ≠ 0)) hc

theorem separated (hc : 0 < c) (hd : 1 ≤ d) (hi : 0 < i) (h : 4*i ≤ a) :
    2 * half c d i < half c d a := by
  have p : 2 ≤ 2^d := Nat.pow_le_pow_right (n := 2) (by decide) hd
  have q := Nat.pow_le_pow_left (show 2*(i+2) ≤ a+2 by omega) d
  rw [Nat.mul_pow] at q
  have r := Nat.mul_le_mul_right ((i+2)^d) p
  have t : 2*ticks d i ≤ ticks d a := by unfold ticks; omega
  have u := Nat.pow_le_pow_left t 2
  rw [Nat.mul_pow] at u
  have v := Nat.mul_le_mul_left c u
  rw [← Nat.mul_assoc, Nat.mul_comm c, Nat.mul_assoc] at v
  have pos : 0 < c * ticks d i ^ 2 :=
    Nat.mul_pos hc (Nat.pow_pos (by unfold ticks; omega))
  unfold half
  omega

def window (Q : Nat → Prop) (n : Nat) := ∃ m, n ≤ m ∧ m ≤ 2*n ∧ Q m

theorem prefixQuery (P Q : Nat → Prop) (hc : 0 < c) (hd : 1 ≤ d)
    (spectrum : ∀ m, Q m ↔ ∃ i, 0 < i ∧ P i ∧ m = 2 * half c d i)
    (older : ∀ i, P i → i < a → 4*i ≤ a) :
    (∃ k, a ≤ k ∧ k ≤ j ∧ window Q (half c d k)) ↔
    ∃ i, a ≤ i ∧ i ≤ j ∧ 0 < i ∧ P i := by
  constructor
  · rintro ⟨k, ak, kj, m, lo, up, qm⟩
    obtain ⟨i, hi, pi, eq⟩ := (spectrum m).mp qm
    have ai : a ≤ i := by
      apply Nat.le_of_not_gt
      intro bad
      have lt : i < a := by omega
      have u := separated hc hd hi (Nat.le_trans (older i pi lt) ak)
      omega
    have ij : i ≤ j := by
      apply Nat.le_of_not_gt
      intro bad
      have u := growing (d := d) hc (show k < i by omega)
      omega
    exact ⟨i, ai, ij, hi, pi⟩
  · rintro ⟨i, ai, ij, hi, pi⟩
    exact ⟨i, ai, ij, 2 * half c d i, by omega, by omega,
      (spectrum _).mpr ⟨i, hi, pi, rfl⟩⟩

theorem short (P Q : Nat → Prop) (G : Nat → Nat) (w z : Nat)
    (inc : ∀ x y, x < y → G x < G y)
    (spectrum : ∀ m, Q m ↔ ∃ i, P i ∧ m = G i)
    (margin : 2*z*w < G j) (gap : G j ≤ 2*z*(G (j+1)-G j)) :
    (∃ m, G j ≤ m ∧ m ≤ G j + w ∧ Q m) ↔ P j := by
  have h := Nat.lt_of_mul_lt_mul_left (Nat.lt_of_lt_of_le margin gap)
  constructor
  · rintro ⟨m, lo, up, qm⟩
    obtain ⟨i, pi, eq⟩ := (spectrum m).mp qm
    have same : i = j := by
      rcases Nat.lt_trichotomy i j with lt | e | gt
      · have := inc i j lt
        omega
      · exact e
      · rcases Nat.eq_or_lt_of_le (show j+1 ≤ i by omega) with e | l
        · rw [← e] at eq
          omega
        · have := inc _ _ l
          omega
    exact same ▸ pi
  · intro pj
    exact ⟨G j, by omega, by omega, (spectrum _).mpr ⟨j, pj, rfl⟩⟩

end BalanceBands
