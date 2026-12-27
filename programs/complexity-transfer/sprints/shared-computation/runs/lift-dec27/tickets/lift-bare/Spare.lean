import Mathlib.Data.Matrix.Rank
import Mathlib.Data.Fintype.Option
import Mathlib.Algebra.BigOperators.Ring.Finset

/-! A right inverse for the word matrix over an arbitrary field. -/
namespace Spare
open Finset

variable {V A K : Type} [Fintype V] [Fintype A] [DecidableEq V] [DecidableEq A] [Field K]

/-- A factor is one at an omitted site, and otherwise tests word disagreement. -/
def factor (S : Finset V) (i : V) (a : A) (b : Option A) : K :=
  if i ∈ S ∧ some a = b then 0 else 1

def weight (t : A) (b : Option A) : K :=
  (if b = none then 1 else 0) - (if b = some t then 1 else 0)

omit [Fintype V] in
theorem point (S : Finset V) (i : V) (a t : A) :
    ∑ b : Option A, (factor S i a b : K) * weight t b =
      if i ∈ S ∧ a = t then 1 else 0 := by
  simp [weight, mul_sub, sum_sub_distrib]
  by_cases h : i ∈ S ∧ a = t <;> simp [factor, h]

theorem tensor (S : Finset V) (a t : V → A) :
    ∑ b : V → Option A, (∏ i, (factor S i (a i) (b i) : K)) * (∏ i, weight (t i) (b i)) =
      if S = univ ∧ a = t then 1 else 0 := by
  simp_rw [← prod_mul_distrib]
  rw [← Fintype.prod_sum (fun i b => (factor S i (a i) b : K) * weight (t i) b)]
  simp_rw [point]
  by_cases h : S = univ ∧ a = t
  · rw [if_pos h, h.1, h.2]
    simp
  rw [if_neg h]
  have bad : ∃ i, ¬ (i ∈ S ∧ a i = t i) := by
    by_contra! clean
    exact h ⟨eq_univ_of_forall (fun i => (clean i).1), funext (fun i => (clean i).2)⟩
  obtain ⟨i, hi⟩ := bad
  exact prod_eq_zero (mem_univ i) (if_neg hi)

def lifted (c : Finset V → K) : Matrix (V → A) (V → Option A) K :=
  Matrix.of fun a b => ∑ S, c S * ∏ i, factor S i (a i) (b i)

def diff : Matrix (V → Option A) (V → A) K :=
  Matrix.of fun b t => ∏ i, weight (t i) (b i)

theorem cancel (c : Finset V → K) (top : c univ = 1) :
    lifted (A := A) c * diff (V := V) (A := A) (K := K) = 1 := by
  ext a t
  simp only [Matrix.mul_apply, lifted, diff, Matrix.of_apply, sum_mul, mul_assoc]
  rw [sum_comm]
  simp_rw [← mul_sum, tensor]
  by_cases h : a = t <;> simp [Matrix.one_apply, h, top]

theorem full (c : Finset V → K) (top : c univ = 1) :
    (lifted (A := A) c).rank = Fintype.card A ^ Fintype.card V := by
  have h := Matrix.rank_mul_le_left (lifted (A := A) c) diff
  rw [cancel c top, Matrix.rank_one] at h
  rw [← Fintype.card_fun]
  exact le_antisymm (Matrix.rank_le_card_height _) h

#print axioms point
#print axioms tensor
#print axioms cancel
#print axioms full
end Spare
