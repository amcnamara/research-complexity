import Std

namespace ListDensity

-- At each node pad to B = k+1 equiprobable children, with a
-- distinguished certificate witness first. Count only that child
-- as a success. The witness may depend on the whole history.
def expand (k : Nat) : List Nat → List Nat
  | [] => []
  | x :: xs => x :: (List.replicate k (x+1) ++ expand k xs)

def misses (k : Nat) : Nat → List Nat
  | 0 => [0]
  | n+1 => expand k (misses k n)

def mass : List Nat → Nat
  | [] => 0
  | x :: xs => 2^x + mass xs

theorem branches (k : Nat) (xs : List Nat) :
    (expand k xs).length = (k+1)*xs.length := by
  induction xs with
  | nil => simp [expand]
  | cons x xs ih =>
    simp only [expand, List.length_cons, List.length_append,
      List.length_replicate, ih, Nat.mul_succ]
    omega

theorem total (k n : Nat) : (misses k n).length = (k+1)^n := by
  induction n with
  | zero => rfl
  | succ n ih => rw [misses, branches, ih, Nat.pow_succ, Nat.mul_comm]

theorem repeated (k x : Nat) (xs : List Nat) :
    mass (List.replicate k x ++ xs) = k * 2^x + mass xs := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [List.replicate_succ, List.cons_append, mass, ih, Nat.succ_mul]
    omega

theorem step (k : Nat) (xs : List Nat) :
    mass (expand k xs) = (2*k+1)*mass xs := by
  induction xs with
  | nil => simp [expand, mass]
  | cons x xs ih =>
    have twice : k * 2^(x+1) = 2*k*2^x := by
      rw [Nat.pow_succ, Nat.mul_comm (2^x), ← Nat.mul_assoc, Nat.mul_comm k 2]
    rw [expand, mass, repeated, twice, ih, mass, Nat.mul_add, Nat.succ_mul (2*k) (2^x)]
    omega

theorem moment (k n : Nat) : mass (misses k n) = (2*k+1)^n := by
  induction n with
  | zero => rfl
  | succ n ih => rw [misses, step, ih, Nat.pow_succ, Nat.mul_comm]

theorem comparison (xs : List Nat) (t : Nat) :
    (xs.filter (fun x => t ≤ x)).length * 2^t ≤ mass xs := by
  induction xs with
  | nil => simp [mass]
  | cons x xs ih =>
    rw [mass, List.filter_cons]
    by_cases e : t ≤ x
    · simp only [e, decide_true, if_true, List.length_cons, Nat.succ_mul]
      have := Nat.pow_le_pow_right (by decide : 0 < 2) e
      omega
    · simp only [e, decide_false, Bool.false_eq_true, if_false]
      exact Nat.le_trans ih (Nat.le_add_left _ _)

theorem lower_tail (k n t : Nat) :
    ((misses k n).filter (fun x => t ≤ x)).length * 2^t ≤ (2*k+1)^n := by
  rw [← moment]
  exact comparison _ _

#print axioms total
#print axioms moment
#print axioms lower_tail
end ListDensity
