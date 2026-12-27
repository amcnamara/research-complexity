import Mathlib.Algebra.Order.Ring.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-!
A deterministic vote. The gap in Grid.lean gives a fixed test at each
update, so only positive integers are needed for the weights.
-/

namespace TranscriptVote

theorem beats (D a : ℕ) :
    (D+a)*D^a ≤ D*(D+1)^a := by
  induction a with
  | zero => simp
  | succ a ih =>
    calc
      _ = (D+a+1)*D^a*D := by ring
      _ ≤ (D+a)*D^a*(D+1) := by nlinarith [Nat.zero_le (a*D^a)]
      _ ≤ D*(D+1)^a*(D+1) := Nat.mul_le_mul_right _ ih
      _ = _ := by ring

lemma double (D : ℕ) (pos : 0 < D) : 2*D^D ≤ (D+1)^D := by
  apply Nat.le_of_mul_le_mul_left _ pos
  calc
    _ = (D+D)*D^D := by ring
    _ ≤ _ := beats D D

theorem discount (D n N : ℕ) (pos : 0 < D) (small : N < 4^n) :
    N * D^(2*n*D) < (D+1)^(2*n*D) := by
  calc
    _ < 4^n * D^(2*n*D) := Nat.mul_lt_mul_of_pos_right small (Nat.pow_pos pos)
    _ = (2*D^D)^(2*n) := by
      rw [mul_pow, ← pow_mul, pow_mul (2:ℕ) 2 n]
      rw [show (2:ℕ)^2 = 4 by decide, Nat.mul_comm D (2*n)]
    _ ≤ ((D+1)^D)^(2*n) := Nat.pow_le_pow_left (double D pos) _
    _ = _ := by rw [← pow_mul, Nat.mul_comm]

/-- A true word with a votes and a false one with b votes cannot
have their pair weight below this floor if b is at least a. -/
lemma floor_pair (U T a b : ℕ) (positive : 0 < U) (ab : a ≤ b) (bt : b ≤ T) :
    ((U-1)*(U+1))^T ≤
    ((U-1)^a*U^(T-a))*((U+1)^b*U^(T-b)) := by
  have factor : (U-1)*(U+1) ≤ U*U := by
    rw [Nat.sub_mul, Nat.one_mul]
    nlinarith [Nat.sub_add_cancel (show U+1 ≤ U*(U+1) by nlinarith)]
  have more : (U+1)^a*U^(T-a) ≤ (U+1)^b*U^(T-b) := by
    have split : T-a = (b-a)+(T-b) := by omega
    rw [split, pow_add, ← Nat.mul_assoc]
    apply Nat.mul_le_mul_right
    calc
      _ ≤ (U+1)^a*(U+1)^(b-a) :=
        Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (by omega) _)
      _ = _ := by rw [← pow_add, Nat.add_sub_of_le ab]
  calc
    _ = ((U-1)*(U+1))^a * ((U-1)*(U+1))^(T-a) := by
      rw [← pow_add, Nat.add_sub_of_le (ab.trans bt)]
    _ ≤ ((U-1)*(U+1))^a * (U*U)^(T-a) :=
      Nat.mul_le_mul_left _ (Nat.pow_le_pow_left factor _)
    _ = ((U-1)^a*U^(T-a))*((U+1)^a*U^(T-a)) := by rw [mul_pow, mul_pow]; ring
    _ ≤ _ := Nat.mul_le_mul_left _ more

/-- Apply this to each pair. N is the initial product of total masses.
The upper bound results from all T product contractions. -/
theorem separate (R D T n N a b : ℕ) (rp : 0 < R)
    (d : D = 4*R^2-2) (t : T = 2*n*D) (small : N < 4^n)
    (bt : b ≤ T)
    (paid : ((2*R-1)^a*(2*R)^(T-a))*((2*R+1)^b*(2*R)^(T-b)) ≤ N*D^T) :
    b < a := by
  by_contra h
  have u : 0 < 2*R := by omega
  have dp : 0 < D := by have : 0 < R^2 := Nat.pow_pos rp; omega
  have same : (2*R-1)*(2*R+1) = D+1 := by
    have t1 := Nat.sub_add_cancel (show 1 ≤ 2*R from u)
    have t2 := Nat.sub_add_cancel (show 2 ≤ 4*R^2 by omega)
    rw [d]
    nlinarith [congrArg (fun x => x*(2*R+1)) t1]
  have l := floor_pair (2*R) T a b u (le_of_not_gt h) bt
  rw [same] at l
  have strict := discount D n N dp small
  rw [← t] at strict
  exact (not_le_of_gt strict) (l.trans paid)

#print axioms separate
end TranscriptVote
