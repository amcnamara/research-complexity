import Std

namespace Tails

/- A is the upper tail at the yes position, B at its successor.
   Integer units suffice for the transition inequality. -/
theorem advance (A B : Nat → Nat → Nat) (j d e : Nat)
    (yes : ∀ i, i ≤ j → ∀ t, A i t ≤ B i (t+d) + e)
    (no : ∀ i, i < j → ∀ t, B i t ≤ A (i+1) t + e) :
    A 0 0 ≤ B j ((j+1)*d) + (2*j+1)*e := by
  induction j with
  | zero =>
    simpa using yes 0 (Nat.le_refl 0) 0
  | succ j ih =>
    have h := ih (fun i hi => yes i (by omega)) (fun i hi => no i (by omega))
    have t := no j (by omega) ((j+1)*d)
    have u := yes (j+1) (by omega) ((j+1)*d)
    rw [Nat.succ_mul (j+1), show 2*(j+1)+1 = (2*j+1)+1+1 by omega,
        Nat.succ_mul (2*j+1+1), Nat.succ_mul (2*j+1)]
    omega

theorem capacity (A B : Nat → Nat → Nat) (j d e n : Nat)
    (yes : ∀ i, i ≤ j → ∀ t, A i t ≤ B i (t+d) + e)
    (no : ∀ i, i < j → ∀ t, B i t ≤ A (i+1) t + e)
    (endpoints : ∀ t, n < t → B j t = 0)
    (small : (2*j+1)*e < A 0 0) :
    (j+1)*d ≤ n := by
  have h := advance A B j d e yes no
  apply Nat.le_of_not_gt
  intro over
  rw [endpoints _ over, Nat.zero_add] at h
  exact Nat.not_le.mpr small h

#print axioms advance
#print axioms capacity
end Tails
