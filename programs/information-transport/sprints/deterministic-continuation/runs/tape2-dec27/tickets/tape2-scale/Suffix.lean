import Std

/-! Finite invariants for the suffix comparison. No machine or time-class premise. -/
namespace TapeSuffix

section Record

variable {C : Type} (bit : C → Nat → Bool)

/-- A partial table is a function together with the length of its observed prefix. -/
def Agrees (y : Nat → Bool) (j : Nat) (c : C) : Prop :=
  ∀ i, i < j → bit c i = y i

/-- A valid representative may be any legal circuit, and can change at each step. -/
theorem extension (y : Nat → Bool) {j : Nat} {old : C} (h : Agrees bit y j old)
    (c : C) :
    Agrees bit y (j+1) c ↔ Agrees bit (bit old) j c ∧ bit c j = y j := by
  constructor
  · intro ha
    exact ⟨fun i hi => (ha i (by omega)).trans (h i hi).symm, ha j (by omega)⟩
  · rintro ⟨h1, h2⟩ i hi
    by_cases he : i = j
    · exact he.symm ▸ h2
    · exact (h1 i (by omega)).trans (h i (by omega))

theorem dead (y : Nat → Bool) {j k : Nat} (le : j ≤ k)
    (h : ¬ ∃ c, Agrees bit y j c) : ¬ ∃ c, Agrees bit y k c := by
  rintro ⟨c, hc⟩
  exact h ⟨c, fun i hi => hc i (Nat.lt_of_lt_of_le hi le)⟩

end Record

/-- A new row can pay for an arbitrary replay on the first bit after half. -/
theorem remaining {t : Nat → Nat} {N B j : Nat} (hj : j ≤ N)
    (budget : t (N+1) ≤ N * B)
    (localStep : ∀ i, N < 2*i → i ≤ N → t (i+1) ≤ t i + B) :
    t (N+1) ≤ t j + (2 * (N-j+1)) * B := by
  by_cases h : N < 2*j
  · have line (k : Nat) (lo : j ≤ k) (hi : k ≤ N+1) :
        t k ≤ t j + (k-j) * B := by
      induction k with
      | zero => have : j = 0 := by omega
                simp [this]
      | succ k ih =>
        by_cases he : j = k+1
        · simp [he]
        have step := localStep k (by omega) (by omega)
        have prev := ih (by omega) (by omega)
        rw [show k+1-j = k-j+1 by omega, Nat.add_mul, Nat.one_mul]
        omega
    have hi := line (N+1) (by omega) (by omega)
    have hsize : N+1-j ≤ 2 * (N-j+1) := by omega
    have bound := Nat.mul_le_mul_right B hsize
    omega
  · have hsize : N ≤ 2 * (N-j+1) := by omega
    have bound := Nat.mul_le_mul_right B hsize
    omega

/-- Navigate a contiguous truth table, most significant bit first. -/
def offset : List Bool → Nat
  | [] => 0
  | b :: xs => (if b then 2^xs.length else 0) + offset xs

theorem inside (xs : List Bool) : offset xs < 2^xs.length := by
  induction xs with
  | nil => decide
  | cons b xs ih =>
    cases b <;> simp only [List.length_cons, Nat.pow_succ, offset, Bool.false_eq_true,
      ↓reduceIte] <;> omega

/-- The head location also encodes the missing raw suffix for a longer input. -/
theorem recover {xs ys : List Bool}
    (len : xs.length = ys.length) (eq : offset xs = offset ys) : xs = ys := by
  induction xs generalizing ys with
  | nil => simpa using len.symm
  | cons b xs ih =>
    cases ys with
    | nil => simp at len
    | cons c ys =>
      simp only [List.length_cons, Nat.succ.injEq] at len
      have hx := inside xs
      have hy := inside ys
      rw [len] at hx
      simp only [offset, len] at eq
      have h : b = c := by
        cases b <;> cases c <;> simp at eq ⊢ <;> omega
      subst c
      exact congrArg (List.cons b) (ih len (Nat.add_left_cancel eq))

/-- One portable counter update per cell, including the zero-distance branch. -/
def bill : Nat → Nat
  | 0 => 0
  | k+1 => (k+1) * (2^k + 1) + bill k

theorem tableCost (k : Nat) : bill k ≤ 2 * k * 2^k := by
  induction k with
  | zero => simp [bill]
  | succ k ih =>
    have pos : 1 ≤ 2^k := Nat.pow_pos (by decide)
    have aux := Nat.mul_le_mul_left (k+1) pos
    simp only [bill, Nat.pow_succ, Nat.two_mul, Nat.add_mul, Nat.mul_add,
      Nat.mul_one, Nat.one_mul, Nat.mul_two] at aux ih ⊢
    omega

#print axioms extension
#print axioms dead
#print axioms remaining
#print axioms recover
#print axioms tableCost
end TapeSuffix
