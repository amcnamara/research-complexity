import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Card

/-! Conditioning and replay for reciprocal proposals with a common message. -/
namespace Overlap
open Finset
open scoped Classical

variable {A I E : Type}

/-- Any repeated restriction that retains at least one part in p and
consumes one unit of budget leaves this upper bound on the original size. -/
theorem retained (p : ℕ) (size : ℕ → ℕ) (d : ℕ)
    (keep : ∀ i < d, size i ≤ p * size (i+1)) :
    size 0 ≤ p^d * size d := by
  induction d with
  | zero => simp
  | succ d ih =>
    refine (ih fun i hi => keep i (by omega)).trans ?_
    rw [pow_succ, Nat.mul_assoc]
    exact Nat.mul_le_mul_left _ (keep d (by omega))

/-- Count the successful rows in which one transcript can change. -/
theorem rare_union (rows : Finset A) (probes : Finset E)
    (changed : E → Finset A) (Q : ℕ) (pos : 0 < Q)
    (length : probes.card ≤ Q)
    (rare : ∀ e ∈ probes, 2 * Q * (changed e).card ≤ rows.card) :
    2 * (probes.biUnion changed).card ≤ rows.card := by
  have bound := sum_le_sum rare
  rw [sum_const, nsmul_eq_mul, Nat.cast_id, ← mul_sum] at bound
  have h := (Nat.mul_le_mul_left (2*Q) (card_biUnion_le (s := probes)
    (t := changed))).trans (bound.trans (Nat.mul_le_mul_right rows.card length))
  apply Nat.le_of_mul_le_mul_left _ pos
  rwa [← Nat.mul_assoc, Nat.mul_comm Q 2]

/-- The artificial excess fits the real cap up to a factor two.
Rows are the successful inputs remaining after restriction. A name can be
retained on a different half of the rows for every choice of that name. -/
theorem surplus (rows : Finset A) (names : Finset I) (Q R : ℕ)
    (queries : I → Finset E) (changed : E → Finset A)
    (unmatched : A → I → Prop)
    (nonempty : 0 < rows.card) (pos : 0 < Q)
    (length : ∀ i ∈ names, (queries i).card ≤ Q)
    (rare : ∀ i ∈ names, ∀ e ∈ queries i, 2 * Q * (changed e).card ≤ rows.card)
    (replay : ∀ i ∈ names, ∀ a ∈ rows, ¬unmatched a i →
      ∃ e ∈ queries i, a ∈ changed e)
    (cap : ∀ a ∈ rows, (names.filter (unmatched a)).card ≤ R) :
    names.card ≤ 2*R := by
  have many : ∀ i ∈ names, rows.card ≤ 2*(rows.filter fun a => unmatched a i).card := by
    intro i hi
    have hit := rare_union rows (queries i) changed Q pos (length i hi) (rare i hi)
    have sub : (rows.filter fun a => ¬unmatched a i) ⊆ (queries i).biUnion changed := by
      intro a ha
      obtain ⟨ra, missed⟩ := mem_filter.mp ha
      exact mem_biUnion.mpr (replay i hi a ra missed)
    have split := filter_card_add_filter_neg_card_eq_card (s := rows) (fun a => unmatched a i)
    have := card_le_card sub
    omega
  have lo := sum_le_sum many
  have up := sum_le_sum cap
  rw [sum_const, nsmul_eq_mul, Nat.cast_id, ← mul_sum] at lo
  rw [sum_const, nsmul_eq_mul, Nat.cast_id] at up
  have asSum {X : Type} (s : Finset X) (p : X → Prop) [DecidablePred p] :
      (s.filter p).card = ∑ x ∈ s, if p x then 1 else (0 : ℕ) := by
    rw [← sum_filter]
    simp
  simp only [asSum] at lo up
  rw [sum_comm] at up
  apply Nat.le_of_mul_le_mul_right _ nonempty
  rw [Nat.mul_assoc, Nat.mul_comm R rows.card]
  exact lo.trans (Nat.mul_le_mul_left _ up)

#print axioms retained
#print axioms rare_union
#print axioms surplus
end Overlap
