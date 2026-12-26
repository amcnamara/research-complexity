import Std

/- Finite arithmetic of the expected NOT conversion. Scores, costs and
   sample sums are natural numbers. Probabilities are handled in the note. -/
namespace MeanBudget

theorem powAbove (j : Nat) : j + 1 ≤ 2^j := by
  induction j with
  | zero => decide
  | succ j ih => rw [Nat.pow_succ]; omega

theorem below (q j : Nat) (lo : q ≤ j) :
    j * (2^q - 1) ≤ q * (2^j - 1) := by
  induction j with
  | zero => simp
  | succ j ih =>
    by_cases h : q ≤ j
    case neg =>
      have : q = j + 1 := by omega
      subst q
      exact Nat.le_refl _
    have step : 2^q - 1 ≤ q * 2^j := by
      by_cases z : q = 0
      · simp [z]
      have a := Nat.pow_le_pow_right (by decide : 0 < 2) h
      have b := Nat.mul_le_mul_right (2^j) (show 1 ≤ q by omega)
      rw [Nat.one_mul] at b
      omega
    have nonzero := powAbove j
    have diff : 2^(j+1) - 1 = (2^j - 1) + 2^j := by rw [Nat.pow_succ]; omega
    rw [diff, Nat.mul_add, Nat.succ_mul]
    exact Nat.add_le_add (ih h) step

theorem price (q j : Nat) :
    j * min (2^j) (2^q - 1) ≤ q * (2^j - 1) := by
  by_cases lo : q ≤ j
  · exact Nat.le_trans (Nat.mul_le_mul_left j (Nat.min_le_right _ _)) (below q j lo)
  have room := powAbove j
  calc
    _ ≤ j * 2^j := Nat.mul_le_mul_left _ (Nat.min_le_left _ _)
    _ ≤ (j+1)*(2^j-1) := by
      have e : j * (2^j - 1) + j = j * 2^j := by
        have h := Nat.mul_add j (2^j-1) 1
        rw [Nat.sub_add_cancel (by omega : 1 ≤ 2^j), Nat.mul_one] at h
        exact h.symm
      rw [Nat.succ_mul]
      omega
    _ ≤ q*(2^j-1) := Nat.mul_le_mul_right _ (by omega)

theorem strictMargin (T R g : Nat) (pos : 0 < R) (h : T < R * g) :
    T / R + 1 ≤ g := by
  rw [Nat.mul_comm] at h
  exact (Nat.div_lt_iff_lt_mul pos).mpr h

theorem recordBound (A T R : Nat) (pos : 0 < R) (cost : A ≤ T) :
    A / (T / R + 1) < R := by
  apply (Nat.div_lt_iff_lt_mul (Nat.succ_pos (T / R))).mpr
  rw [Nat.mul_comm]
  exact Nat.lt_of_le_of_lt cost ((Nat.div_lt_iff_lt_mul pos).mp (Nat.lt_succ_self (T / R)))

theorem decode (K w A Y r : Nat) (fits : w ≤ K)
    (cell : r*w ≤ A) (nextCell : A < (r+1)*w)
    (gap : 2*Y + w ≤ K ∨ K + w ≤ 2*Y) :
    (r+1)*w + (K-w)/2 ≤ A+Y ↔ K+w ≤ 2*Y := by
  rw [Nat.succ_mul] at nextCell ⊢
  omega

#print axioms price
#print axioms strictMargin
#print axioms recordBound
#print axioms decode
end MeanBudget
