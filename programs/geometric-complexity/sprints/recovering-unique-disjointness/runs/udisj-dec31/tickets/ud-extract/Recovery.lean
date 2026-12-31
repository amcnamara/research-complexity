import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/- Verification of the uniform step after the word and band have been selected.
   All Gram entries are divided by s, all observations by sqrt s. -/

namespace UdisjExtract
open Finset

variable {I P R : Type} [Fintype I] [Fintype R]

def energy {A : Type} [Fintype A] (x : A → ℝ) : ℝ := ∑ i, x i ^ 2

theorem energy_nonneg (x : I → ℝ) : 0 ≤ energy x :=
  sum_nonneg fun _ _ => sq_nonneg _

/-- A Gram diagonal of at least one and off-diagonal energy ≤ 1/4 give
    a uniform quadratic lower bound, including arbitrary signed errors. -/
theorem gram (d : I → ℝ) (y : R → ℝ) (diag : I → ℝ) (off : I → I → ℝ)
    (hd : ∀ i, 1 ≤ diag i)
    (ho : ∑ i, energy (off i) ≤ 1 / 4)
    (expand : energy y = (∑ i, diag i * d i ^ 2) +
      ∑ i, d i * (∑ j, off i j * d j)) :
    energy d ≤ 2 * energy y := by
  let a (i : I) : ℝ := ∑ j, off i j * d j
  have hn := energy_nonneg d
  have ha : energy a ≤ (1 / 4) * energy d := by
    calc
      _ ≤ ∑ i, energy (off i) * energy d :=
        sum_le_sum fun i _ => sum_mul_sq_le_sq_mul_sq univ (off i) d
      _ = (∑ i, energy (off i)) * energy d := (sum_mul ..).symm
      _ ≤ _ := mul_le_mul_of_nonneg_right ho hn
  have hs : (∑ i, d i * a i) ^ 2 ≤ energy d * (1 / 4 * energy d) :=
    (sum_mul_sq_le_sq_mul_sq univ d a).trans (mul_le_mul_of_nonneg_left ha hn)
  have hlow : -(energy d / 2) ≤ ∑ i, d i * a i := by
    by_contra! h
    nlinarith [mul_pos (sub_pos.mpr h) (show 0 < energy d / 2 - ∑ i, d i * a i by linarith)]
  have hdiag : energy d ≤ ∑ i, diag i * d i ^ 2 :=
    sum_le_sum fun i _ => le_mul_of_one_le_left (sq_nonneg _) (hd i)
  change energy y = _ + ∑ i, d i * a i at expand
  linarith

/-- One part of one row may use a smaller set of pairs than the other. -/
theorem part (A : Finset P) (f c : P → ℝ) (bound : ∀ j, f j ^ 2 ≤ 1)
    (a : ℝ) (count : (A.card : ℝ) ≤ a) :
    (∑ j ∈ A, c j * f j) ^ 2 ≤ a * ∑ j ∈ A, c j ^ 2 := by
  have h : ∑ j ∈ A, f j ^ 2 ≤ a := by
    calc
      _ ≤ ∑ _j ∈ A, (1 : ℝ) := sum_le_sum fun j _ => bound j
      _ = (A.card : ℝ) := by simp
      _ ≤ _ := count
  rw [mul_comm a]
  exact (sum_mul_sq_le_sq_mul_sq A c f).trans
    (mul_le_mul_of_nonneg_left h (sum_nonneg fun _ _ => sq_nonneg _))

/-- Split C f into terms incident to the row index and the other terms.
    The row sets and both budgets are independent of f. -/
theorem pairBound (A B : I → Finset P) (C : I → P → ℝ) (m : ℝ)
    (hm : 0 ≤ m) (ha : ∀ i, ((A i).card : ℝ) ≤ m)
    (hb : ∀ i, ((B i).card : ℝ) ≤ m ^ 2)
    (e₁ : 1024 * m ^ 2 * (∑ i, ∑ j ∈ A i, C i j ^ 2) ≤ 1)
    (e₂ : 1024 * m ^ 3 * (∑ i, ∑ j ∈ B i, C i j ^ 2) ≤ 1)
    (f : P → ℝ) (hf : ∀ j, f j ^ 2 ≤ 1)
    (u : I → ℝ) (hu : ∀ i, u i = (∑ j ∈ A i, C i j * f j) + ∑ j ∈ B i, C i j * f j) :
    256 * m * energy u ≤ 1 := by
  have h : energy u ≤ ∑ i, (2 * m * (∑ j ∈ A i, C i j ^ 2) +
                             2 * m ^ 2 * (∑ j ∈ B i, C i j ^ 2)) := by
    refine sum_le_sum fun i _ => ?_
    rw [hu i]
    nlinarith only [part (A i) f (C i) hf m (ha i), part (B i) f (C i) hf (m ^ 2) (hb i),
      sq_nonneg ((∑ j ∈ A i, C i j * f j) - ∑ j ∈ B i, C i j * f j)]
  rw [sum_add_distrib, ← mul_sum, ← mul_sum] at h
  linarith only [e₁, e₂, mul_le_mul_of_nonneg_left h hm]

/-- From the normal equation for -2 V d + 4 U f = e and y = V d,
    use Young's inequality to avoid division by a possibly zero norm. -/
theorem recover (d u w : I → ℝ) (y e : R → ℝ) (m : ℝ) (hm : 0 ≤ m)
    (coercive : energy d ≤ 2 * energy y)
    (pair : 256 * m * energy u ≤ 1)
    (width : 16 * m * energy e ≤ 1)
    (eqn : 2 * energy y = 4 * (∑ i, d i * u i) - ∑ j, y j * e j)
    (hw : energy w ≤ 4 * m) :
    |∑ i, w i * d i| ≤ 1 := by
  have cross : 8 * (∑ i, d i * u i) ≤ energy d + 16 * energy u := by
    unfold energy
    rw [mul_sum, mul_sum, ← sum_add_distrib]
    exact sum_le_sum fun i _ => by nlinarith [sq_nonneg (d i - 4 * u i)]
  have noise : -2 * (∑ j, y j * e j) ≤ energy y + energy e := by
    unfold energy
    rw [mul_sum, ← sum_add_distrib]
    exact sum_le_sum fun i _ => by nlinarith [sq_nonneg (y i + e i)]
  have h : energy d ≤ 32 * energy u + 2 * energy e := by
    linarith only [eqn, coercive, cross, noise]
  have hd : 4 * m * energy d ≤ 1 := by
    linarith only [pair, width, mul_le_mul_of_nonneg_left h hm]
  have hh : (∑ i, w i * d i) ^ 2 ≤ 1 :=
    (sum_mul_sq_le_sq_mul_sq univ w d).trans
      ((mul_le_mul_of_nonneg_right hw (energy_nonneg d)).trans hd)
  apply abs_le.mpr
  constructor <;> nlinarith [sq_nonneg ((∑ i, w i * d i) - 1),
                             sq_nonneg ((∑ i, w i * d i) + 1)]

#print axioms gram
#print axioms part
#print axioms pairBound
#print axioms recover
end UdisjExtract
