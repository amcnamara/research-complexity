import Mathlib.Algebra.Group.Basic
import Mathlib.Data.Nat.Basic

/- Coefficient and value arrays on the bit cube. A node in coefficient
   space denotes p + z q, where z is the new variable. -/
namespace Corner

inductive Cube (A : Type) : ℕ → Type where
  | leaf : A → Cube A 0
  | fork {n : ℕ} : Cube A n → Cube A n → Cube A (n+1)

open Cube

variable {A : Type} [AddCommGroup A] {n : ℕ}

def origin : {k : ℕ} → Cube A k → A
  | _, leaf x => x
  | _, fork l _ => origin l

def plus : {k : ℕ} → Cube A k → Cube A k → Cube A k
  | _, leaf x, leaf y => leaf (x + y)
  | _, fork a b, fork c d => fork (plus a c) (plus b d)

def count [DecidableEq A] : {k : ℕ} → Cube A k → ℕ
  | _, leaf x => if x = 0 then 0 else 1
  | _, fork a b => count a + count b

def values : {k : ℕ} → Cube A k → Cube A k
  | _, leaf x => leaf x
  | _, fork a b => fork (values a) (plus (values a) (values b))

theorem at_zero (p q : Cube A n) :
    origin (plus p q) = origin p + origin q := by
  induction p with
  | leaf x => cases q; rfl
  | fork a b h _ => cases q; exact h _

theorem shuffle (p q r s : Cube A n) :
    plus (plus p q) (plus r s) = plus (plus p r) (plus q s) := by
  induction p with
  | leaf x =>
    cases q; cases r; cases s
    simp only [plus, add_add_add_comm]
  | fork a b ha hb =>
    cases q; cases r; cases s
    simp only [plus, ha, hb]

theorem linear (p q : Cube A n) :
    values (plus p q) = plus (values p) (values q) := by
  induction p with
  | leaf x => cases q; rfl
  | fork a b ha hb =>
    cases q
    simp only [plus, values, ha, hb]
    exact congrArg (fork _) (shuffle _ _ _ _)

variable [DecidableEq A]

theorem count_add (p q : Cube A n) : count (plus p q) ≤ count p + count q := by
  induction p with
  | leaf x =>
    cases q with
    | leaf y =>
      by_cases hx : x = 0
      · simp [plus, count, hx]
      · simp only [plus, count, hx, if_false]
        split <;> omega
  | fork a b ha hb =>
    cases q with
    | fork c d =>
      simp only [plus, count]
      have := ha c
      have := hb d
      omega

theorem count_cancel (p q : Cube A n) :
    count q ≤ count p + count (plus p q) := by
  induction p with
  | leaf x =>
    cases q with
    | leaf y =>
      by_cases hx : x = 0
      · simp [plus, count, hx]
      · simp only [plus, count, hx, if_false]
        split <;> omega
  | fork a b ha hb =>
    cases q with
    | fork c d =>
      simp only [plus, count]
      have := ha c
      have := hb d
      omega

/-- Product of numbers of nonzero coefficients and nonzero values.
    Only nonvanishing at the all-zero corner is assumed. -/
theorem support_product (p : Cube A n) (hit : origin (values p) ≠ 0) :
    2^n ≤ count p * count (values p) := by
  induction n with
  | zero =>
    cases p
    simp only [values, origin] at hit
    simp [count, values, hit]
  | succ k ih =>
    cases p
    rename_i a b
    change origin (values a) ≠ 0 at hit
    have left := ih a hit
    rw [Nat.pow_succ, Nat.mul_two]
    simp only [count, values]
    by_cases h : origin (plus (values a) (values b)) = 0
    · rw [at_zero] at h
      have nz : origin (values b) ≠ 0 := by
        intro z
        rw [z, add_zero] at h
        exact hit h
      have right := ih b nz
      rw [Nat.add_mul]
      exact Nat.add_le_add
        (Nat.le_trans left (Nat.mul_le_mul_left _ (Nat.le_add_right _ _)))
        (Nat.le_trans right (Nat.mul_le_mul_left _ (count_cancel _ _)))
    · rw [← linear] at h
      have other := ih (plus a b) h
      rw [linear] at other
      rw [Nat.mul_add]
      exact Nat.add_le_add
        (Nat.le_trans left (Nat.mul_le_mul_right _ (Nat.le_add_right _ _)))
        (Nat.le_trans other (Nat.mul_le_mul_right _ (count_add _ _)))


/-- Freeze variables to either bit or retain them. -/
inductive Slice : ℕ → ℕ → Type
  | empty : Slice 0 0
  | zero {n k} : Slice n k → Slice (n+1) k
  | one {n k} : Slice n k → Slice (n+1) k
  | both {n k} : Slice n k → Slice (n+1) (k+1)

variable {k : ℕ}

omit [DecidableEq A] in
def coeff : {m j : ℕ} → Slice m j → Cube A m → Cube A j
  | _, _, .empty, leaf a => leaf a
  | _, _, .zero s, fork a _ => coeff s a
  | _, _, .one s, fork a b => coeff s (plus a b)
  | _, _, .both s, fork a b => fork (coeff s a) (coeff s b)

def sample : {m j : ℕ} → Slice m j → Cube A m → Cube A j
  | _, _, .empty, leaf a => leaf a
  | _, _, .zero s, fork a _ => sample s a
  | _, _, .one s, fork _ b => sample s b
  | _, _, .both s, fork a b => fork (sample s a) (sample s b)

omit [DecidableEq A] in
theorem sample_add (s : Slice n k) (p q : Cube A n) :
    sample s (plus p q) = plus (sample s p) (sample s q) := by
  induction s with
  | empty => cases p; cases q; rfl
  | zero s h => cases p; cases q; exact h _ _
  | one s h => cases p; cases q; exact h _ _
  | both s h =>
    cases p; cases q
    simp only [plus, sample, h]

omit [DecidableEq A] in
theorem restrict_values (s : Slice n k) (p : Cube A n) :
    values (coeff s p) = sample s (values p) := by
  induction s with
  | empty => cases p; rfl
  | zero s h => cases p; exact h _
  | one s h =>
    cases p
    simp only [coeff, sample, values, h, linear]
  | both s h =>
    cases p
    simp only [coeff, sample, values, h, sample_add]

theorem restrict_count (s : Slice n k) (p : Cube A n) :
    count (coeff s p) ≤ count p := by
  induction s with
  | empty => cases p; exact Nat.le_refl _
  | zero s h =>
    cases p
    exact Nat.le_trans (h _) (Nat.le_add_right _ _)
  | one s h =>
    cases p
    exact Nat.le_trans (h _) (count_add _ _)
  | both s h =>
    cases p
    exact Nat.add_le_add (h _) (h _)

/-- A corner hit and density at most b/d on a subcube force at
    least d/b monomials before restriction. -/
theorem rare (s : Slice n k) (p : Cube A n) (b d : ℕ)
    (hit : origin (sample s (values p)) ≠ 0)
    (sparse : count (sample s (values p)) * d ≤ b * 2^k) :
    d ≤ count p * b := by
  rw [← restrict_values] at hit sparse
  have z := Nat.le_trans (support_product _ hit)
    (Nat.mul_le_mul_right _ (restrict_count s p))
  have h := Nat.mul_le_mul_right d z
  rw [Nat.mul_assoc, Nat.mul_comm (2^k)] at h
  have total := Nat.le_trans h (Nat.mul_le_mul_left _ sparse)
  rw [← Nat.mul_assoc] at total
  exact Nat.le_of_mul_le_mul_right total (Nat.pow_pos (by decide))

#print axioms support_product
#print axioms restrict_values
#print axioms restrict_count
#print axioms rare
end Corner
