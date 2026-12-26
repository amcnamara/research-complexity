import Mathlib.Algebra.Order.Ring.Abs
import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! The local Boolean identities, escape and dyadic projection bound.
The row distributions, CNF assembly and cost accounting are hand proofs. -/
namespace UnarySlack

-- The two signs are encoded by Booleans. Negation flips a sign.
def neq (x y : Bool) : ℤ := if x = y then 0 else 1
def same (x y z : Bool) : ℤ := if x = y ∧ y = z then 1 else 0

def addError (m p q r : Bool) : ℤ :=
  -same (!p) (!q) r + same m (!q) r + same m (!p) r + same m (!p) (!q)

def copyError (a b m c : Bool) : ℤ :=
  same b (!m) (!c) + same a (!m) (!c) - same a b (!c) - same a b (!m)

theorem addition : ∀ m p q r : Bool,
    addError m p q r = neq m p + neq m q - neq m r := by decide

theorem copy : ∀ a b m c : Bool,
    copyError a b m c = neq a b - neq m c := by decide

theorem escape : ∀ a b m p c : Bool,
    neq m p = neq m p * neq a b + same m (!p) c - neq m p * copyError a b m c := by
  decide

theorem dyadic (k : ℕ) : (2 : ℤ)^k % 3 = 1 ∨ (2 : ℤ)^k % 3 = 2 := by
  induction k with
  | zero => decide
  | succ k ih => rw [pow_succ]; omega

theorem growth (t k : ℕ) (a b c : ℕ → ℤ)
    (rows : ∀ i < t, a i + c i = 2^k ∧ b i + c i = 2^k ∧
      a i + b i + a (i + 1) = 2^k) :
    (2 : ℤ)^t ≤ 3 * |a t| + 2^k := by
  have h : (2 : ℤ)^t ≤ |3 * a t - 2^k| := by
    induction t with
    | zero =>
      rw [pow_zero, abs_eq_max_neg]
      have := dyadic k
      omega
    | succ n ih =>
      specialize ih (fun i hi => rows i (by omega))
      obtain ⟨h₁, h₂, h₃⟩ := rows n (by omega)
      have e : 3 * a (n+1) - 2^k = (3 * a n - 2^k) * (-2) := by omega
      rw [pow_succ, e, abs_mul, show |(-2 : ℤ)| = 2 by decide]
      omega
  rw [abs_eq_max_neg] at h ⊢
  have hp : 0 ≤ (2 : ℤ)^k := pow_nonneg (by decide) _
  omega

theorem perPad (t k s : ℕ) (a b c : ℕ → ℤ) (mass : ℤ)
    (rows : ∀ i < t, a i + c i = 2^k ∧ b i + c i = 2^k ∧
      a i + b i + a (i + 1) = 2^k)
    (cap : |a t| ≤ 2^s * mass) :
    (2 : ℤ)^t - 2^k ≤ 3 * (2^s * mass) := by
  have := growth t k a b c rows
  omega

#print axioms addition
#print axioms copy
#print axioms escape
#print axioms perPad
end UnarySlack
