import Std

/- Finite interfaces for the all-length circuit comparison. -/
namespace EventualBudgets

/-- The merged answer needs just two counts, including on a tie. -/
theorem oddCut (s y j : Nat) :
    2 * j + 1 ≤ 2 * s + (if y = 0 then 0 else 1) ↔
      j + 1 ≤ s ∨ (j ≤ s ∧ j + 1 ≤ s + y) := by
  split <;> omega

/-- The even and odd cuts from a single score count the rank and
    the rank plus the answer, before aggregation. -/
theorem localCuts (r j v : Nat) (bit : v ≤ 1) :
    (2 * j ≤ 2 * r + v ↔ j ≤ r) ∧
    (2 * j + 1 ≤ 2 * r + v ↔ j + 1 ≤ r + v) := by
  omega

/-- K is the number of possible transcripts in the smaller circuit.
    The source may use K times D transcripts, including its initial one. -/
theorem records (k d b : Nat) (hk : 1 ≤ k) (hb : 1 ≤ b)
    (cap : 4 * b ≤ d) :
    (3 * (k - 1) + 1) * (b - 1) + 1 ≤ k * d := by
  have h := Nat.mul_le_mul (show 3 * (k - 1) + 1 ≤ 3 * k by omega)
    (show b - 1 ≤ b by omega)
  have a := Nat.mul_le_mul_left k cap
  have p : 0 < k * b := Nat.mul_pos hk hb
  rw [Nat.mul_assoc] at h
  rw [Nat.mul_left_comm] at a
  omega

/-- The padding budget holds for the original copies, even before
    dropping inessential inputs. -/
theorem fits (t b w l n : Nat) (hb : t * l * b ≤ n) (hw : w ≤ l) :
    t * (b * w - 1) ≤ n := by
  have h := Nat.mul_le_mul_left t (Nat.sub_le (b * w) 1)
  rw [Nat.mul_comm b w, ← Nat.mul_assoc] at h
  rw [Nat.mul_comm b w]
  exact Nat.le_trans h (Nat.le_trans (Nat.mul_le_mul_right b (Nat.mul_le_mul_left t hw)) hb)

#print axioms oddCut
#print axioms localCuts
#print axioms records
#print axioms fits
end EventualBudgets
