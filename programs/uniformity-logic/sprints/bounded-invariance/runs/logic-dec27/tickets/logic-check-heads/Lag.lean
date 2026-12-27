import Mathlib.Data.Nat.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- The front head advances on every tick. True means the rear also advances.
   We count positions starting at the left marker, including the joint first
   move and the last move of the front head onto the right marker. -/
namespace HeadTrace

def size (b t : ℕ) := b * (t + 1) * (t + 2)

def moves (b : ℕ) : ℕ → List Bool
  | 0 => true :: List.replicate (2 * b) false
  | i+1 => moves b i ++ List.replicate b false ++
      List.replicate (b * (2*i+2)) true ++ List.replicate b false

def lag (p : List Bool) := p.length - p.count true

/-- At the end of row t the leader is just past it and the rear is at its start. -/
theorem ends (b t : ℕ) :
    (moves b t).length = 1 + size b t ∧
    (moves b t).count true = 1 + b * t * (t + 1) := by
  induction t with
  | zero => simp [moves, size, List.count_replicate]; ring
  | succ i ih =>
    simp [moves, List.count_replicate, ih.1, ih.2, size]
    constructor <;> ring

theorem peak (b t : ℕ) : lag (moves b t) = 2 * b * (t+1) := by
  rw [lag, (ends b t).1, (ends b t).2]
  have h : 1 + size b t = 1 + b * t * (t+1) + 2 * b * (t+1) := by
    unfold size
    ring
  omega

/-- The least natural upper bound on the square root of n+1. -/
theorem ceiling (n k : ℕ) : Nat.sqrt n + 1 ≤ k ↔ n+1 ≤ k*k := by
  exact Nat.sqrt_lt

/-- Any bit prefix, including the complete trace, respects the stated cap. -/
theorem prefix_lag (b t : ℕ) (hb : 0 < b) (p s : List Bool) (h : p ++ s = moves b t) :
    p.length ≤ 1 + size b t ∧
    lag p ≤ 2 * b * (t+1) ∧ 2 * b * (t+1) ≤ b * (2*t+8) ∧
    b * (2*t+8) ≤ 10 * b * (Nat.sqrt (size b t) + 1) := by
  have len := (ends b t).1
  have pk := peak b t
  rw [← h, List.length_append] at len
  rw [← h, lag, List.length_append, List.count_append] at pk
  have count := List.count_le_length (a := true) (l := s)
  have low : t+1 ≤ Nat.sqrt (size b t) := by
    apply Nat.le_sqrt.mpr
    apply Nat.mul_le_mul _ (Nat.le_succ _)
    simpa using Nat.mul_le_mul_right (t+1) hb
  refine ⟨by omega, ?_, ?_, ?_⟩
  · unfold lag
    omega
  · rw [mul_assoc]
    nlinarith
  · rw [mul_comm 10 b, mul_assoc]
    exact Nat.mul_le_mul_left b (by omega)

theorem cutoff (b t n : ℕ) (hb : 0 < b) :
    size b t ≤ size b n ↔ t ≤ n := by
  have mono : StrictMono (size b) := by
    intro x y h
    unfold size
    exact Nat.mul_lt_mul_of_pos_right (Nat.mul_lt_mul_of_pos_left
      (Nat.succ_lt_succ h) hb) (Nat.succ_pos _) |>.trans_le
      (Nat.mul_le_mul_left _ (by omega))
  exact mono.le_iff_le

#print axioms ends
#print axioms peak
#print axioms prefix_lag
#print axioms ceiling
#print axioms cutoff

end HeadTrace
