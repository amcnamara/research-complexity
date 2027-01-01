import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Card

/-! Algebra for the labeled relative maps. The topological premises are separate. -/
namespace Crossing
open Finset

variable {J : Type*}

/-- Raw relative Euler data on one parameter window, including the empty mask. -/
def euler (hit : Finset J → ℤ) (S : Finset J) : ℤ :=
  ∑ I ∈ S.powerset, (-1 : ℤ) ^ I.card * hit I

theorem same_hits (hit hit' : Finset J → ℤ)
    (same : ∀ S, euler hit S = euler hit' S) : hit = hit' := by
  classical
  funext S
  induction S using Finset.strongInductionOn with
  | _ S ih =>
    have eqn := same S
    unfold euler at eqn
    rw [← add_sum_erase _ _ (mem_powerset_self S),
        ← add_sum_erase _ (fun I => (-1 : ℤ) ^ I.card * hit' I) (mem_powerset_self S)] at eqn
    have rem : (∑ I ∈ S.powerset.erase S, (-1 : ℤ) ^ I.card * hit I) =
        ∑ I ∈ S.powerset.erase S, (-1 : ℤ) ^ I.card * hit' I := by
      refine sum_congr rfl ?_
      intro I h
      obtain ⟨hne, hsub⟩ := mem_erase.mp h
      have sub := mem_powerset.mp hsub
      rw [ih I ⟨sub, fun h' => hne (Subset.antisymm sub h')⟩]
    rw [rem] at eqn
    exact mul_left_cancel₀ (pow_ne_zero _ (by decide : (-1 : ℤ) ≠ 0)) (add_right_cancel eqn)

/-- An identity subtable of measurements at one common list of masks. -/
theorem charge [Fintype J] {T : Type*} [Fintype T]
    (mask : T → Finset J) (value : T → Finset J → ℕ)
    (hit : ∀ i, value i (mask i) = 1)
    (miss : ∀ i j, i ≠ j → value i (mask j) = 0) :
    Fintype.card T ≤ 2 ^ Fintype.card J := by
  have inj : Function.Injective mask := by
    intro i j h
    by_contra hne
    have one := hit i
    rw [h, miss i j hne] at one
    exact Nat.zero_ne_one one
  simpa using Fintype.card_le_of_injective mask inj

/-- Tensor product of scalar maps in the two-ended control. -/
theorem product_ranks {n : ℕ} (a b : Fin n → Bool) :
    (∏ i, if a i = b i then (1 : ℕ) else 0) = if a = b then 1 else 0 := by
  classical
  by_cases same : a = b
  · simp [same]
  · have diff : ∃ i, a i ≠ b i := by
      by_contra! h
      exact same (funext h)
    obtain ⟨i, hi⟩ := diff
    rw [if_neg same]
    exact prod_eq_zero (mem_univ i) (if_neg hi)

#print axioms same_hits
#print axioms charge
#print axioms product_ranks
end Crossing
