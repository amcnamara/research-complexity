import Mathlib.Data.Nat.ModEq
import Mathlib.Tactic.Ring

/-! Counts for two squares with B extra half-order units. -/
namespace ExtraCounts

/-- M is the sum of two scheduled areas. N is the prescribed half-order.
The cells, corners, isolates, unused nonisolates, isolate votes, missing
eligible votes and total votes are m, a, z, r, s, f and b respectively. -/
theorem ledger {L c B M N m a z r s f b : ℕ}
    (hc : c = 2*B+1) (hb : 1 ≤ B) (hl : 4*c < L) (hm : M ≡ 2 [MOD L])
    (half : N = c*M+B) (iso : 1 ≤ z) (sv : s ≤ 1)
    (size : 2*N+a = 2*(c*m)+z+r) (votes : b+a+f = c*m+s)
    (budget : N+1 ≤ b+c+B)
    (cases : (f = 0 ∧ 1 ≤ a ∧ m ≡ a [MOD L]) ∨
             (f+1 = c ∧ 1 ≤ a) ∨ f = c) :
    m = M ∧ ((f = 0 ∧ a = 2 ∧ b+B+1 ≤ N) ∨
      (f+1 = c ∧ a = 1 ∧ s = 1) ∨ (f = c ∧ a = 0 ∧ s = 1)) := by
  have cost : 1 ≤ a+f := by rcases cases with h | h | h <;> omega
  have lower : M ≤ m := by
    by_contra! lt
    have bound := Nat.mul_le_mul_left c (show m+1 ≤ M by omega)
    rw [Nat.mul_succ] at bound
    omega
  have upper : m ≤ M+1 := by
    by_contra! lt
    have bound := Nat.mul_le_mul_left c (show M+1+1 ≤ m by omega)
    rw [Nat.mul_succ, Nat.mul_succ] at bound
    omega
  have small : a < L := by omega
  have atM : m = M := by
    by_contra ne
    have next : m = M+1 := by omega
    rw [next, Nat.mul_succ] at size votes
    rcases cases with ⟨_, _, mod⟩ | other
    · rw [next] at mod
      have eq : a ≡ 3 [MOD L] := mod.symm.trans (hm.add_right 1)
      change a % L = 3 % L at eq
      rw [Nat.mod_eq_of_lt small, Nat.mod_eq_of_lt (by omega : 3 < L)] at eq
      omega
    · omega
  refine ⟨atM, ?_⟩
  rw [atM] at votes
  rcases cases with ⟨_, _, mod⟩ | other
  · rw [atM] at mod
    have eq : a ≡ 2 [MOD L] := mod.symm.trans hm
    change a % L = 2 % L at eq
    rw [Nat.mod_eq_of_lt small, Nat.mod_eq_of_lt (by omega : 2 < L)] at eq
    omega
  · omega

/-- A single damaged corner can supply either of these two shapes.
Neither lies strictly between W squared and W times its successor. -/
theorem gap {W R w : ℕ} (pos : 0 < R) (lt : R < W) :
    W^2+R ≠ w^2 ∧ W^2+R ≠ w*(w+1) := by
  rcases lt_or_ge w W with h | h
  · have bound := Nat.mul_le_mul (show w ≤ W by omega) (show w+1 ≤ W by omega)
    have sq := Nat.pow_le_pow_left (show w ≤ W by omega) 2
    rw [← pow_two] at bound
    omega
  · have bound := Nat.mul_le_mul h (Nat.succ_le_succ h)
    rw [Nat.mul_succ, ← pow_two] at bound
    change W^2 + W ≤ w * (w+1) at bound
    by_cases eq : w = W
    · subst w
      omega
    · have sq := Nat.pow_le_pow_left (show W+1 ≤ w by omega) 2
      rw [show (W+1)^2 = W^2+2*W+1 by ring] at sq
      omega

/-- The same remaining path length serves a pair of genuine squares
and a pair with a single silent corner. -/
theorem assembly {c B M : ℕ} (hc : c = 2*B+1) (hb : 1 ≤ B) (hm : 1 ≤ M) :
    (2*(c*M)-2)+1+(2*B+1) = 2*(c*M+B) ∧
    (c*M-1)+(B+1) = c*M+B ∧
    (c*M-c)+(c+B) = c*M+B ∧ 2 ≤ 2*B+1 := by
  have enough : c ≤ c*M := Nat.le_mul_of_pos_right _ hm
  omega

#print axioms ledger
#print axioms gap
#print axioms assembly
end ExtraCounts
