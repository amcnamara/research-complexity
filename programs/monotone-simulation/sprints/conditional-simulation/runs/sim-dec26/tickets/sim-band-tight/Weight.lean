import Std

namespace Tight

/-- A strictly increasing integer map of a chain of length d into
    d + slack consecutive layers cannot shift a point beyond the slack. -/
theorem displacement (t : Nat → Nat) (P d slack i : Nat)
    (lo : P ≤ t 0) (hi : t (d-1) < P+d+slack) (mem : i < d)
    (inc : ∀ j, j+1 < d → t j < t (j+1)) :
    P+i ≤ t i ∧ t i ≤ P+i+slack := by
  have dist : ∀ a b, a ≤ b → b < d → t a + (b-a) ≤ t b := by
    intro a b
    induction b with
    | zero =>
      intro h _
      have e : a = 0 := by omega
      simp [e]
    | succ j ih =>
      intro h h'
      by_cases h₀ : a = j+1
      · simp [h₀]
      · have prev := ih (by omega) (by omega)
        have now := inc j h'
        omega
  have left := dist 0 i (by omega) mem
  have right := dist i (d-1) (by omega) (by omega)
  omega

theorem aligned (t : Nat → Nat) (P d i : Nat)
    (lo : P ≤ t 0) (hi : t (d-1) < P+d) (mem : i < d)
    (inc : ∀ j, j+1 < d → t j < t (j+1)) :
    t i = P+i := by
  have h := displacement t P d 0 i lo hi mem inc
  omega

/-- Count falls, including a possible fall from the bit just before
    this list. This deals with joins, not just internal drops. -/
def falls (last : Bool) : List Bool → Nat
  | [] => 0
  | x :: xs => (if last && !x then 1 else 0) + falls x xs

def rows : Nat → List Bool
  | 0 => []
  | k+1 => false :: true :: rows k

theorem afterOne (k : Nat) (tail : List Bool) :
    falls true (rows k ++ tail) = k + falls true tail := by
  induction k with
  | zero => simp [rows]
  | succ k ih =>
    simp [rows, falls, ih]
    omega

theorem exactCharge (k : Nat) (tail : List Bool) :
    1 + falls false (rows (k+1) ++ tail) = k+1 + falls true tail := by
  rw [rows]
  simp [falls, afterOne]
  omega

theorem joined (a b : Nat) : rows a ++ rows b = rows (a+b) := by
  induction a with
  | zero => simp [rows]
  | succ a ih => simp [rows, ih, Nat.succ_add]

#print axioms displacement
#print axioms aligned
#print axioms afterOne
#print axioms exactCharge
#print axioms joined

end Tight
