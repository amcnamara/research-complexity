import Std

/- In a block tree, every vertex has at most k choices. At marked
   vertices there are at most k-1 choices. The markings may depend
   on the entire prefix. Count surviving paths with at least r marks. -/
namespace LagBlocks

variable {α : Type}

def count (children : α → List α) (marked : α → Bool) : Nat → Nat → α → Nat
  | 0, r, _ => if r = 0 then 1 else 0
  | n+1, r, x =>
    ((children x).map (count children marked n
      (if marked x then r - 1 else r))).sum

private theorem sum_le (l : List α) (f : α → Nat) (a b : Nat)
    (h : ∀ x, f x * a ≤ b) :
    (l.map f).sum * a ≤ l.length * b := by
  induction l with
  | nil => simp
  | cons x t ih =>
    simp only [List.map_cons, List.sum_cons, List.length_cons, Nat.add_mul,
      Nat.succ_mul]
    rw [Nat.add_comm (t.length * b)]
    exact Nat.add_le_add (h x) ih

theorem avoiding (children : α → List α) (marked : α → Bool) (k : Nat)
    (branch : ∀ x, (children x).length ≤ if marked x then k - 1 else k)
    (n r : Nat) (x : α) :
    count children marked n r x * k ^ r ≤ k ^ n * (k - 1) ^ r := by
  induction n generalizing r x with
  | zero =>
    simp only [count]
    split
    · subst r
      simp
    · simp
  | succ n ih =>
    have bound (s : Nat) :=
      sum_le (children x) (count children marked n s) (k ^ s)
        (k ^ n * (k - 1) ^ s) (ih s)
    have ordinary (s : Nat) :
        ((children x).map (count children marked n s)).sum * k ^ s ≤
          k ^ (n+1) * (k-1) ^ s := by
      have length : (children x).length ≤ k := by
        have h := branch x
        split at h <;> omega
      refine Nat.le_trans (bound s) ?_
      rw [Nat.pow_succ, Nat.mul_comm (k ^ n) k, Nat.mul_assoc]
      exact Nat.mul_le_mul_right _ length
    rw [count]
    cases hm : marked x with
    | false =>
      simpa using ordinary r
    | true =>
      cases r with
      | zero => simpa using ordinary 0
      | succ r =>
        have length : (children x).length ≤ k - 1 := by
          simpa [hm] using branch x
        have fewer := Nat.le_trans (bound r)
          (Nat.mul_le_mul_right (k ^ n * (k-1) ^ r) length)
        have scaled := Nat.mul_le_mul_right k fewer
        simp only [ite_true, Nat.add_sub_cancel, Nat.pow_succ]
        rw [← Nat.mul_assoc _ (k ^ r) k]
        apply Nat.le_trans scaled
        exact Nat.le_of_eq (by ac_rfl)

#print axioms avoiding

end LagBlocks
