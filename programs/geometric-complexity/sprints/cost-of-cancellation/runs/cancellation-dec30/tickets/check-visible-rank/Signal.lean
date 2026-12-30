import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! An exact response on selected weights. The exterior sum can be an
arbitrary function of all the signs, fixed across interior bit queries. -/
namespace VisibleRank.Signal
noncomputable section
open Finset
variable {I L : Type*} [Fintype I] [DecidableEq I] [Fintype L]

def bit (x : I → Bool) (i : I) : ℝ := if x i then 1 else -1
def flipAt (i : I) (x : I → Bool) := Function.update x i (!x i)
def corr (i : I) (f : (I → Bool) → ℝ) := ∑ x, bit x i * f x

omit [Fintype I] in
theorem flipInvolution (i : I) : Function.Involutive (flipAt i) := by
  intro x
  simp [flipAt, Function.update_idem, Function.update_eq_self]

theorem cancel (i : I) (f : (I → Bool) → ℝ)
    (fixed : ∀ x, f (flipAt i x) = f x) : corr i f = 0 := by
  have h := Equiv.sum_comp ((flipInvolution i).toPerm (flipAt i)) (fun x => bit x i * f x)
  have neg (x : I → Bool) : bit (flipAt i x) i = -bit x i := by
    cases eq : x i <;> simp [flipAt, bit, eq]
  change (∑ x, bit (flipAt i x) i * f (flipAt i x)) = corr i f at h
  simp only [neg, fixed, neg_mul, sum_neg_distrib] at h
  unfold corr at *
  linarith

theorem diagonal (i j : I) (δ : ℝ) :
    corr i (fun x => 1 + δ * bit x j) =
    if i = j then (Fintype.card (I → Bool) : ℝ) * δ else 0 := by
  split
  next e =>
    subst j
    have unit (x : I → Bool) : bit x i * (1 + δ * bit x i) = bit x i * 1 + δ := by
      unfold bit
      split <;> ring
    have zero := cancel i (fun _ => 1) (fun _ => rfl)
    unfold corr at *
    simp only [unit, sum_add_distrib, zero, sum_const, card_univ, nsmul_eq_mul, zero_add]
  next ne =>
    apply cancel
    intro x
    simp [bit, flipAt, Function.update_of_ne (Ne.symm ne)]

/-- This is the identity before dividing by the number of sign strings.
The row may depend on all signs. The factor column is shared. -/
theorem response (δ : ℝ) (f : L → (I → Bool) → ℝ) (g : Finset I → L → ℝ)
    (D : (I → Bool) → ℝ) (U : Finset I)
    (table : ∀ S ⊆ U, ∀ x, (∑ l, f l x * g S l) = D x + ∑ j ∈ S, (1 + δ * bit x j))
    (S : Finset I) (sub : S ⊆ U) (i : I) :
    (∑ l, corr i (f l) * g S l) =
      corr i D + if i ∈ S then (Fintype.card (I → Bool) : ℝ) * δ else 0 := by
  calc
    _ = ∑ x, bit x i * (∑ l, f l x * g S l) := by
      simp only [corr, sum_mul, mul_sum, mul_assoc]
      rw [sum_comm]
    _ = corr i D + ∑ j ∈ S, corr i (fun x => 1 + δ * bit x j) := by
      simp only [table S sub, mul_add, mul_sum, sum_add_distrib, corr]
      rw [sum_comm (s := univ) (t := S), sum_comm (s := univ) (t := S)]
    _ = _ := by simp only [diagonal, sum_ite_eq]

#print axioms flipInvolution
#print axioms cancel
#print axioms diagonal
#print axioms response
end
end VisibleRank.Signal
