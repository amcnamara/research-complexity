import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

open Finset

namespace MovingBin

variable {V I : Type} [Fintype V] [Fintype I]

/-- Pair endpoints first. Each edge with different values contributes
one in each direction to the unoriented flip indicator. -/
theorem pairing (swap : V ≃ V) (s f : V → ℤ)
    (pair : ∀ x, s x * f x + s (swap x) * f (swap x) =
       2 * (if f x = f (swap x) then (0:ℤ) else 1)) :
    ∑ x, (if f x = f (swap x) then (0:ℤ) else 1) =
      ∑ x, s x * f x := by
  have h := sum_congr (s₁ := (univ : Finset V)) rfl (fun x _ => pair x)
  rw [sum_add_distrib, ← mul_sum] at h
  have e : ∑ x, s (swap x) * f (swap x) = ∑ x, s x * f x :=
    Equiv.sum_comp swap (fun x => s x * f x)
  rw [e] at h
  omega

theorem orientedPair (u v a b : ℤ)
    (ua : u = 1 ∨ u = -1) (uv : v = -u)
    (one : a = 1 ∨ a = -1) (two : b = 1 ∨ b = -1)
    (up : u = 1 → b ≤ a) (down : u = -1 → a ≤ b) :
    u*a + v*b = 2 * (if a = b then (0:ℤ) else 1) := by
  subst v
  rcases ua with h|h <;> rw [h] <;> simp only [one_mul, neg_mul, neg_neg] <;>
    split <;> omega

/-- Sign changes used to orient different coordinates need not agree.
Only the zero correlations of the resulting signs are used here. -/
theorem edgeBound [DecidableEq I] (s : I → V → ℤ) (f : V → ℤ)
    (orth : ∀ i j, ∑ x, s i x * s j x =
       if i = j then (Fintype.card V : ℤ) else 0)
    (sign : ∀ x, (f x)^2 = 1) :
    (∑ i, ∑ x, s i x * f x)^2 ≤
      (Fintype.card I : ℤ) * Fintype.card V ^ 2 := by
  have square : ∑ x, (∑ i, s i x)^2 =
      (Fintype.card I : ℤ) * Fintype.card V := by
    simp only [sq, sum_mul, mul_sum]
    rw [sum_comm]
    calc
      _ = ∑ i, ∑ j, ∑ x, s i x * s j x := by
        apply sum_congr rfl
        intro i _
        rw [sum_comm]
        simp only [mul_comm]
      _ = _ := by simp [orth]
  have hf : ∑ x, (f x)^2 = (Fintype.card V : ℤ) := by simp [sign]
  have h := sum_mul_sq_le_sq_mul_sq univ (fun x => ∑ i, s i x) f
  rw [square, hf, mul_assoc, ← sq] at h
  simp only [sum_mul] at h
  rw [sum_comm]
  exact h

#print axioms pairing
#print axioms orientedPair
#print axioms edgeBound
end MovingBin
