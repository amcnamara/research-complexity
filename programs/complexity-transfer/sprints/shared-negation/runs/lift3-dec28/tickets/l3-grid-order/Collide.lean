import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Powerset

/-!
Rows are complete response functions, or any messages determining them.
The level rule is needed only on cells witnessing a fall.
-/
namespace GridOrder

theorem opposite_swaps {ι S : Type} [Fintype ι] [Fintype S]
    (row : Finset ι → S)
    (small : (Fintype.card ι + 1) * Fintype.card S < 2 ^ Fintype.card ι) :
    ∃ X Y : Finset ι, row X = row Y ∧
      (∃ a, a ∈ X ∧ a ∉ Y) ∧ (∃ b, b ∈ Y ∧ b ∉ X) := by
  classical
  let msg : Finset ι → Fin (Fintype.card ι + 1) × S :=
    fun X => (⟨X.card, Nat.lt_succ_of_le (Finset.card_le_univ X)⟩, row X)
  have clash : ¬Function.Injective msg := by
    intro h
    have bound := Fintype.card_le_of_injective msg h
    rw [Fintype.card_finset, Fintype.card_prod, Fintype.card_fin] at bound
    exact (Nat.not_le_of_gt small) bound
  unfold Function.Injective at clash
  push_neg at clash
  obtain ⟨X,Y,same,diff⟩ := clash
  have size : X.card = Y.card := congrArg (fun z => z.1.val) same
  refine ⟨X,Y,congrArg Prod.snd same,?_,?_⟩
  · by_contra! all
    exact diff (Finset.eq_of_subset_of_card_le (fun a ha => all a ha) size.ge)
  · by_contra! all
    exact diff.symm (Finset.eq_of_subset_of_card_le (fun a ha => all a ha) size.le)

/-- Every exact rank up to r has a positive representative and a negative
with the same side observation. Only the positive path must be nested. -/
theorem saturation {X A : Type} [Preorder X] [Preorder A]
    (pos neg : X → Prop) (rank : X → ℕ) (obs : X → A) (level : ℕ → A → ℕ)
    (w r : ℕ) (hw : 0 < w) (p n : ℕ → X)
    (grow : Monotone p) (mono : Monotone obs)
    (pairs : ∀ i ≤ r, pos (p i) ∧ neg (n i) ∧ rank (p i) = i ∧
      rank (n i) = i ∧ obs (p i) = obs (n i))
    (rule : ∀ x y, pos x → neg y → rank x / w < rank y / w → obs x ≤ obs y →
      level (rank x / w) (obs x) + 1 ≤ level (rank y / w) (obs y)) :
    ∃ y, neg y ∧ r / w ≤ level (rank y / w) (obs y) := by
  have step (j : ℕ) (hj : j ≤ r / w) : j ≤ level j (obs (p (j*w))) := by
    induction j with
    | zero => exact Nat.zero_le _
    | succ j ih =>
      have hy := (Nat.le_div_iff_mul_le hw).mp hj
      have hxy := Nat.mul_le_mul_right w (Nat.le_succ j)
      obtain ⟨px,_,rx,_,_⟩ := pairs _ (hxy.trans hy)
      obtain ⟨_,ny,_,ry,ey⟩ := pairs _ hy
      have f := rule _ _ px ny (by rw [rx,ry,Nat.mul_div_cancel _ hw,Nat.mul_div_cancel _ hw]
                                   exact Nat.lt_succ_self _)
        (by rw [← ey]; exact mono (grow hxy))
      rw [rx,ry,Nat.mul_div_cancel _ hw,Nat.mul_div_cancel _ hw,← ey] at f
      exact (Nat.succ_le_succ (ih ((Nat.le_succ j).trans hj))).trans f
  obtain ⟨_,ny,_,ry,ey⟩ := pairs _ (Nat.div_mul_le_self r w)
  refine ⟨_,ny,?_⟩
  rw [ry,Nat.mul_div_cancel _ hw,← ey]
  exact step _ le_rfl

#print axioms opposite_swaps
#print axioms saturation
end GridOrder
