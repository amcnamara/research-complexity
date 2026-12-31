import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Nat.Basic
import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Card

/-!
The analyst knows training labels and a candidate fixed message. A reader can
predict the next bit or abstain. Histories store the most recent bit first.
-/
namespace PartitionHoldout
open Finset

def choices (read : List Bool → Option Bool) :
    ℕ → List Bool → ℕ → ℕ
  | 0, _, k => if k = 0 then 1 else 0
  | n+1, hist, k =>
    match read hist with
    | none => choices read n (false :: hist) k + choices read n (true :: hist) k
    | some b => choices read n (b :: hist) (k-1)

/-- At least k predictions, no mistaken prediction. The reader is deterministic
but may inspect every earlier bit, including those it did not predict. -/
theorem forecast (read : List Bool → Option Bool) (n : ℕ)
    (hist : List Bool) (k : ℕ) :
    2^k * choices read n hist k ≤ 2^n := by
  induction n generalizing hist k with
  | zero =>
    by_cases h : k = 0 <;> simp [choices, h]
  | succ n ih =>
    rw [choices, pow_succ]
    cases read hist with
    | none =>
      simp only [Nat.mul_add]
      have h₀ := ih (false :: hist) k
      have h₁ := ih (true :: hist) k
      omega
    | some b =>
      cases k with
      | zero =>
        have h := ih (b :: hist) 0
        simpa using h.trans (Nat.le_mul_of_pos_right (2^n) (by decide : 0 < 2))
      | succ k =>
        simp only [Nat.add_sub_cancel, pow_succ]
        rw [Nat.mul_right_comm]
        exact Nat.mul_le_mul_right 2 (ih (b :: hist) k)

/-- From a known live prefix exactly one choice kills the label if the
true choice kills it. A true last loss seen in training gives the time. -/
theorem forced (live : Bool → Prop) [DecidablePred live]
    (truth : Bool) (prior : ∃ b, live b) (lost : ¬ live truth) :
    (if live false then true else false) = truth := by
  cases truth with
  | false => simp [lost]
  | true =>
    obtain ⟨b,h⟩ := prior
    cases b with
    | false => simp [h]
    | true => exact (lost h).elim

/-- C cells, at most B exceptions. Each of the other cells has at least
one quarter of the splits, counted in the supplied aggregate bound. -/
theorem excess (C B M S : ℕ) (hits : Fin S → ℕ)
    (quarters : S * C ≤ S * B + 4 * ∑ j, hits j) :
    S * (C - (B + 4*M)) ≤ 4 * ∑ j, (hits j - M) := by
  have a : ∑ j, hits j ≤ ∑ j, (M + (hits j - M)) := by
    apply sum_le_sum
    intro i _
    omega
  rw [sum_add_distrib, sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul] at a
  simp only [Nat.cast_id] at a
  rw [Nat.mul_sub, Nat.mul_add, Nat.mul_left_comm S 4 M, Nat.sub_le_iff_le_add]
  omega

/-- A single bound on excess over all nodes applies to every pruning,
even chosen after the calculation. No depth factor occurs. -/
theorem pruning {α : Type*} (allNodes cut : Finset α)
    (h : cut ⊆ allNodes) (C B M : α → ℕ) (a b R : ℕ)
    (pos : ∑ v ∈ cut, B v = b)
    (cost : ∑ v ∈ cut, M v = a+b)
    (total : ∑ v ∈ allNodes, (C v - (B v + 4*M v)) ≤ R) :
    ∑ v ∈ cut, C v ≤ b + 4*(a+b) + R := by
  have small : (∑ v ∈ cut, (C v - (B v + 4*M v))) ≤ R :=
    (sum_le_sum_of_subset h).trans total
  have point : (∑ v ∈ cut, C v) ≤
      ∑ v ∈ cut, ((B v + 4*M v) + (C v - (B v + 4*M v))) := by
    apply sum_le_sum
    intro i _
    omega
  rw [sum_add_distrib, sum_add_distrib, pos, ← mul_sum, cost] at point
  omega

/-- On parent directions, B is the signed graph reading. A sends each
payload basis vector to a difference on the wrong branch. C records all
newly tight rows. Only a kernel inclusion on the parent is needed. -/
theorem fresh {E : Type*} [AddCommGroup E] [Module ℝ E] {m : ℕ}
    {R : Type*} [Fintype R]
    (A : (Fin m → ℝ) →ₗ[ℝ] E) (B : E →ₗ[ℝ] (Fin m → ℝ))
    (C : E →ₗ[ℝ] (R → ℝ))
    (wrong : ∀ x, B (A x) = x)
    (tie : LinearMap.ker C ≤ LinearMap.ker B) :
    Function.Injective (C.comp A) ∧ m ≤ Fintype.card R := by
  have inj : Function.Injective (C.comp A) := by
    intro x y h
    change C (A x) = C (A y) at h
    have hz : A x - A y ∈ LinearMap.ker C := by
      rw [LinearMap.mem_ker, map_sub, h, sub_self]
    have eq := LinearMap.mem_ker.mp (tie hz)
    rwa [map_sub, wrong, wrong, sub_eq_zero] at eq
  refine ⟨inj, ?_⟩
  simpa using LinearMap.finrank_le_finrank_of_injective inj

#print axioms fresh
#print axioms forecast
#print axioms forced
#print axioms excess
#print axioms pruning
end PartitionHoldout
