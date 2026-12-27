/- Integer form of the random level correction after clearing common denominators. -/
import Std
namespace LevelMixture

/-- Adding a bit duplicates every old correcting digit. Of the two copies of
the residual digit, retain one and give the other to the new level. -/
def total (start : Int) (slot : Nat → Int) : Nat → Int
  | 0 => start
  | n+1 => 2*(total start slot n - start) + start + slot (n+1)

def corrected (u : Nat → Int) (j : Nat) :=
  u 0 + (2:Int)^j * (u j - u (j-1))

theorem telescope (u : Nat → Int) (n : Nat) :
    total (u 0) (corrected u) n = (2:Int)^n * u n := by
  induction n with
  | zero => simp [total]
  | succ n ih =>
    simp only [total, ih, corrected, Nat.add_sub_cancel, Int.pow_succ, Int.mul_sub]
    simp only [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
    omega

theorem robust (u slot : Nat → Int) (n : Nat) (e : Int)
    (approx : ∀ j, 1 ≤ j →
      -e ≤ slot j - corrected u j ∧ slot j - corrected u j ≤ e) :
    let diff := total (u 0) slot n - (2:Int)^n * u n
    (-(((2:Int)^n - 1)*e)) ≤ diff ∧ diff ≤ ((2:Int)^n - 1)*e := by
  rw [← telescope]
  induction n with
  | zero => simp [total]
  | succ n ih =>
    have t := approx (n+1) (by omega)
    simp only [total, Int.pow_succ, Int.sub_mul, Int.one_mul] at *
    rw [Int.mul_comm ((2:Int)^n) 2, Int.mul_assoc 2 ((2:Int)^n) e]
    omega

/-- K units per full probability. The correction is scaled by its inverse mass. -/
theorem room (K y c : Int) (hk : 64 ≤ K)
    (lo : 4*K ≤ 25*(y+1)) (hi : 3*y ≤ 2*K)
    (left : -20*K ≤ 256*c) (right : 256*c ≤ 20*K) :
    K ≤ 16*(y+c) ∧ 4*(y+c) ≤ 3*K := by omega

#print axioms telescope
#print axioms robust
#print axioms room
end LevelMixture
