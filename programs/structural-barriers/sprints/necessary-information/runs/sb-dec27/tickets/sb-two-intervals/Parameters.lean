import Selection
import Code
import Mathlib.Data.Nat.Log
import Mathlib.Tactic.Ring

/-!
Numerical choice of the block and the two radices, including n = 2, 3.
The resulting width bound refers to the same gates as Layout.complete.
-/

namespace TwoScan
open AdaptiveScan (Wire pos)
open Label

def low (n : Nat) := Nat.log 2 n - 2

theorem sizes {n : Nat} (hn : 2 ≤ n) :
    2 ≤ n-low n ∧ 2 * 2^low n ≤ n-low n ∧ n < 8 * 2^low n := by
  have lo : low n < 2^low n := Nat.lt_two_pow_self
  have lim := Nat.lt_pow_succ_log_self (b := 2) (by decide) n
  have high : 2^(Nat.log 2 n+1) ≤ 2^(low n + 3) :=
    Nat.pow_le_pow_right (by decide) (by unfold low; omega)
  rw [Nat.pow_add _ _ 3] at high
  by_cases big : 2 ≤ Nat.log 2 n
  · have bound := Nat.pow_log_le_self 2 (show n ≠ 0 by omega)
    rw [show Nat.log 2 n = low n+2 by unfold low; omega, Nat.pow_add] at bound
    omega
  · have zero : low n = 0 := by unfold low; omega
    simp only [zero] at high ⊢
    omega

def chunks (n : Nat) (hn : 2 ≤ n) : Layout where
  n := n
  a := (n-low n)/2
  m := n-low n
  positive := by have := sizes hn; omega
  grows := by have := sizes hn; omega
  inside := by omega

theorem split (n : Nat) (hn : 2 ≤ n) :
    ∃ S, (chunks n hn).Room S ∧ (24*S)^2*n ≤ 96^2*2^n := by
  obtain ⟨two,room,big⟩ := sizes hn
  let m := n-low n
  let b := m-m/2
  have tail : n-(n-low n) = low n := by omega
  refine ⟨2^b,⟨?_,?_⟩,?_⟩
  · intro g
    apply Nat.pow_le_pow_right (by decide)
    cases g <;> simp [chunks,Layout.bits,Layout.stop,Layout.first,b,m]
    omega
  · apply Nat.pow_le_pow_right (by decide)
    simp only [Layout.B,chunks,tail,b,m]
    omega
  · have exps : 2*b+low n ≤ n+1 := by unfold b m; omega
    have small : (2^b)^2 * 2^low n ≤ 2^n * 2 := by
      rw [← Nat.pow_mul, ← Nat.pow_add, ← Nat.pow_succ]
      exact Nat.pow_le_pow_right (by decide) (by omega)
    calc
      (24*2^b)^2 * n ≤ (24*2^b)^2 * (8 * 2^low n) := Nat.mul_le_mul_left _ big.le
      _ = (24^2*8)*((2^b)^2 * 2^low n) := by ring
      _ ≤ (24^2*8)*(2^n * 2) := Nat.mul_le_mul_left _ small
      _ = 96^2*2^n := by ring

theorem upper (n : Nat) (hn : 2 ≤ n) :
    let L := chunks n hn
    ∃ W, W^2*n ≤ 96^2*2^n ∧
      (∃ f : {s // L.legal s} → Fin W, Function.Injective f) ∧
      L.legal (pair false 0 0 true none) ∧
      (∀ t s v, L.legal s → L.legal ((L.gate t s).2 v)) ∧
      ∀ z : Wire → Bool, ∃ w e last r, r + Bool.toNat last ≤ 2 ∧
        L.Path z (2*n+2^n) (keep w e none) n n (2^n) last r ∧
        ((e && w 0) = true ↔
          (∀ j < n, z (.x j) = z (.i j)) ∧ z (.v (pos n z n)) = true) := by
  obtain ⟨S,room,bound⟩ := split n hn
  let L := chunks n hn
  exact ⟨24*S,bound,L.width room,L.initial,fun t _ v h => L.legal_step t v h,L.complete⟩

#print axioms upper
end TwoScan
