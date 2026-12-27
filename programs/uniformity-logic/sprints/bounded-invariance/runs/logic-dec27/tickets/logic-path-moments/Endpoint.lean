/- Two charges in the endpoint lower bound, after clearing denominators. -/
import Std

namespace PathRms

def mass : List (Bool × Nat) → Int
  | [] => 0
  | (b, _) :: l => (if b then -1 else 1) + mass l

def short (t : Nat) : List (Bool × Nat) → Int
  | [] => 0
  | (b, n) :: l => (if n ≤ t then (if b then -1 else 1) else 0) + short t l

def squares : List (Bool × Nat) → Nat
  | [] => 0
  | (_, n) :: l => n*n + squares l

/-- Sum over ranks of one table. Long transcripts contribute signed zero. -/
theorem truncate (t : Nat) (l : List (Bool × Nat)) :
    (mass l - short t l).natAbs * (t*t) ≤ squares l := by
  induction l with
  | nil => simp [mass, short, squares]
  | cons h l ih =>
    obtain ⟨b,n⟩ := h
    simp only [mass, short, squares]
    by_cases hn : n ≤ t
    · have cancelLeft (a b c : Int) : a + b - (a + c) = b - c := by omega
      rw [if_pos hn, cancelLeft]
      exact Nat.le_trans ih (Nat.le_add_left _ _)
    · rw [if_neg hn, Int.zero_add]
      have e : ((if b then (-1 : Int) else 1) + mass l - short t l).natAbs ≤
               1 + (mass l - short t l).natAbs := by
        cases b <;> simp <;> omega
      apply Nat.le_trans (Nat.mul_le_mul_right _ e)
      rw [Nat.add_mul, Nat.one_mul]
      have a : t ≤ n := by omega
      exact Nat.add_le_add (Nat.mul_le_mul a a) ih

/-- The nodes are 0, 1, 4, 16 in units of the first nonzero argument. -/
def quad (a b c z : Int) := a + b*z + c*(z*z)

theorem cancel (a b c : Int) :
    64 * quad a b c 1 = 45 * quad a b c 0 + 20 * quad a b c 4 - quad a b c 16 := by
  simp [quad]
  omega

/-- Scale the square roots to 0, h, 2h and 4h. No common sign assumption. -/
theorem obstruction (a b c h e : Int)
    (h0 : (quad a b c 0).natAbs ≤ e)
    (h1 : h - e ≤ (quad a b c 1).natAbs)
    (h4 : (quad a b c 4).natAbs ≤ 2*h + e)
    (h16 : (quad a b c 16).natAbs ≤ 4*h + e) :
    2*h ≤ 13*e := by
  have eq := cancel a b c
  omega

#print axioms truncate
#print axioms cancel
#print axioms obstruction

end PathRms
