import Mathlib.Data.Nat.Basic
import Mathlib.Data.List.Basic
import Mathlib.Algebra.BigOperators.Group.List.Basic
import Mathlib.Tactic.Ring

/-! Truncated base-b digit sums. Each unresolved leading offset can give
one power. The exponents may coincide, and carries may leave the block. -/
namespace Sparse

def weight (b : ℕ) : ℕ → ℕ → ℕ
  | 0, _ => 0
  | r+1, z => z%b + weight b r (z/b)

variable {b : ℕ}

theorem plusOne (hb : 1 < b) (r z : ℕ) :
    weight b r (z+1) ≤ weight b r z + 1 := by
  induction r generalizing z with
  | zero => simp [weight]
  | succ r ih =>
    have decomp := Nat.mod_add_div z b
    have bound := Nat.mod_lt z (by omega : 0 < b)
    rw [weight, weight]
    by_cases more : z%b+1 < b
    · rw [show z+1 = z%b+1+b*(z/b) by omega,
          Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt more,
          Nat.add_mul_div_left _ _ (by omega), Nat.div_eq_of_lt more, zero_add]
      omega
    · rw [show z+1 = b*(z/b+1) by rw [Nat.mul_succ]; omega,
          Nat.mul_mod_right, Nat.mul_div_cancel_left _ (by omega), zero_add]
      have := ih (z/b)
      omega

theorem plusPower (hb : 1 < b) (r z i : ℕ) :
    weight b r (z+b^i) ≤ weight b r z + 1 := by
  induction r generalizing z i with
  | zero => simp [weight]
  | succ r ih =>
    cases i with
    | zero =>
      rw [pow_zero]
      exact plusOne hb _ _
    | succ i =>
      rw [weight, weight, pow_succ', Nat.add_mul_mod_self_left,
          Nat.add_mul_div_left _ _ (by omega)]
      have := ih (z/b) i
      omega

theorem aligned (hb : 1 < b) (r k : ℕ) : weight b r (b^r*k) = 0 := by
  induction r with
  | zero => rfl
  | succ r ih =>
    rw [weight, pow_succ', Nat.mul_assoc, Nat.mul_mod_right,
        Nat.mul_div_cancel_left _ (by omega), zero_add, ih]

theorem block (hb : 1 < b) (r k : ℕ) (es : List ℕ) :
    weight b r (b^r*k+(es.map (fun i => b^i)).sum) ≤ es.length := by
  induction es with
  | nil => simp [aligned hb]
  | cons i es ih =>
    rw [List.map_cons, List.sum_cons, List.length_cons, ← Nat.add_assoc, Nat.add_right_comm]
    exact (plusPower hb _ _ _).trans (Nat.succ_le_succ ih)

theorem correction {M S C z : ℕ} (hs : 0 < S)
    (lo : S*z ≤ M+S*C) (hi : M ≤ S*z+S*C) :
    z ≤ M/S+C ∧ M/S ≤ z+C := by
  constructor
  · have a : (S*z)/S ≤ (M+S*C)/S := Nat.div_le_div_right lo
    rwa [Nat.mul_div_cancel_left _ hs, Nat.add_mul_div_left _ _ hs] at a
  · have a : M/S ≤ (S*z+S*C)/S := Nat.div_le_div_right hi
    rwa [← Nat.mul_add, Nat.mul_div_cancel_left _ hs] at a

theorem screen {M S C r k q : ℕ} (hb : 1 < b) (hs : 0 < S)
    (es : List ℕ) (count : es.length ≤ q)
    (lo : S*(b^r*k+(es.map (fun i => b^i)).sum) ≤ M+S*C)
    (hi : M ≤ S*(b^r*k+(es.map (fun i => b^i)).sum)+S*C) :
    ∃ z : ℕ, z ≤ M/S+C ∧ M/S ≤ z+C ∧ weight b r z ≤ q := by
  have h := correction hs lo hi
  exact ⟨_,h.1,h.2,(block hb _ _ _).trans count⟩

#print axioms plusOne
#print axioms plusPower
#print axioms aligned
#print axioms block
#print axioms correction
#print axioms screen
end Sparse
