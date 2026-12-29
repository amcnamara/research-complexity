import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Integer lemmas for the supplied-face reduction. The certificate circuit
sets the active rows. Each active row contributes +1 on one side and -1
on the other. The public pair contributes no charge and two actual faces. -/

namespace ShortBand

theorem fits (V M i : ℕ) (room : M ≤ V) (word : i < M) :
    let y := V+2+i
    V+1 < y ∧ y < 2*V+2 ∧ y-(V+1) = i+1 ∧ i+1 ≤ M ∧ M < V+1 := by
  dsimp
  omega

/-- An active row indexed by a minimum word is a closest charged row.
The branch y = 0 allows every bottom endpoint. -/
theorem minimum (V M j y : ℕ) (room : M ≤ V) (live : j < M)
    (support : y = 0 ∨ ∃ i : ℕ, j ≤ i ∧ y = V+2+i) :
    j+1 ≤ (V+1-y)+(y-(V+1)) := by
  rcases support with h | ⟨i, hi, hy⟩ <;> omega

/-- Every right increment has sign of the old nonvanishing right sum.
This also covers a zero old left sum or a zero old right sum. -/
theorem charges (d L : ℤ) (active : 0 < L) :
    let r := d + (if 0 < d then L else -L)
    r ≠ 0 ∧ 1-r ≠ 0 ∧ (0 < r ↔ 0 < d) ∧
      (if 0 < r then 2*r-1 else 1-2*r) =
      (if 0 < d then 2*d-1 else 1-2*d) + 2*L := by
  dsimp
  split_ifs <;> omega

theorem counts (J E L : ℕ) (copy : 1 ≤ J) (endpt : 1 ≤ E) (word : 1 ≤ L) :
    let correct := J*E + 2*L + 1
    let other := 1
    correct + other = J*E + 2*L + 2 ∧
    correct - other = J*E + 2*L ∧
    3*(correct + other) ≤ 5*(correct - other) := by
  dsimp
  have h := Nat.mul_le_mul copy endpt
  omega

/-- Integer form of the high-margin test. -/
theorem margin (J E L A B : ℕ) (endpt : 1 ≤ E) (lt : A < B)
    (copies : 2*A ≤ (B-A)*(J+2*L)) :
    A*(J*E+2*L+2) ≤ B*(J*E+2*L) := by
  have ge : J ≤ J*E := by simpa using Nat.mul_le_mul_left J endpt
  have h := Nat.mul_le_mul_left (B-A) (Nat.add_le_add_right ge (2*L))
  have p : B = A + (B-A) := by omega
  calc
    _ = A*(J*E+2*L)+2*A := by ring
    _ ≤ A*(J*E+2*L)+(B-A)*(J*E+2*L) := by omega
    _ = (A+(B-A))*(J*E+2*L) := by ring
    _ = _ := by rw [← p]

#print axioms fits
#print axioms minimum
#print axioms charges
#print axioms counts
#print axioms margin
end ShortBand
