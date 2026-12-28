import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Group.Hom.Defs
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Finset.Max

/-! Finite cores of the monotone cover and spacing arguments in rank.md. -/
namespace PositiveSteps
open Finset

/-- On an affine top, a nonempty fibre of a system of additional linear
tests takes at least the reciprocal of the number of possible readings.
The codomain is allowed to overcount the attained readings. -/
theorem fibre {A B : Type*} [AddCommGroup A] [AddCommGroup B] [Fintype B] [DecidableEq B]
    (T : Finset A) (L : A →+ B) (z : A) (hz : z ∈ T)
    (aff : ∀ x ∈ T, ∀ y ∈ T, x - y + z ∈ T) :
    T.card ≤ Fintype.card B * #{x ∈ T | L x = L z} := by
  classical
  have sel (b : B) : ∃ y : A, y ∈ T ∧ ((∃ x ∈ T, L x = b) → L y = b) := by
    by_cases h : ∃ x ∈ T, L x = b
    · obtain ⟨x, hx, e⟩ := h
      exact ⟨x, hx, fun _ => e⟩
    · exact ⟨z, hz, fun h' => False.elim (h h')⟩
  choose r hr er using sel
  rw [← card_univ, ← card_product]
  apply card_le_card_of_injOn (fun x => (L x, x - r (L x) + z))
  · intro x hx
    refine mem_product.mpr ⟨mem_univ _, mem_filter.mpr ⟨aff x hx _ (hr _), ?_⟩⟩
    rw [map_add, map_sub, er (L x) ⟨x, hx, rfl⟩, sub_self, zero_add]
  · intro x _ y _ eq
    have h := congrArg Prod.fst eq
    have e := congrArg Prod.snd eq
    change L x = L y at h
    change x - r (L x) + z = y - r (L y) + z at e
    rw [h] at e
    exact sub_left_injective (add_right_cancel e)

variable {A B : Type*}

/-- Greedily take n samples. If each target is hit on at least 1/M
of the top, the proportion still uncovered is at most M/(M+n). -/
theorem greedy (top : Finset A) (ht : top.Nonempty) (hit : B → A → Prop)
    [∀ x, DecidablePred (hit x)] (M n : ℕ)
    (S : Finset B) (dense : ∀ x ∈ S, top.card ≤ M * #{a ∈ top | hit x a}) :
    ∃ (p : Finset A) (r : Finset B), p ⊆ top ∧ p.card ≤ n ∧ r ⊆ S ∧
      (M + n) * r.card ≤ M * S.card ∧ ∀ x ∈ S, x ∉ r → ∃ a ∈ p, hit x a := by
  classical
  induction n generalizing S with
  | zero => exact ⟨∅, S, empty_subset _, by simp, Subset.rfl, by simp,
      fun _ hx hn => False.elim (hn hx)⟩
  | succ n ih =>
    obtain ⟨a, ha, mx⟩ := exists_max_image top
      (fun a => #{x ∈ S | hit x a}) ht
    have pay : S.card ≤ M * #{x ∈ S | hit x a} := by
      apply Nat.le_of_mul_le_mul_left _ (card_pos.mpr ht)
      calc
        top.card * S.card = ∑ _x ∈ S, top.card := by simp [Nat.mul_comm]
        _ ≤ ∑ x ∈ S, M * #{y ∈ top | hit x y} := sum_le_sum dense
        _ = M * ∑ y ∈ top, #{x ∈ S | hit x y} := by
          simp only [← mul_sum, card_filter]
          rw [sum_comm]
        _ ≤ M * ∑ _y ∈ top, #{x ∈ S | hit x a} :=
          Nat.mul_le_mul_left _ (sum_le_sum mx)
        _ = top.card * (M * #{x ∈ S | hit x a}) := by simp [Nat.mul_left_comm]
    let U := S.filter (fun x => ¬hit x a)
    have sub : U ⊆ S := filter_subset _ _
    obtain ⟨p, r, hp, hn, hr, c, cover⟩ := ih U (fun x hx => dense x (sub hx))
    refine ⟨insert a p, r, insert_subset ha hp, (card_insert_le _ _).trans
      (Nat.succ_le_succ hn), hr.trans sub, ?_, ?_⟩
    · have hc : S.card = U.card + #{x ∈ S | hit x a} := by
        rw [Nat.add_comm]
        exact (filter_card_add_filter_neg_card_eq_card (fun x => hit x a)).symm
      have rs := card_le_card (hr.trans sub)
      have bill : M * S.card = M * U.card + M * #{x ∈ S | hit x a} := by
        exact (congrArg (M * ·) hc).trans (Nat.mul_add _ _ _)
      rw [← Nat.add_assoc, Nat.succ_mul]
      omega
    · intro x hx hxr
      by_cases yes : hit x a
      · exact ⟨a, mem_insert_self .., yes⟩
      obtain ⟨y, hy, ey⟩ := cover _ (mem_filter.mpr ⟨hx, yes⟩) hxr
      exact ⟨y, mem_insert_of_mem hy, ey⟩


/-- M steps halve the remaining set. Repeat for the bit length of its size. -/
theorem cover (top : Finset A) (ht : top.Nonempty) (hit : B → A → Prop)
    [∀ x, DecidablePred (hit x)] (M t : ℕ) (pos : 0 < M)
    (S : Finset B) (dense : ∀ x ∈ S, top.card ≤ M * #{a ∈ top | hit x a})
    (small : S.card < 2 ^ t) :
    ∃ p : Finset A, p ⊆ top ∧ p.card ≤ t * M ∧ ∀ x ∈ S, ∃ a ∈ p, hit x a := by
  classical
  induction t generalizing S with
  | zero =>
    rw [pow_zero] at small
    have e := card_eq_zero.mp (show S.card = 0 by omega)
    exact ⟨∅, empty_subset _, by simp, by simp [e]⟩
  | succ t ih =>
    obtain ⟨p, r, hp, hn, hr, c, h⟩ := greedy top ht hit M M S dense
    rw [Nat.add_mul, ← Nat.mul_add] at c
    have half := Nat.le_of_mul_le_mul_left c pos
    rw [pow_succ] at small
    obtain ⟨q, hq, sz, cov⟩ := ih r (fun x hx => dense x (hr hx)) (by omega)
    refine ⟨q ∪ p, union_subset hq hp, ?_, ?_⟩
    · rw [Nat.succ_mul]
      exact (card_union_le _ _).trans (Nat.add_le_add sz hn)
    · intro x hx
      by_cases hx' : x ∈ r
      · obtain ⟨a, ha, yes⟩ := cov _ hx'
        exact ⟨a, mem_union_left _ ha, yes⟩
      obtain ⟨a, ha, yes⟩ := h x hx hx'
      exact ⟨a, mem_union_right _ ha, yes⟩

/-- For the width-four selector a far positive suffices, even if minimizers
tie and the chosen minimizer is different from the far positive. -/
theorem rankDrop (top far chosen h : ℕ) (loss : far + h + 1 ≤ top)
    (minimizes : chosen / 4 ≤ far / 4) :
    chosen / 4 + (h + 1) / 4 ≤ top / 4 := by omega

/-- For descending words in the same bin with fixed minimum spacing,
the count of steps (one less than the count of words) is bounded. -/
theorem occupied (a : ℕ → ℕ) (gap n size : ℕ) (pos : 0 < size)
    (drop : ∀ i < n, a (i+1) + gap ≤ a i)
    (same : a 0 / size = a n / size) :
    n * gap < size := by
  have slide : a n + n * gap ≤ a 0 := by
    clear same
    induction n with
    | zero => simp
    | succ n ih =>
      have before := ih (fun i hi => drop _ (by omega))
      have last := drop n (by omega)
      rw [Nat.succ_mul]
      omega
  have lo := Nat.div_add_mod (a 0) size
  have hi := Nat.div_add_mod (a n) size
  have bound := Nat.mod_lt (a 0) pos
  rw [same] at lo
  omega

#print axioms cover
#print axioms rankDrop
#print axioms occupied
#print axioms fibre
#print axioms greedy
end PositiveSteps
