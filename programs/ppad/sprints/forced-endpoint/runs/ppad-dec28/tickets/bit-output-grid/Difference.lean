import Mathlib.Algebra.Order.Ring.Abs
import Mathlib.Data.Int.Basic
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Long steps on an integer table. The application supplies a constant
nonzero top unit difference using the leading term of a weight polynomial.
The table can be extended arbitrarily after the last argument used if the
constant difference is known only on the finite interval. -/

namespace GridStep

def diff (u : ℕ) : ℕ → (ℕ → ℤ) → ℕ → ℤ
  | 0, f, x => f x
  | j+1, f, x => diff u j f (x+u) - diff u j f x

lemma commute (j u : ℕ) (f : ℕ → ℤ) (x : ℕ) :
    diff u j (fun y => f (y+1) - f y) x =
    diff u j f (x+1) - diff u j f x := by
  induction j generalizing x with
  | zero => rfl
  | succ j ih =>
    simp only [diff, ih]
    rw [show x+u+1 = x+1+u by omega]
    ring

lemma telescope (f : ℕ → ℤ) (C : ℤ) (u x : ℕ)
    (h : ∀ z, x ≤ z → z < x+u → f (z+1) - f z = C) :
    f (x+u) - f x = (u:ℤ)*C := by
  induction u with
  | zero => simp
  | succ u ih =>
    have last := h (x+u) (by omega) (by omega)
    have prev := ih (fun z a b => h z a (by omega))
    rw [← Nat.add_assoc, Nat.cast_succ, add_mul, one_mul]
    omega

theorem scale (j u : ℕ) (f : ℕ → ℤ) (x : ℕ) (C : ℤ)
    (h : ∀ z, x ≤ z → z+j ≤ x+j*u → diff 1 j f z = C) :
    diff u j f x = (u:ℤ)^j*C := by
  induction j generalizing f x with
  | zero => simpa [diff] using h x le_rfl (by simp)
  | succ j ih =>
    have step (z : ℕ) (a : x ≤ z) (b : z < x+u) :
        diff u j f (z+1) - diff u j f z = (u:ℤ)^j*C := by
      rw [← commute]
      apply ih _ z
      intro y hy last
      rw [commute]
      apply h y (by omega)
      rw [Nat.succ_mul]
      omega
    rw [diff, telescope (diff u j f) _ u x step, pow_succ']
    ring

theorem bound (j u : ℕ) (f : ℕ → ℤ) (Q : ℤ) (x : ℕ)
    (h : ∀ z, x ≤ z → z ≤ x+j*u → |f z| ≤ Q) :
    |diff u j f x| ≤ (2:ℤ)^j*Q := by
  induction j generalizing x with
  | zero => simpa [diff] using h x le_rfl (by simp)
  | succ j ih =>
    rw [Nat.succ_mul] at h
    have left := ih x (fun z a b => h z a (by omega))
    have right := ih (x+u) (fun z a b => h z (by omega) (by omega))
    rw [diff, pow_succ', mul_assoc]
    exact (abs_sub _ _).trans (by omega)

theorem necessary (j u : ℕ) (f : ℕ → ℤ) (Q C : ℤ) (nz : C ≠ 0)
    (top : ∀ z, z+j ≤ j*u → diff 1 j f z = C)
    (cap : ∀ z, z ≤ j*u → |f z| ≤ Q) :
    (u:ℤ)^j ≤ 2^j*Q := by
  have s := scale j u f 0 C (fun z _ hz => top z (by simpa using hz))
  have b := bound j u f Q 0 (fun z _ hz => cap z (by simpa using hz))
  rw [s, abs_mul, abs_pow, abs_of_nonneg (Int.natCast_nonneg u)] at b
  have one : 1 ≤ |C| := by rw [le_abs]; omega
  have mul := mul_le_mul_of_nonneg_left one (pow_nonneg (Int.natCast_nonneg u) j)
  rw [mul_one] at mul
  exact mul.trans b

#print axioms scale
#print axioms bound
#print axioms necessary
end GridStep
