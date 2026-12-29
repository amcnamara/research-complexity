import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-!
An estimate on each oriented interface can cost at most twice its error.
The top residual is charged once. Include leaf equations as extra deficits
if desired. Only actual nonleaf junctions need to receive unmatched names.
-/
namespace Junctions
open Finset
noncomputable section

variable {V E C : Type} [Fintype V] [Fintype E] [Fintype C] [DecidableEq V]

def collected (atNode : E → V) (z : E → ℝ) (v : V) :=
  ∑ e, if atNode e = v then z e else 0

theorem once (atNode : E → V) (z : E → ℝ) :
    (∑ v, |collected atNode z v|) ≤ ∑ e, |z e| := by
  unfold collected
  apply (sum_le_sum fun v _ => abs_sum_le_sum_abs _ _).trans
  rw [sum_comm]
  apply le_of_eq
  apply sum_congr rfl
  intro e _
  rw [sum_eq_single (atNode e)]
  · simp
  · intro v _ h
    simp [Ne.symm h]
  · simp

theorem channel (start finish : E → V) (root : V) (z : E → ℝ) (top : ℝ) :
    (∑ v, |collected finish z v - collected start z v +
      (if root = v then top else 0)|) ≤ |top| + 2 * ∑ e, |z e| := by
  calc
    _ ≤ ∑ v, (|collected finish z v| + |collected start z v|
        + (if root = v then |top| else 0)) := by
      apply sum_le_sum
      intro v _
      apply (abs_add_le _ _).trans
      apply add_le_add (abs_sub _ _)
      split <;> simp
    _ ≤ _ := by
      rw [sum_add_distrib, sum_add_distrib]
      simp only [sum_ite_eq, mem_univ, if_true]
      linarith only [once start z, once finish z]

/-- The combinatorial premises identify the hanging slots and inject
unmatched genuine leaf ends into them. -/
theorem leftover {A : Type} [Fintype A]
    (start finish : E → V) (root : V) (z : C → E → ℝ)
    (top : C → ℝ) (slots : C → V → ℕ)
    (account : ∀ c v, (slots c v : ℝ) ≤
       |collected finish (z c) v - collected start (z c) v +
        (if root = v then top c else 0)|)
    (trace : A → Σ c, Σ v, Fin (slots c v)) (unique : Function.Injective trace) :
    (Fintype.card A : ℝ) ≤ (∑ c, |top c|) + 2 * ∑ e, ∑ c, |z c e| := by
  have card := Fintype.card_le_of_injective trace unique
  simp only [Fintype.card_sigma, Fintype.card_fin] at card
  have count : (Fintype.card A : ℝ) ≤ ∑ c, ∑ v, (slots c v : ℝ) := by
    exact_mod_cast card
  refine count.trans ?_
  rw [sum_comm (f := fun e c => |z c e|), mul_sum, ← sum_add_distrib]
  exact sum_le_sum fun c _ => (sum_le_sum (fun v _ => account c v)).trans
    (channel start finish root (z c) (top c))

#print axioms once
#print axioms channel
#print axioms leftover
end
end Junctions
