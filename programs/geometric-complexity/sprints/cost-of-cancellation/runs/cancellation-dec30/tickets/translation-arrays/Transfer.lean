import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Algebra of the common-column transfer and the certificate on the
membership box. The circuit, its size and the rank lower bound (20) are
external. Inputs may use the same wire repeatedly. -/
namespace TranslationArrays

open Finset

/-- Per edge of (5), after removing the common coefficient X. -/
theorem edge (a b x y v : ℝ) (ha : a = 0 ∨ a = 1) (hb : b = 0 ∨ b = 1) :
    (a - b) * y * (v - x) =
      (a - b) * (1 + y*v - 3*b) -
        ((1-b) * (1+y*x) + b * (2-y*x)) * |a-b| := by
  rcases ha with h | h <;> rcases hb with k | k <;>
    rw [h, k] <;> simp <;> ring

variable {I J : Type} [Fintype I] [Fintype J]

/-- Positive mixing in (5) makes the support independent of the query. -/
theorem mix_support (w g : I → ℝ) (hw : ∀ i, 0 < w i) (hg : ∀ i, 0 ≤ g i) :
    0 < ∑ i, w i * g i ↔ ∃ i, 0 < g i := by
  constructor
  · intro h
    by_contra bad
    have z : ∀ i, g i = 0 :=
      fun i => le_antisymm (le_of_not_gt fun p => bad ⟨i, p⟩) (hg i)
    simp [z] at h
  · rintro ⟨i, hi⟩
    exact lt_of_lt_of_le (mul_pos (hw i) hi)
      (single_le_sum (f := fun i => w i * g i)
        (fun j _ => mul_nonneg (hw j).le (hg j)) (mem_univ i))

/-- Identity and positivity of both products on one orientation of (12). -/
theorem oriented (U V f g : ℝ) (hf : |f| ≤ U) (hg : |g| ≤ V) :
    0 ≤ U+f ∧ 0 ≤ U-f ∧ 0 ≤ V+g ∧ 0 ≤ V-g ∧
    U*V+f*g = ((U+f)*(V+g)+(U-f)*(V-g))/2 := by
  rw [abs_le] at hf hg
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · linarith
  · linarith
  · linarith
  · linarith
  · ring

/-- Gate residual (13), with s the number of disagreeing input slots.
For a deterministic gate every output disagreement is bounded by s. -/
theorem gate (s : ℝ) (charge diff : I → ℝ)
    (nonneg : ∀ i, 0 ≤ charge i) (bound : ∀ i, diff i ≤ s) :
    0 ≤ (∑ i, charge i) * s - ∑ i, charge i * diff i := by
  rw [sum_mul]
  exact sub_nonneg.mpr (sum_le_sum fun i _ =>
    mul_le_mul_of_nonneg_left (bound i) (nonneg i))

/-- Each output use of a shared wire adds demand, charged only once at
its producer. After cancellation only the raw-input disagreement remains.
I indexes wires and J indexes gates. The matrices give charges arriving
at a gate from its outputs and passed back to its inputs respectively. -/
theorem telescope (raw leaf diff term : I → ℝ) (out inp : J → I → ℝ)
    (balance : ∀ i, raw i + ∑ j, out j i = leaf i + ∑ j, inp j i)
    (leaf_ok : ∀ i, 0 ≤ term i + leaf i * diff i)
    (gate_ok : ∀ j, 0 ≤ ∑ i, (inp j i - out j i) * diff i) :
    (∑ i, (term i + raw i * diff i)) =
      (∑ i, (term i + leaf i * diff i)) +
        ∑ j, ∑ i, (inp j i - out j i) * diff i ∧
    0 ≤ ∑ i, (term i + raw i * diff i) := by
  have h : (∑ i, (term i + raw i * diff i)) =
      (∑ i, (term i + leaf i * diff i)) +
        ∑ j, ∑ i, (inp j i - out j i) * diff i := by
    rw [sum_comm (f := fun j i => (inp j i - out j i) * diff i),
        ← sum_add_distrib]
    refine sum_congr rfl (fun i _ => ?_)
    rw [← sum_mul, sum_sub_distrib]
    have c := congrArg (fun a : ℝ => a * diff i) (balance i)
    dsimp only at c
    linarith
  exact ⟨h, h.symm ▸ add_nonneg (sum_nonneg fun i _ => leaf_ok i)
    (sum_nonneg fun j _ => gate_ok j)⟩

#print axioms edge
#print axioms mix_support
#print axioms oriented
#print axioms gate
#print axioms telescope

end TranslationArrays
