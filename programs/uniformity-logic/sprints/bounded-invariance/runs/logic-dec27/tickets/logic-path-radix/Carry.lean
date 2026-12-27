import Std

namespace RadixPath

def value (r : Nat) : List Nat → Nat
  | [] => 0
  | d :: ds => d + r * value r ds

def bump (r : Nat) : List Nat → List Nat
  | [] => []
  | d :: ds => if d+1 = r then 0 :: bump r ds else (d+1) :: ds

/-- Reading an axis low digit first, carry continues exactly past a maximal digit.
    The all-maximal source is the sole wrap case on legal digits. -/
theorem increment (r : Nat) (ds : List Nat) :
    value r (bump r ds) + (if ∀ d ∈ ds, d+1 = r then r^ds.length else 0)
        = value r ds + 1 := by
  induction ds with
  | nil => simp [value, bump]
  | cons d ds ih =>
    by_cases hd : d+1 = r
    · have h := congrArg (fun z => r*z) ih
      simp only [Nat.mul_add, Nat.mul_one] at h
      by_cases rest : ∀ x ∈ ds, x+1 = r
      · simp only [if_pos rest] at h
        have all : ∀ x ∈ d::ds, x+1 = r := List.forall_mem_cons.mpr ⟨hd, rest⟩
        simp only [bump, if_pos hd, value, Nat.zero_add, if_pos all,
          List.length_cons, Nat.pow_succ, Nat.mul_comm (r^ds.length)]
        omega
      · simp only [if_neg rest, Nat.mul_zero, Nat.add_zero] at h
        simp only [bump, if_pos hd, value, Nat.zero_add, List.forall_mem_cons,
          rest, and_false, if_false, Nat.add_zero]
        omega
    · simp only [bump, if_neg hd, value, List.forall_mem_cons, hd, false_and, if_false]
      omega

def jump (r x : Nat) := (x+1)*r-1

/-- A reached pair consumes one marked point and tries to advance the rank. -/
def exhausted (r n : Nat) : Nat → Nat → Prop
  | _, 0 => False
  | x, h+1 => n ≤ jump r x ∨ (jump r x < n ∧ exhausted r n (jump r x) h)

theorem threshold (r n h x : Nat) (hr : 2 ≤ r) (hx : x < n) :
    exhausted r n x h ↔ n+1 ≤ (x+1)*r^h := by
  induction h generalizing x with
  | zero => simp only [exhausted, Nat.pow_zero, Nat.mul_one, false_iff]; omega
  | succ h ih =>
    have pos : 1 ≤ (x+1)*r := Nat.mul_pos (by omega) (by omega)
    have scale : (x+1)*r^(h+1) = (jump r x+1)*r^h := by
      rw [jump, Nat.sub_add_cancel pos, Nat.pow_succ, Nat.mul_comm (r^h), Nat.mul_assoc]
    rw [exhausted, scale]
    by_cases hy : jump r x < n
    · rw [ih _ hy]
      omega
    · have inc := Nat.mul_le_mul_left (jump r x+1)
        (show 1 ≤ r^h from Nat.pow_pos (by omega))
      rw [Nat.mul_one] at inc
      omega

theorem fromZero (r n h : Nat) (hr : 2 ≤ r) (pos : 0 < n) :
    exhausted r n 0 h ↔ n+1 ≤ r^h := by
  simpa using threshold r n h 0 hr pos

#print axioms increment
#print axioms threshold
#print axioms fromZero

end RadixPath
