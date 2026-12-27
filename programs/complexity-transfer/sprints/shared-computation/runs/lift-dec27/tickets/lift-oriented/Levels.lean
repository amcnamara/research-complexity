import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-! From anchored cuts of the legal-toggle graph to rank charges. -/
namespace Levels
open Finset

def hit (t k : ℕ) := if t < k then 1 else 0
def sep (t k l : ℕ) := if (t < k ↔ t < l) then 0 else 1

lemma count (B k : ℕ) (h : k ≤ B) :
    ∑ t ∈ range B, hit t k = k := by
  induction B generalizing k with
  | zero => simp [show k = 0 by omega]
  | succ B ih =>
    by_cases hk : k = B+1
    · subst k
      have each (i : ℕ) (hi : i ∈ range (B+1)) : hit i (B+1) = 1 :=
        if_pos (mem_range.mp hi)
      rw [sum_congr rfl each]
      simp
    · rw [sum_range_succ, ih _ (by omega)]
      simp [hit, show ¬ B < k by omega]

lemma across (B k l : ℕ) (hk : k ≤ B) (hl : l ≤ B) :
    ∑ t ∈ range B, sep t k l = (k - l) + (l - k) := by
  have eq : (∑ t ∈ range B, sep t k l) + 2 * (∑ t ∈ range B, hit t (min k l)) =
      (∑ t ∈ range B, hit t k) + (∑ t ∈ range B, hit t l) := by
    rw [mul_sum, ← sum_add_distrib, ← sum_add_distrib]
    apply sum_congr rfl
    intro i _
    unfold sep hit
    split_ifs <;> omega
  rw [count B (min k l) (by omega), count B k hk, count B l hl] at eq
  omega

/-- The indicator inequality counts anchor vertices and edges crossing a cut.
    A uniform bound B suffices, with no dependence on B in the conclusion. -/
theorem transfer {X E : Type} [Fintype X] [Fintype E] (anchors : Finset X)
    (a b : E → X) (C B : ℕ) (f : X → ℕ) (g : E → ℕ) (bound : ∀ x, f x ≤ B)
    (diff : ∀ e, f (a e) ≤ g e + f (b e) ∧ f (b e) ≤ g e + f (a e))
    (cuts : ∀ t, ∑ x, hit t (f x) ≤
      C * ((∑ x ∈ anchors, hit t (f x)) + ∑ e, sep t (f (a e)) (f (b e)))) :
    ∑ x, f x ≤ C * ((∑ x ∈ anchors, f x) + ∑ e, g e) := by
  have h := sum_le_sum (s := range B) (fun t _ => cuts t)
  rw [← mul_sum, sum_add_distrib, sum_comm, sum_comm (s := range B) (t := anchors),
    sum_comm (s := range B) (t := univ)] at h
  simp_rw [count B _ (bound _), across B _ _ (bound _) (bound _)] at h
  apply h.trans
  apply Nat.mul_le_mul_left
  apply Nat.add_le_add_left
  apply sum_le_sum
  intro e _
  have := diff e
  omega

#print axioms count
#print axioms across
#print axioms transfer
end Levels
