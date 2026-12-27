import Std.Tactic

/- The maximum over all prefixes, rather than the deviation at a
   predetermined threshold. True is a successful trial. -/
namespace Padding

def peak : List Bool → Nat
  | [] => 0
  | true :: xs => peak xs - 7
  | false :: xs => peak xs + 1

def good : List Bool → Nat
  | [] => 0
  | true :: xs => good xs + 1
  | false :: xs => good xs

/-- The prefix may be chosen after seeing all the trials. -/
theorem anyPrefix (xs : List Bool) (h : Nat) (le : h ≤ xs.length) :
    h ≤ 8 * good (xs.take h) + peak xs := by
  induction xs generalizing h with
  | nil => simp_all
  | cons a xs ih =>
    cases h with
    | zero => omega
    | succ h =>
      have step := ih h (by simpa using le)
      cases a <;> simp [good, peak] <;> omega

/-- The sum of a statistic over uniform words on four symbols, exactly
one of which is marked good. No independence after conditioning is used. -/
def total : Nat → (List Bool → Nat) → Nat
  | 0, f => f []
  | n+1, f => 3 * total n (fun xs => f (false :: xs)) +
                   total n (fun xs => f (true :: xs))

def area (n m : Nat) := total n (fun xs => peak xs + 1 - m)

theorem step (n m : Nat) :
    area (n+1) (m+1) = 3 * area n m + area n (m+8) := by
  unfold area
  rw [total]
  congr 2
  · apply congrArg (total n)
    funext xs
    simp only [peak]
    omega
  · funext xs
    simp only [peak]
    omega

theorem plusOne (n : Nat) (f : List Bool → Nat) :
    total n (fun xs => f xs + 1) = total n f + 4^n := by
  induction n generalizing f with
  | zero => rfl
  | succ n ih =>
    rw [total,total,ih (fun xs => f (false :: xs)),ih (fun xs => f (true :: xs)),Nat.pow_succ]
    omega

theorem zero_area (n : Nat) : area n 0 = area n 1 + 4^n := by
  simpa [area] using plusOne n peak

theorem bound (n m : Nat) : 9^m * area n m ≤ 9 * 4^n * 8^m := by
  induction n generalizing m with
  | zero =>
    cases m <;> simp [area,total,peak]
  | succ n ih =>
    have next (u : Nat) :
        9^(u+1) * area (n+1) (u+1) ≤ 9 * 4^(n+1) * 8^(u+1) := by
      have low := ih u
      have high := ih (u+8)
      rw [Nat.pow_add, Nat.pow_add 8, Nat.mul_right_comm (9^u),
          ← Nat.mul_assoc (9 * 4^n)] at high
      rw [step, Nat.pow_succ, Nat.pow_succ 4, Nat.pow_succ 8,
          Nat.mul_add, Nat.mul_right_comm (9^u) 9,
          Nat.mul_left_comm (9^u) 3, Nat.mul_right_comm (9^u) 9,
          ← Nat.mul_assoc 9, ← Nat.mul_assoc, Nat.mul_right_comm (9 * 4^n) 4,
          Nat.mul_assoc 3 (9^u), ← Nat.mul_assoc (9 * 4^n) (8^u)]
      omega
    cases m with
    | succ m => exact next m
    | zero =>
      have one := next 0
      change 9^1 * area (n+1) 1 ≤ 9 * 4^(n+1) * 8^1 at one
      rw [zero_area]
      simp only [Nat.pow_one,Nat.pow_zero,Nat.one_mul] at *
      omega

/-- The mean prefix overshoot is at most eight. -/
theorem average (n : Nat) : total n peak ≤ 8 * 4^n := by
  have h := bound n 1
  simp [area] at h
  change 9 * total n peak ≤ _ at h
  omega

#print axioms anyPrefix
#print axioms average
end Padding
