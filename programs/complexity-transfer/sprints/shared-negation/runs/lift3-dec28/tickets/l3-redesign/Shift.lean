import Mathlib.Data.Nat.Basic

namespace RankShift

/-- b is the number of selector leaves. Ranges include endpoints. -/
theorem capacity (v D b r z : ℕ) (hd : 10000*D ≤ 9*v) (hb : v ≤ 4096*b)
    (hr : r ≤ D) :
    (16*z < b → r + 4*z < 4*b) ∧ (4*z < b → r + 5*z < 5*b) := by
  constructor <;> intro hz <;> omega

/-- Shifted threshold comparison can be produced entirely by positive
thresholds on z and r, with an inclusive bound M on z. -/
theorem threshold (r w z M a : ℕ) (hz : z ≤ M) :
    a ≤ r + w*z ↔ ∃ j ≤ M, j ≤ z ∧ a - w*j ≤ r := by
  constructor
  · intro h
    exact ⟨z, hz, le_rfl, by omega⟩
  · rintro ⟨j, _, hj, hr⟩
    have h := Nat.mul_le_mul_left w hj
    omega

/-- A common selected leaf on live rank-zero inputs of opposite sign must
equal the shift, regardless of either inner computation. -/
def guarded (w z leaf : ℕ) (inner : Prop) : Prop :=
  w*leaf ≤ w*z ∧ (w*leaf + w ≤ w*z ∨ inner)

theorem forced {w z leaf : ℕ} (hw : 0 < w) {yes no : Prop}
    (p : guarded w z leaf yes) (n : ¬ guarded w z leaf no) :
    leaf = z := by
  have h : leaf ≤ z := Nat.le_of_mul_le_mul_left p.1 hw
  by_contra ne
  have hlt : leaf + 1 ≤ z := by omega
  have hmul := Nat.mul_le_mul_left w hlt
  rw [Nat.mul_add, Nat.mul_one] at hmul
  exact n ⟨p.1, Or.inl hmul⟩

#print axioms capacity
#print axioms threshold
#print axioms forced

end RankShift
