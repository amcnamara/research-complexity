import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic

namespace Common.Collapse
open Finset
open scoped Classical

variable {X I D : Type}

/-- An intersection of odd size gives a forced edge. -/
def OddHit (u : X → I → D) (S : Finset I) (x y : X) : Prop :=
  (S.filter fun i => u x i = u y i).card % 2 = 1

def Small (u : X → I → D) (m : ℕ) (A : Finset X) (S : Finset I) : Prop :=
  ∀ C ⊆ A, (∀ x ∈ C, ∀ y ∈ C, OddHit u S x y) → C.card ≤ m

/-- Equality propagates along the chosen arrows. Every vertex of the
    selected cycle can be reached from every other one. -/
lemma sync (u : X → I → D) (T : Finset I) (next : I → I)
    (orbit : ∀ i ∈ T, ∀ j ∈ T, ∃ n : ℕ, next^[n] i = j)
    (step : ∀ i ∈ T, next i ∈ T)
    (Y : Finset X)
    (arrow : ∀ x ∈ Y, ∀ y ∈ Y, ∀ i ∈ T, u x i = u y i → u x (next i) = u y (next i)) :
    ∀ x ∈ Y, ∀ y ∈ Y, ∀ i ∈ T, ∀ j ∈ T, u x i = u y i → u x j = u y j := by
  intro x hx y hy i hi j hj eq
  obtain ⟨n,hn⟩ := orbit i hi j hj
  have go (k : ℕ) : next^[k] i ∈ T ∧ u x (next^[k] i) = u y (next^[k] i) := by
    induction k with
    | zero => exact ⟨hi,eq⟩
    | succ k ih =>
      rw [Function.iterate_succ_apply']
      exact ⟨step _ ih.1, arrow x hx y hy _ ih.1 ih.2⟩
  exact hn ▸ (go n).2

/-- Delete an even number of synchronized slots without changing
    the parity of any pair's intersection, including repeated tuples. -/
lemma drop (u : X → I → D) (A : Finset X) (S E : Finset I)
    (sub : E ⊆ S) (even : E.card % 2 = 0)
    (agree : ∀ x ∈ A, ∀ y ∈ A, ∀ i ∈ E, ∀ j ∈ E, u x i = u y i → u x j = u y j)
    (x : X) (hx : x ∈ A) (y : X) (hy : y ∈ A) :
    OddHit u (S \ E) x y ↔ OddHit u S x y := by
  let p := fun i => u x i = u y i
  have z : (E.filter p).card % 2 = 0 := by
    by_cases h : (E.filter p).Nonempty
    · obtain ⟨i,hi⟩ := h
      obtain ⟨he,eq⟩ := mem_filter.mp hi
      have eqf : E.filter p = E := filter_true_of_mem fun j hj => agree x hx y hy i he j hj eq
      rw [eqf,even]
    · simp [not_nonempty_iff_eq_empty.mp h]
  have decomp : (S.filter p).card = ((S \ E).filter p).card + (E.filter p).card := by
    conv => lhs; rw [← sdiff_union_of_subset sub,filter_union]
    apply card_union_of_disjoint
    exact disjoint_left.mpr fun _ hi hj =>
      (mem_sdiff.mp (mem_filter.mp hi).1).2 (mem_filter.mp hj).1
  change ((S \ E).filter p).card % 2 = 1 ↔ (S.filter p).card % 2 = 1
  rw [decomp,Nat.add_mod,z,add_zero,Nat.mod_mod]

/-- A cycle class covers at least a B^(-b) fraction, where b is its
    length. All but at most one of its slots can be erased. -/
theorem packing [Fintype D] (u : X → I → D) (m B : ℕ) (pos : 1 ≤ B)
    (shrink : ∀ (A : Finset X) (S : Finset I), Small u m A S →
      S.card % 2 = 1 → 1 < S.card → A.Nonempty →
      ∃ (Y : Finset X) (E : Finset I), Y ⊆ A ∧ E ⊆ S ∧ E.Nonempty ∧
        E.card % 2 = 0 ∧ A.card ≤ Y.card * B^(2*E.card) ∧
        ∀ x ∈ Y, ∀ y ∈ Y, ∀ i ∈ E, ∀ j ∈ E, u x i = u y i → u x j = u y j)
    (S : Finset I) (A : Finset X) (small : Small u m A S) (odd : S.card % 2 = 1) :
    A.card ≤ Fintype.card D * m * B^(2*(S.card-1)) := by
  induction S using Finset.strongInductionOn generalizing A with
  | _ S ih =>
    by_cases empty : ¬ A.Nonempty
    · simp [not_nonempty_iff_eq_empty.mp empty]
    by_cases base : S.card = 1
    · obtain ⟨i,eq⟩ := card_eq_one.mp base
      have bound (a : D) (_ha : a ∈ (univ : Finset D)) :
          (A.filter fun x => u x i = a).card ≤ m := by
        apply small _ (filter_subset _ _)
        intro x hx y hy
        have h := (mem_filter.mp hx).2.trans (mem_filter.mp hy).2.symm
        unfold OddHit
        rw [filter_true_of_mem fun j hj => by
          rw [show j = i from mem_singleton.mp (eq ▸ hj)]
          exact h,base]
      have h := sum_le_sum bound
      rw [← card_eq_sum_card_fiberwise (f := fun x => u x i) (by intro w _; simp : A.toSet.MapsTo
        (fun x => u x i) (univ : Finset D)), sum_const,smul_eq_mul,card_univ] at h
      simpa [base] using h
    obtain ⟨Y,E,ya,es,ne,even,pay,equ⟩ :=
      shrink A S small odd (by omega) (not_not.mp empty)
    have free : Small u m Y (S \ E) := by
      intro C cy hit
      exact small C (Subset.trans cy ya) (fun x hx y hy =>
        (drop u Y S E es even equ x (cy hx) y (cy hy)).mp (hit x hx y hy))
    have card := card_sdiff_add_card_eq_card es
    have recBound := ih (S \ E) (sdiff_ssubset es ne) Y free (by omega)
    apply pay.trans
    apply (Nat.mul_le_mul_right _ recBound).trans
    rw [mul_assoc, ← pow_add]
    exact Nat.mul_le_mul_left _ (pow_le_pow_right₀ pos (by omega))

#print axioms sync
#print axioms drop
#print axioms packing
end Common.Collapse
