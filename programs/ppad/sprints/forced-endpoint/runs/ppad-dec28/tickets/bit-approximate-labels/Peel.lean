import Std

namespace LabelRouting

-- All incidences are counted, including parallel ones.
def used : List Nat → Nat
  | [] => 0
  | a :: xs => (if a = 0 then 0 else 1) + used xs

def singles : List Nat → Nat
  | [] => 0
  | a :: xs => (if a = 1 then 1 else 0) + singles xs

theorem incidences (xs : List Nat) :
    2 * used xs ≤ xs.sum + singles xs := by
  induction xs with
  | nil => decide
  | cons a xs ih =>
    simp only [used, singles, List.sum_cons]
    split <;> split <;> omega

-- Each removed record is incident to at most seventeen singletons.
theorem decrease {live left : Nat} {xs : List Nat}
    (deg : xs.sum = 17*live) (expands : 9*live < used xs)
    (account : singles xs + 17*left ≤ 17*live) :
    17*left ≤ 16*live := by
  have := incidences xs
  omega

theorem probability_constant : 2 * 3^10 * 80 * 9^8 < 70^8 := by decide

theorem many_rounds (f : Nat → Nat) (step : ∀ i, 17*f (i+1) ≤ 16*f i)
    (i k : Nat) : 17^k*f (i+k) ≤ 16^k*f i := by
  induction k with
  | zero => simp
  | succ k ih =>
    calc
      _ = 17^k*(17*f (i+k+1)) := by rw [Nat.pow_succ, Nat.mul_assoc, Nat.add_assoc]
      _ ≤ 17^k*(16*f (i+k)) := Nat.mul_le_mul_left _ (step _)
      _ = 16*(17^k*f (i+k)) := Nat.mul_left_comm _ _ _
      _ ≤ 16*(16^k*f i) := Nat.mul_le_mul_left _ ih
      _ = _ := by rw [Nat.pow_succ, Nat.mul_assoc, Nat.mul_left_comm]

theorem halve (f : Nat → Nat) (step : ∀ i, 17*f (i+1) ≤ 16*f i)
    (i : Nat) : 2*f (i+12) ≤ f i := by
  have h := many_rounds f step i 12
  simp only [Nat.reducePow] at h
  omega

theorem empty_after (f : Nat → Nat) (step : ∀ i, 17*f (i+1) ≤ 16*f i)
    (k : Nat) (size : f 0 < 2^k) : f (12*k) = 0 := by
  have chain : ∀ j : Nat, 2^j*f (12*j) ≤ f 0 := by
    intro j
    induction j with
    | zero => simp
    | succ j ih =>
      rw [Nat.mul_succ, Nat.pow_succ, Nat.mul_assoc]
      exact Nat.le_trans (Nat.mul_le_mul_left _ (halve f step (12*j))) ih
  by_cases h : f (12*k) = 0
  · exact h
  have bad := Nat.mul_le_mul_left (2^k) (show 1 ≤ f (12*k) by omega)
  have := chain k
  rw [Nat.mul_one] at bad
  omega

theorem chosen_batch (m : Nat) (big : 200 ≤ m) :
    80*(m/100) ≤ 8*((m+9)/10) ∧
    8*((m+9)/10) + m/16 + m/16 + 3 ≤ m := by
  omega

#print axioms decrease
#print axioms probability_constant
#print axioms empty_after
#print axioms chosen_batch

end LabelRouting
