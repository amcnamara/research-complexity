import Std

namespace ThirdPartition

/- Equal-size additions and deletions, one seed point removed. -/
theorem reserveCost {t T used : Nat}
    (large : T < t) (slots : used + 1 = t + t) :
    2*T + 1 ≤ used := by omega

def total : List Nat → Nat
  | [] => 0
  | x :: xs => x + total xs

theorem longCount (T : Nat) (xs : List Nat)
    (cost : ∀ x ∈ xs, 2*T + 1 ≤ x) :
    (2*T + 1) * xs.length ≤ total xs := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih =>
    have here := cost x (List.mem_cons_self)
    have rest := ih (fun y hy => cost y (List.mem_cons_of_mem _ hy))
    rw [List.length_cons, Nat.mul_succ, total]
    omega

theorem moveBudget {J r T short : Nat} (xs : List Nat)
    (few : short < J) (cost : ∀ x ∈ xs, 2*T + 1 ≤ x)
    (fresh : total xs ≤ J*r) :
    short + xs.length ≤ J + (J*r) / (2*T+1) := by
  have h := Nat.le_trans (longCount T xs cost) fresh
  rw [Nat.mul_comm] at h
  have bound : xs.length ≤ J*r / (2*T+1) :=
    (Nat.le_div_iff_mul_le (by omega)).mpr h
  omega

#print axioms reserveCost
#print axioms longCount
#print axioms moveBudget
end ThirdPartition
