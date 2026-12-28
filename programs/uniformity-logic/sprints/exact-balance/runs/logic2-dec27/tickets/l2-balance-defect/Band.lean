import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Counting fields intersecting one scan and combining group budgets.
All parameters are natural numbers. For the field count B denotes b+1. -/
namespace Defect

/-- The relevant fields start at pos 0 through pos r. A field can
start before the window if its end still reaches the window. -/
theorem fieldCount (pos : ℕ → ℕ) (r w B left D : ℕ)
    (hw : 1 ≤ w) (hB : 0 < B)
    (sep : ∀ i < r, pos i + w * B ≤ pos (i+1))
    (first : left ≤ pos 0 + B) (last : pos r ≤ left + D) :
    r + 1 ≤ 2 + D / (w * B) := by
  have walk : ∀ i ≤ r, pos 0 + i * (w * B) ≤ pos i := by
    intro i
    induction i with
    | zero => simp
    | succ i ih =>
      intro hi
      rw [Nat.succ_mul, ← Nat.add_assoc]
      exact (Nat.add_le_add_right (ih (by omega)) _).trans (sep i hi)
  have h : B ≤ w * B := Nat.le_mul_of_pos_left B hw
  have hpos : 0 < w * B := Nat.mul_pos hw hB
  suffices (r - 1) * (w * B) ≤ D by
    have := (Nat.le_div_iff_mul_le hpos).mpr this
    omega
  rw [Nat.sub_mul, Nat.one_mul]
  have := walk r le_rfl
  omega

/-- The first estimate is the sum over all groups, cleared of
denominators. The remaining bounds include the rounding margins. -/
theorem budget (bits p k D C J H w b q : ℕ)
    (cost : bits * (w*b) ≤ D * (p * (w*b) + k))
    (groups : 4 * D * p ≤ q) (size : k ≤ C * J * H)
    (padding : H ≤ 8 * w * q^2) (grid : 128 * D * C * J * q ≤ b)
    (pos : 0 < w*b) :
    bits ≤ 2*q / 3 := by
  have a : 4 * (D * (p * (w*b))) ≤ q * (w*b) := by
    convert Nat.mul_le_mul_right (w*b) groups using 1
    ring
  have z : 16 * (D * k) ≤ q * (w*b) := by
    calc
      _ ≤ 16 * (D * (C * J * (8 * w * q^2))) :=
        Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ (size.trans (Nat.mul_le_mul_left _ padding)))
      _ = q * (w * (128 * D * C * J * q)) := by ring
      _ ≤ _ := Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ grid)
  rw [Nat.mul_add] at cost
  apply (Nat.le_div_iff_mul_le (by decide : 0 < 3)).mpr
  apply Nat.le_of_mul_le_mul_right _ pos
  rw [Nat.mul_assoc, Nat.mul_assoc, Nat.mul_left_comm bits]
  omega

#print axioms fieldCount
#print axioms budget
end Defect
