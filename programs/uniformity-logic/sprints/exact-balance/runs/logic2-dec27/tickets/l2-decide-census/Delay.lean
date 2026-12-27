import Mathlib.Algebra.Order.Ring.Nat

/-! The only input to this arithmetic is the number of simulated transitions.
    At the end of the prelude we have n credits and a residual m. The next
    n rows cost one tick each. On the first non-discounted row we charge
    D-m ticks, then D ticks per row. No terminal tick is appended. -/

namespace Deadline

def bill (P D n m t : ℕ) : ℕ :=
  if t ≤ n then P+t else P+n+(D-m)+D*(t-(n+1))

theorem charge {P D n m : ℕ} (hD : 4 ≤ D)
    (splitP : P = (D-1)*n + m) (rem : m < D-1) (t : ℕ) :
    bill P D n m t = max (P+t) (D*t) := by
  have step (s : ℕ) : D*s = (D-1)*s + s := by
    calc D*s = (D-1+1)*s := by rw [Nat.sub_add_cancel (by omega : 1 ≤ D)]
         _ = _ := by rw [Nat.add_mul, Nat.one_mul]
  unfold bill
  split
  · rename_i early
    have le := Nat.mul_le_mul_left (D-1) early
    exact (max_eq_left (by have := step t; omega)).symm
  · rename_i late
    have gt := Nat.mul_le_mul_left (D-1) (by omega : n+1 ≤ t)
    rw [Nat.mul_add,Nat.mul_one] at gt
    have ht := step t
    rw [max_eq_right (by omega : P+t ≤ D*t)]
    have more : D*t = D*n + D + D*(t-(n+1)) := by
      calc D*t = D*(n+1+(t-(n+1))) :=
            by rw [Nat.add_sub_of_le (by omega : n+1 ≤ t)]
           _ = _ := by rw [Nat.mul_add, Nat.mul_add, Nat.mul_one]
    have := step n
    omega

theorem prelude (P D t : ℕ) (hD : 4 ≤ D) :
    bill P D (P/(D-1)) (P%(D-1)) t = max (P+t) (D*t) :=
  charge hD (Nat.div_add_mod _ _).symm (Nat.mod_lt _ (by omega)) t

#print axioms charge
#print axioms prelude
end Deadline
