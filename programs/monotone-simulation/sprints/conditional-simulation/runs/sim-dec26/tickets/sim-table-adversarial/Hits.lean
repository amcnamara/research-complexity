import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Ring

namespace Adversarial
open Finset

/-- Each of t requested labels kills at most one in d marks. If fewer
    than h out of g groups survive, at least c=g+1-h kills are needed. -/
theorem markLoss {A E : Type} (W : Finset A) (T : Finset E) (d c : ℕ)
    (hit : A → E → ℕ)
    (marginal : ∀ e ∈ T, d * ∑ a ∈ W, hit a e ≤ W.card) :
    d * c * (W.filter (fun a => c ≤ ∑ e ∈ T, hit a e)).card ≤ T.card * W.card := by
  let bad := W.filter (fun a => c ≤ ∑ e ∈ T, hit a e)
  have count : c * bad.card ≤ ∑ a ∈ W, ∑ e ∈ T, hit a e := by
    calc
      _ = ∑ _a ∈ bad, c := by rw [sum_const, Nat.nsmul_eq_mul, Nat.mul_comm]
      _ ≤ ∑ a ∈ bad, ∑ e ∈ T, hit a e :=
        sum_le_sum fun _ h => (mem_filter.mp h).2
      _ ≤ _ := sum_le_sum_of_subset_of_nonneg (filter_subset _ _) (fun _ _ _ => Nat.zero_le _)
  rw [Nat.mul_assoc]
  apply (Nat.mul_le_mul_left d count).trans
  rw [sum_comm, mul_sum]
  exact (sum_le_sum marginal).trans (by simp [Nat.nsmul_eq_mul])

/-- A list of at most J pools covers at most J times the largest
    compatible fiber. The list may depend arbitrarily on the upper input. -/
theorem listBound {A E : Type} [DecidableEq A] (S : Finset A)
    (L : Finset E) (fiber : E → Finset A) (J p : ℕ)
    (size : L.card ≤ J) (cap : ∀ e ∈ L, (fiber e).card ≤ p)
    (cover : S ⊆ L.biUnion fiber) :
    S.card ≤ J * p := by
  apply (card_le_card cover).trans
  apply card_biUnion_le.trans
  apply (sum_le_sum cap).trans
  rw [sum_const, Nat.nsmul_eq_mul]
  exact Nat.mul_le_mul_right p size

/-- Count the disjoint requirements of a hit on the visible matching
    and a hit on the hidden matching inside one pool of omissions. -/
theorem remaining {V : Type} [DecidableEq V] (R A B : Finset V) (s g h : ℕ)
    (limit : R.card ≤ s) (a : A ⊆ R) (b : B ⊆ R) (apart : Disjoint A B)
    (fixedSize : A.card = g-h) :
    B.card ≤ s-(g-h) := by
  have bound := (card_le_card (union_subset a b)).trans limit
  rw [card_union_of_disjoint apart, fixedSize] at bound
  omega

#print axioms markLoss
#print axioms listBound
#print axioms remaining
end Adversarial
