import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Data.Fintype.Pigeonhole
import Mathlib.Data.Fintype.Prod

/-! Two finite steps in the catalogue ceiling argument. The first allows
    one template to serve every address with separate equal-cost partners.
    The second reindexes all delayed contributions by the supplying block. -/

namespace TapePrice

theorem common_template {T A C : Type} [Fintype T] [Fintype A] [Fintype C]
    (cost : T → A → C)
    (large : Fintype.card A * Fintype.card C < Fintype.card T) :
    ∃ t : T, ∀ a : A, ∃ u : T, t ≠ u ∧ cost t a = cost u a := by
  classical
  by_contra h
  have fail (t : T) : ∃ a : A, ¬∃ u : T, t ≠ u ∧ cost t a = cost u a :=
    not_forall.mp (fun ht ↦ h ⟨t, ht⟩)
  let addr (t : T) := Classical.choose (fail t)
  have alone (t : T) : ¬∃ u : T, t ≠ u ∧ cost t (addr t) = cost u (addr t) :=
    Classical.choose_spec (fail t)
  obtain ⟨t, u, hne, heq⟩ := Fintype.exists_ne_map_eq_of_card_lt
    (fun t ↦ (addr t, cost t (addr t))) (by rw [Fintype.card_prod]; exact large)
  have h₁ : addr t = addr u := congrArg Prod.fst heq
  have h₂ : cost t (addr t) = cost u (addr u) := congrArg Prod.snd heq
  exact alone t ⟨u, hne, h₂.trans (congrArg (cost u) h₁.symm)⟩

open Finset
variable {R : Type} [AddCommMonoid R]

theorem partition_blocks (f : ℕ → R) (k b : ℕ) :
    (∑ q ∈ range k, ∑ j ∈ range b, f (q*b+j)) = ∑ i ∈ range (k*b), f i := by
  induction k with
  | zero => simp
  | succ k ih => rw [sum_range_succ, ih, Nat.succ_mul, sum_range_add]

theorem padded_shift (f : ℕ → R) (m n lag : ℕ) (hn : n ≤ m)
    (pre : ∀ i, i < lag → f i = 0) (post : ∀ i, n ≤ i → f i = 0) :
    (∑ i ∈ range m, f (lag+i)) = ∑ i ∈ range n, f i := by
  have left : (∑ i ∈ range lag, f i) = 0 :=
    sum_eq_zero fun i hi ↦ pre i (mem_range.mp hi)
  have right : (∑ i ∈ range (lag+m-n), f (n+i)) = 0 :=
    sum_eq_zero fun i _ ↦ post _ (Nat.le_add_right _ _)
  calc
    _ = ∑ i ∈ range (lag+m), f i := by rw [sum_range_add, left, zero_add]
    _ = ∑ i ∈ range (n+(lag+m-n)), f i := by
      rw [Nat.add_sub_of_le (hn.trans (Nat.le_add_left _ _))]
    _ = _ := by rw [sum_range_add, right, add_zero]

theorem delayed_blocks (f : ℕ → ℕ → R) (n k b h : ℕ) (hn : n ≤ k*b)
    (pre : ∀ e i, i < 2^e → f e i = 0)
    (post : ∀ e i, n ≤ i → f e i = 0) :
    (∑ e ∈ range h, ∑ q ∈ range k, ∑ j ∈ range b, f e (2^e+(q*b+j))) =
      ∑ i ∈ range n, ∑ e ∈ range h, f e i := by
  conv_rhs => rw [sum_comm]
  refine sum_congr rfl fun e _ ↦ ?_
  rw [partition_blocks (fun i ↦ f e (2^e+i))]
  exact padded_shift (f e) _ n _ hn (pre e) (post e)

#print axioms common_template
#print axioms partition_blocks
#print axioms padded_shift
#print axioms delayed_blocks
end TapePrice
