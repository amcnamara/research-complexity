import Mathlib.Data.Nat.Log
import Mathlib.Tactic.Ring

/-!
Layout constants for n ≥ 3. The last m bits use single trials.
Groups of b bits use the same two temporary labels at every level.
-/

namespace DigitScan

def bits (n : ℕ) := Nat.log 2 (n-1)
def groups (n : ℕ) := (n - 2*(bits n+1)) / bits n
def tail (n : ℕ) := n - groups n * bits n
def cost (c : ℕ) := (2^c-1)*c
def first (n : ℕ) := n^2 - (groups n * cost (bits n) + tail n)

theorem bits_pos {n : ℕ} (hn : 3 ≤ n) : 0 < bits n :=
  Nat.log_pos (by decide) (by omega)

theorem size (n : ℕ) : groups n * bits n + tail n = n := by
  have h : groups n * bits n ≤ n := (Nat.div_mul_le_self _ _).trans (Nat.sub_le _ _)
  unfold tail
  omega

theorem suffix_short {n : ℕ} (hn : 3 ≤ n) : tail n < 3*bits n+2 := by
  have h := Nat.lt_mul_div_succ (n-2*(bits n+1)) (bits_pos hn)
  change _ < bits n * (groups n+1) at h
  rw [Nat.mul_add (bits n),Nat.mul_one,Nat.mul_comm (bits n)] at h
  have e := size n
  omega

theorem suffix_large {n : ℕ} (hn : 3 ≤ n) (hg : 0 < groups n) : n^2 ≤ 2^tail n := by
  have limit : n ≤ 2^(bits n+1) := by
    have h : n-1 < 2^(bits n+1) := Nat.lt_pow_succ_log_self (by decide) (n-1)
    omega
  have le : groups n * bits n ≤ n-2*(bits n+1) := Nat.div_mul_le_self _ _
  have pos := Nat.mul_pos hg (bits_pos hn)
  have low : 2*(bits n+1) ≤ tail n := by unfold tail; omega
  apply (Nat.pow_le_pow_left limit 2).trans
  rw [← pow_mul,Nat.mul_comm (bits n+1)]
  exact Nat.pow_le_pow_right (by decide) low

theorem budget {n : ℕ} (hn : 3 ≤ n) :
    2*n + (groups n * cost (bits n) + tail n) ≤ n^2 := by
  have radix : 2^bits n ≤ n-1 := Nat.pow_log_le_self 2 (by omega)
  have a := Nat.mul_le_mul_left (groups n * bits n)
    (show 2^bits n-1 ≤ n-2 by omega)
  have b := Nat.mul_le_mul_left (tail n) (show 1 ≤ n-2 by omega)
  rw [Nat.mul_one] at b
  have h := Nat.add_le_add a b
  rw [← Nat.add_mul, size,Nat.mul_sub_left_distrib n n 2,← sq] at h
  have e : groups n * cost (bits n) = groups n * bits n * (2^bits n - 1) := by
    unfold cost
    ring
  rw [e]
  have le : 2*n ≤ n^2 := by
    rw [sq]
    exact Nat.mul_le_mul_right n (by omega)
  rw [Nat.mul_comm n 2] at h
  omega

theorem layout {n : ℕ} (hn : 3 ≤ n) :
    2*n ≤ first n ∧ first n + groups n * cost (bits n) + tail n = n^2 := by
  have b := budget hn
  unfold first
  omega

/-- At an active comparison bit or filler step, v counts the address
reads within this level. The current table prefix is a multiple of L. -/
theorem window {C p k B L v P : ℕ}
    (hp : L ∣ p) (hB : L ∣ B) (hv : v < P) (cap : C+P ≤ L) :
    (C + p + k*B + v) % L = C+v := by
  have div : L ∣ p + k*B := Nat.dvd_add hp (Nat.dvd_trans hB (Nat.dvd_mul_left B k))
  obtain ⟨z,hz⟩ := div
  rw [show C+p+k*B+v = C+v+(p+k*B) by omega,hz,Nat.add_mul_mod_self_left,
      Nat.mod_eq_of_lt (by omega : C+v < L)]

def owner (n t : ℕ) :=
  (t % 2^tail n - first n) / cost (bits n)

/-- Actual index used by the gate decoder for both shared labels. -/
theorem recover {n l p k B v : ℕ} (hn : 3 ≤ n) (hl : l < groups n)
    (hp : 2^tail n ∣ p) (hB : 2^tail n ∣ B) (hv : v < cost (bits n)) :
    owner n (first n + l*cost (bits n) + p + k*B + v) = l := by
  have endTime := (layout hn).2
  have len := suffix_large hn (Nat.zero_le l |>.trans_lt hl)
  have room := Nat.mul_le_mul_right (cost (bits n)) hl
  rw [Nat.succ_mul] at room
  have cap : first n + l*cost (bits n) + cost (bits n) ≤ 2^tail n := by omega
  unfold owner
  rw [window hp hB hv cap, Nat.add_assoc (first n), Nat.add_sub_cancel_left,
      Nat.mul_comm l, Nat.mul_add_div (by omega : 0 < cost (bits n)),
      Nat.div_eq_of_lt hv, Nat.add_zero]

theorem child_multiple {n l : ℕ} (hl : l < groups n) :
    2^tail n ∣ 2^(n-(l+1)*bits n) := by
  have e := size n
  have step := Nat.mul_le_mul_right (bits n) (show l+1 ≤ groups n from hl)
  apply pow_dvd_pow
  omega

theorem room {n l : ℕ} (hn : 3 ≤ n) (hl : l < groups n) :
    cost (bits n) ≤ 2^(n-(l+1)*bits n) := by
  have e := budget hn
  have g : 0 < groups n := by omega
  have live := suffix_large hn g
  have h := Nat.mul_le_mul_right (cost (bits n)) g
  rw [Nat.one_mul] at h
  exact le_trans (by omega : cost (bits n) ≤ 2^tail n)
    (Nat.le_of_dvd (Nat.pow_pos (by decide)) (child_multiple hl))

#print axioms layout
#print axioms recover
#print axioms room
end DigitScan
