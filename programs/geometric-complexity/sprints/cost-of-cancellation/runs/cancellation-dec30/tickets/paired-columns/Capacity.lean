import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-!
Two capacity estimates for sections over Boolean words. The applications
supply rectangle masses, incidence counts and the designation of which
coordinates are determined. No LP duality or classification is assumed
as a Lean theorem.
-/
namespace PairedColumns

open Finset

variable {I J : Type} [Fintype I] [Fintype J]

/-- For each exceptional rectangle at least a quarter of its unit
capacity is lost. Count them without assuming a disjoint cover. -/
theorem exceptions (mass bad : J → ℝ) (budget : ℝ)
    (demand : ∑ j, mass j = budget)
    (loss : ∀ j, 4 * mass j + bad j ≤ 4) :
    ∑ j, bad j ≤ 4 * ((Fintype.card J : ℝ) - budget) := by
  have h := sum_le_sum (s := univ) (fun j _ => loss j)
  rw [sum_add_distrib, ← mul_sum, demand, sum_const, card_univ, nsmul_eq_mul] at h
  linarith

/-- Count incidence in half units after fixing some bits. A column can
remain undetermined only if no row of degree two touches it. Double
counting with weights two and three bounds the number that remain. -/
theorem undetermined (a : I → J → ℕ) (u : J → ℕ)
    (col : ∀ j, ∑ i, a i j ≤ 2)
    (row : ∀ i, 2 ≤ ∑ j, a i j)
    (flag : ∀ j, u j ≤ 1)
    (cert : ∀ i, ∑ j, a i j = 2 → ∀ j, u j * a i j = 0) :
    6 * Fintype.card I + 2 * ∑ j, u j ≤ 6 * Fintype.card J := by
  let w : I → J → ℕ := fun i j => (3 - u j) * a i j
  have low (i : I) : 6 ≤ ∑ j, w i j := by
    by_cases e : ∑ j, a i j = 2
    · have eq : ∑ j, w i j = ∑ j, 3 * a i j := by
        apply sum_congr rfl
        intro j _
        dsimp [w]
        rw [Nat.sub_mul, cert i e j, Nat.sub_zero]
      rw [eq, ← mul_sum, e]
      decide
    · have h := sum_le_sum (s := univ)
        (fun j _ => Nat.mul_le_mul_right (a i j) (show 2 ≤ 3 - u j by have := flag j; omega))
      rw [← mul_sum] at h
      change 6 ≤ ∑ j, (3 - u j) * a i j
      have := row i
      omega
  have high (j : J) : ∑ i, w i j + 2 * u j ≤ 6 := by
    dsimp [w]
    rw [← mul_sum]
    have h := Nat.mul_le_mul_left (3 - u j) (col j)
    have := flag j
    omega
  have h₁ := sum_le_sum (s := univ) (fun i _ => low i)
  have h₂ := sum_le_sum (s := univ) (fun j _ => high j)
  rw [sum_comm, sum_const, card_univ, smul_eq_mul] at h₁
  rw [sum_add_distrib, ← mul_sum, sum_const, card_univ, smul_eq_mul] at h₂
  omega

/-- The incidence bound and the cost of at most four fixes per unit of
excess combine to give the advertised uniform bound. -/
theorem remaining (m n t f d : ℕ) (size : m = n + t) (used : f ≤ 4 * t)
    (bound : 6 * (n - 2 * f) + 2 * d ≤ 6 * m) :
    d ≤ 27 * t := by
  omega

#print axioms exceptions
#print axioms undetermined
#print axioms remaining

end PairedColumns
