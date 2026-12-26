import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! Sizes, tuple dominance and the two payments in the dense proof. -/
namespace DensePayment
open Finset

/-- This counts both the outside matching and its private and common banks. -/
theorem sizes (v : ℕ) (large : 640 ≤ v) :
    let d := (v - (v + 1) / 2) / 32
    let H := 5 * d
    let s := (v + 1) / 2 - H
    let core := H + 4 * (d + 1) + 6 * d
    let outside := 2 * d + (H + 4 * d) + 4 * (d + 1)
    10 ≤ d ∧ d = v / 64 ∧ 64 * d ≤ v ∧
    s + core + outside ≤ v ∧ v * (v - 1) / 2 ≤ 4096 * (d * d) := by
  dsimp only
  refine ⟨by omega, by omega, by omega, by omega, ?_⟩
  have small : v ≤ 71 * ((v - (v + 1) / 2) / 32) := by omega
  have lower : 2 * (v * (v - 1) / 2) ≤ v * (v - 1) := by omega
  nlinarith [Nat.mul_le_mul small small, Nat.mul_le_mul_left v (Nat.sub_le v 1)]

theorem block (b T d : ℕ) (main : T ≤ d) (extra : 2 * b * T ≤ d) :
    T * (5 * (2 + 4 * b) + 9 * b) ≤ 29 * d := by
  nlinarith

/-- With old exclusive class sizes a and b and common class size c,
both overflows fit after the common vertices have been placed. -/
theorem placement (a b c A B C : ℕ)
    (first : a+c ≤ A+C) (second : b+c ≤ B+C)
    (common : c ≤ C) (both : a+b+c ≤ A+B+C) :
    c + (a-A) + (b-B) ≤ C := by
  omega

structure Data where
  first : ℕ
  second : ℕ
  bit : ℕ
  common : ℕ

def fits (u v : Data) : Prop :=
  u.bit ≤ v.bit ∧
  u.first - u.bit ≤ v.first - v.bit ∧
  u.second - u.bit ≤ v.second - v.bit ∧
  u.common ≤ v.common ∧
  u.first + u.second - 2 * u.bit - u.common ≤
    v.first + v.second - 2 * v.bit - v.common

/-- Indexed by whether the advanced vertex is listed first or second. -/
def growth (rev : Bool) (D k c : ℕ) : Data :=
  if rev then ⟨D,D+k,1,c⟩ else ⟨D+k,D,1,c⟩

theorem references (D C : ℕ) (rev : Bool) :
    fits ⟨D,D,0,C⟩ ⟨D+4,D+4,0,C+4⟩ ∧
    fits ⟨D,D,1,C⟩ ⟨D+5,D+5,1,C+4⟩ ∧
    fits ⟨D,D,1,D-2⟩ (growth rev D 4 (D-2)) ∧
    fits ⟨D,D,1,D-1⟩ (growth rev D 5 (D-1)) := by
  cases rev <;> simp only [fits, growth, Bool.false_eq_true, ↓reduceIte] <;> omega

/-- At a single direct pair the new graph dominates the comparison
tuple for the missing edge. The matching gains at least the positive
part of its gap, even when the formal difference is negative. -/
theorem direct (before after ref low high now : ℝ)
    (lost : ref ≤ after) (gain : high ≤ now) (mono : low ≤ now)
    (order : max 0 (before - ref) ≤ max 0 (high - low)) :
    before + low ≤ after + now := by
  have hu : max 0 (high - low) ≤ now - low := max_le (by linarith) (by linarith)
  linarith [le_max_right (0:ℝ) (before - ref)]

variable {I : Type}

def gap (F : Finset I) (high low : I → ℝ) : ℝ :=
  ∑ i ∈ F, max 0 (high i - low i)

/-- The single main row and the two companion rows share the same
column set F. At each row take the positive part before summing. -/
theorem incident (F : Finset I)
    (old ref now a aRef aNew b bRef bNew : I → ℝ)
    (loss : ∀ i ∈ F, ref i ≤ now i)
    (ga : ∀ i ∈ F, a i ≤ aNew i ∧ aRef i ≤ aNew i)
    (gb : ∀ i ∈ F, b i ≤ bNew i ∧ bRef i ≤ bNew i)
    (qa : gap F old ref ≤ 2 * gap F aRef a)
    (qb : gap F old ref ≤ 2 * gap F bRef b) :
    (∑ i ∈ F, old i) + (∑ i ∈ F, a i) + (∑ i ∈ F, b i) ≤
    (∑ i ∈ F, now i) + (∑ i ∈ F, aNew i) + (∑ i ∈ F, bNew i) := by
  have hl : (∑ i ∈ F, old i) - (∑ i ∈ F, now i) ≤ gap F old ref := by
    rw [← sum_sub_distrib]
    exact sum_le_sum fun i hi =>
      (sub_le_sub_left (loss i hi) _).trans (le_max_right _ _)
  have grow (x y z : I → ℝ) (h : ∀ i ∈ F, x i ≤ z i ∧ y i ≤ z i) :
      gap F y x ≤ (∑ i ∈ F, z i) - (∑ i ∈ F, x i) := by
    rw [← sum_sub_distrib]
    exact sum_le_sum fun i hi =>
      max_le (sub_nonneg.mpr (h i hi).1) (sub_le_sub_right (h i hi).2 _)
  linarith [grow _ _ _ ga, grow _ _ _ gb]

#print axioms sizes
#print axioms block
#print axioms placement
#print axioms references
#print axioms direct
#print axioms incident
end DensePayment
