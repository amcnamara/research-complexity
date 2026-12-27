import Mathlib.Data.Nat.Choose.Vandermonde

/- The price of stopping a piece before the next bit, and grouping the
   resulting charges by row. The base of each power is a cardinality. -/
namespace LayoutPacking

open Finset

theorem step (a b r : ℕ) (valid : b ≤ a) (next : r = b ∨ r = b+1) :
    (a+1).choose r ≤ (a+1) * a.choose b := by
  rcases next with rfl | rfl
  · rw [Nat.mul_comm, Nat.choose_mul_succ_eq]
    exact Nat.le_mul_of_pos_right _ (by omega)
  · rw [show a+1 = a.succ by rfl, Nat.succ_mul_choose_eq]
    exact Nat.le_mul_of_pos_right _ (Nat.succ_pos _)

theorem full_piece (a b r width cap base : ℕ)
    (valid : b ≤ a) (next : r = b ∨ r = b+1) (room : a < width)
    (parameters : width * base ≤ cap) (stop : cap < (a+1).choose r) :
    base < a.choose b := by
  have bound := step a b r valid next
  apply Nat.lt_of_not_ge
  intro bad
  have := Nat.mul_le_mul room bad
  exact (Nat.not_lt.mpr (bound.trans (this.trans parameters))) stop

theorem join (a b x y : ℕ) :
    a.choose x * b.choose y ≤ (a+b).choose (x+y) := by
  rw [Nat.add_choose_eq]
  exact single_le_sum (f := fun p : ℕ × ℕ => a.choose p.1 * b.choose p.2)
    (fun _ _ => Nat.zero_le _) (show (x,y) ∈ antidiagonal (x+y) from mem_antidiagonal.mpr rfl)

structure Piece where
  size : ℕ
  ones : ℕ
  charged : Bool

def len : List Piece → ℕ
  | [] => 0
  | p :: rest => p.size + len rest

def wt : List Piece → ℕ
  | [] => 0
  | p :: rest => p.ones + wt rest

def billed : List Piece → ℕ
  | [] => 0
  | p :: rest => p.charged.toNat + billed rest

theorem row (base : ℕ) (ps : List Piece)
    (good : ∀ p ∈ ps, p.ones ≤ p.size ∧
      (p.charged = true → base ≤ p.size.choose p.ones)) :
    base ^ billed ps ≤ (len ps).choose (wt ps) := by
  induction ps with
  | nil => simp [len, wt, billed]
  | cons p ps ih =>
    obtain ⟨le, valid⟩ := good p (by simp)
    have h : base ^ p.charged.toNat ≤ p.size.choose p.ones := by
      cases eq : p.charged with
      | false => simpa using (show 1 ≤ p.size.choose p.ones from Nat.choose_pos le)
      | true => simpa using valid eq
    rw [billed, pow_add, len, wt]
    exact le_trans (Nat.mul_le_mul h (ih (fun q hq => good q (List.mem_cons_of_mem _ hq))))
      (join _ _ _ _)

#print axioms step
#print axioms full_piece
#print axioms join
#print axioms row

end LayoutPacking
