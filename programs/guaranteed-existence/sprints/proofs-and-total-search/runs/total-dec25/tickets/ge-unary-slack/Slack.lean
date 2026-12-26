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

-- When two reference signs disagree, precisely one of four patterns fires.
def edgeError (p m n : Bool) : ℤ :=
  if m = n then 0 else if p = n then 1 else -1

theorem localAddition : ∀ p q r m n o : Bool,
    addError o p q r + edgeError p m o + edgeError q n o =
    neq m p + neq n q - neq o r := by decide

theorem localEscape : ∀ a b m n p c : Bool,
    neq m p = edgeError p m n + neq n p * neq a b + same n (!p) c -
      neq n p * copyError a b n c := by decide

def breaks (bad : ℕ → Bool) : ℕ → ℕ
  | 0 => 0
  | n+1 => if bad n then breaks bad n + 1 else breaks bad n

-- Bound even if a marked stage can set the next coordinate arbitrarily.
theorem sparse (t k : ℕ) (a : ℕ → ℤ) (bad : ℕ → Bool) (C : ℤ)
    (cap : ∀ i ≤ t, |3 * a i - 2^k| ≤ C)
    (step : ∀ i < t, bad i = false → a (i+1) = 2^k - 2 * a i) :
    (2 : ℤ)^t ≤ (2*C)^(breaks bad t) * C := by
  have nz (i : ℕ) : 1 ≤ |3 * a i - (2 : ℤ)^k| := by
    have := dyadic k
    rw [abs_eq_max_neg]
    omega
  have hc := (nz 0).trans (cap 0 (Nat.zero_le t))
  have nn (i : ℕ) : 0 ≤ (2*C)^(breaks bad i) := pow_nonneg (by omega) _
  suffices h : ∀ i ≤ t, (2 : ℤ)^i ≤ (2*C)^(breaks bad i) * |3 * a i - 2^k| by
    exact (h t le_rfl).trans (mul_le_mul_of_nonneg_left (cap t le_rfl) (nn t))
  intro i
  induction i with
  | zero =>
    intro _
    simpa [breaks] using nz 0
  | succ i ih =>
    intro hi
    have h := mul_le_mul_of_nonneg_right (ih (by omega)) (show (0 : ℤ) ≤ 2 by decide)
    rw [pow_succ]
    apply le_trans h
    cases hb : bad i with
    | false =>
      have e : 3 * a (i+1) - 2^k = (3 * a i - 2^k) * (-2) := by
        rw [step i hi hb]
        ring
      simp only [breaks, hb, Bool.false_eq_true, if_false, e, abs_mul,
        show |(-2 : ℤ)| = 2 by decide, mul_assoc, le_refl]
    | true =>
      simp only [breaks, hb, if_true, pow_succ]
      calc
        _ ≤ (2*C)^(breaks bad i) * C * 2 :=
          mul_le_mul_of_nonneg_right
            (mul_le_mul_of_nonneg_left (cap i (by omega)) (nn i)) (by decide)
        _ = (2*C)^(breaks bad i) * (2*C) * 1 := by ring
        _ ≤ _ := mul_le_mul_of_nonneg_left (nz (i+1))
          (mul_nonneg (nn i) (by omega))

#print axioms localAddition
#print axioms localEscape
#print axioms sparse
end UnarySlack
