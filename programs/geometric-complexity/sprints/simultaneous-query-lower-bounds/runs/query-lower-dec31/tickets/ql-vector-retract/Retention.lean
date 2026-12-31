import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Data.Fintype.BigOperators

open Finset

namespace Retention

/-- A level with n memberships contributes its pivot count for n - d
    thresholds. On the other thresholds the outside cap pays. -/
theorem one_table {A : Type*} [Fintype A] [DecidableEq A] (S : Finset A)
    (d p c : ℕ) (win : A → ℕ) (loss : ∑ a ∈ S, (p - win a) ≤ d * p) :
    (∑ t ∈ Ico d (Fintype.card A), if t < S.card then p else c) ≤
      ∑ a, if a ∈ S then win a else c := by
  have hm : S.card ≤ Fintype.card A := card_le_univ _
  have split : (Ico d (Fintype.card A)).filter (· < S.card) = Ico d S.card := by
    ext t
    simp only [mem_filter, mem_Ico]
    omega
  have rest : (Ico d (Fintype.card A)).filter (¬ · < S.card) ⊆
      Ico S.card (Fintype.card A) := by
    intro t ht
    simp only [mem_filter, mem_Ico] at *
    omega
  have h : S.card * p ≤ (∑ a ∈ S, win a) + d * p := by
    calc
      _ = ∑ _a ∈ S, p := by simp
      _ ≤ ∑ a ∈ S, (win a + (p - win a)) := sum_le_sum fun _ _ => by omega
      _ ≤ _ := by rw [sum_add_distrib]; exact Nat.add_le_add_left loss _
  have low : (S.card - d) * p ≤ ∑ a ∈ S, win a := by
    rw [Nat.sub_mul]
    omega
  have hn := card_le_card rest
  rw [Nat.card_Ico] at hn
  have hc : (univ.filter fun a => a ∉ S) = Sᶜ := by ext; simp
  have hs : (univ.filter fun a => a ∈ S) = S := by ext; simp
  rw [sum_ite, sum_ite, split, hc, hs, sum_const, sum_const, sum_const, Nat.card_Ico,
      card_compl]
  simpa using Nat.add_le_add low (Nat.mul_le_mul_right _ hn)

/-- Input ranks for threshold sets and output witnesses for possibly
    different minimizing sets give an average bound on capped ranks. -/
theorem survive {A J : Type*} [Fintype A] [DecidableEq A] [Fintype J]
    (d r : ℕ) (p c : J → ℕ) (S : J → Finset A) (win : J → A → ℕ) (out : A → ℕ)
    (enough : ∀ t ∈ Ico d (Fintype.card A),
      r ≤ ∑ j, if t < (S j).card then p j else c j)
    (loss : ∀ j, ∑ a ∈ S j, (p j - win j a) ≤ d * p j)
    (output : ∀ a, (∑ j, if a ∈ S j then win j a else c j) ≤ out a) :
    (Fintype.card A - d) * r ≤ ∑ a, out a := by
  calc
    _ = ∑ _t ∈ Ico d (Fintype.card A), r := by simp
    _ ≤ ∑ t ∈ Ico d (Fintype.card A), ∑ j, if t < (S j).card then p j else c j :=
      sum_le_sum enough
    _ ≤ ∑ a, ∑ j, if a ∈ S j then win j a else c j := by
      rw [sum_comm, sum_comm (s := univ) (t := univ)]
      exact sum_le_sum fun j _ => one_table _ d _ _ _ (loss j)
    _ ≤ _ := sum_le_sum fun a _ => output a

#print axioms one_table
#print axioms survive

end Retention
