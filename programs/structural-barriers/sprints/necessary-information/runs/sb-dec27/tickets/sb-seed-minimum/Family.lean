import Routing
import Sizes

/-! The actual fields, ordered slots up to relabeling, and the uniform
pointwise error bound with both denominators cleared. -/
namespace Minimum
open Finset RareTransition
open scoped Classical
noncomputable section

def Attains (U K L : Type) [Field K] [Field L] [Fintype U] [Fintype K] [Fintype L]
    (n t M p g : ℕ) : Prop :=
  Fintype.card (Point U K L) = n ∧
  ∃ (A : Grid U K L) (S : Finset (Seed K L)), S.card = M ∧
    (∀ s ∈ S, (A.groups s).card = p ∧
      (∀ H ∈ A.groups s, H.card = g) ∧
      ∀ H ∈ A.groups s, ∀ I ∈ A.groups s, H ≠ I → Disjoint H I) ∧
    ∀ R : Seed K L → Critical.Routing (Point U K L),
      (∀ s ∈ S, (R s).groups = A.groups s) →
      ∀ (x i : Word (Point U K L)) (V : Word (Point U K L) → Bool),
        (Grid.errors S R x i V).card * n^2 ≤ S.card * t^2

theorem build {t r q p g n G P Q M : ℕ} (sizes : Sizes t r q p g n G P Q M)
    (U K L : Type) [Field K] [Field L] [Fintype U] [Fintype K] [Fintype L]
    (cu : Fintype.card U = G) (ck : Fintype.card K = P) (cl : Fintype.card L = Q) :
    Attains U K L n t M p g := by
  have pos : Fintype.card (Point U K L) = n := by
    unfold Point
    rw [Fintype.card_prod,Fintype.card_prod,cu,ck,cl]
    exact sizes.positions
  obtain ⟨row⟩ : Nonempty (U ↪ K) := Function.Embedding.nonempty_of_card_le
    (by rw [cu,ck]; exact sizes.row_labels)
  obtain ⟨slot⟩ : Nonempty (U × K ↪ L) := Function.Embedding.nonempty_of_card_le
    (by rw [Fintype.card_prod,cu,ck,cl]; exact sizes.slots)
  obtain ⟨lead⟩ : Nonempty (K ↪ L) := Function.Embedding.nonempty_of_card_le
    (by rw [ck,cl]; exact sizes.lead)
  obtain ⟨X,_,hx⟩ := exists_subset_card_eq
    (show g ≤ (univ : Finset U).card by rw [card_univ,cu]; exact sizes.rows)
  obtain ⟨J,_,hj⟩ := exists_subset_card_eq
    (show p ≤ (univ : Finset K).card by rw [card_univ,ck]; exact sizes.lines)
  obtain ⟨S,_,hs⟩ := exists_subset_card_eq (show M ≤ (univ : Finset (Seed K L)).card by
    unfold Seed
    rw [card_univ,Fintype.card_prod,Fintype.card_prod,ck,cl]
    exact sizes.supply)
  let A : Grid U K L := ⟨row,slot,lead,X,J⟩
  refine ⟨pos,A,S,hs,?_,?_⟩
  · intro s _
    have h : A.rows.Nonempty := card_pos.mp (sizes.row_pos.trans_eq hx.symm)
    refine ⟨(A.count s h).trans hj,?_,?_⟩
    · intro H hH
      obtain ⟨j,_,rfl⟩ := mem_image.mp hH
      exact (A.height s j).trans hx
    intro H hH I hI ne
    obtain ⟨j,_,rfl⟩ := mem_image.mp hH
    obtain ⟨k,_,rfl⟩ := mem_image.mp hI
    exact A.separate s fun e => ne (congrArg (A.group s) e)
  intro R layout x i V
  have bad := Nat.mul_le_mul_right (n^2) (A.at_most_one S R layout x i V)
  rw [one_mul] at bad
  rw [hs]
  exact bad.trans sizes.covers

local instance (k : ℕ) : Fintype (GaloisField 2 k) := Fintype.ofFinite _

theorem family (t : ℕ) (large : 12 ≤ t.log2) :
    let r := t.log2
    let q := r/6
    let n := 2^(4*t)
    Attains (Fin (2^(r/2))) (GaloisField 2 r) (GaloisField 2 (4*t-r-r/2))
      n t ((n^2-1)/t^2+1) ((t-1)/q+1) (q*(q*2^q)) := by
  intro r q n
  have hr : 12 ≤ r := large
  have rt : r ≤ t := by unfold r; rw [Nat.log2_eq_log_two]; exact Nat.log_le_self 2 _
  refine build (assigned t large) _ _ _ (Fintype.card_fin _) ?_ ?_
  · rw [← Nat.card_eq_fintype_card]
    exact GaloisField.card _ _ (by omega)
  rw [← Nat.card_eq_fintype_card]
  exact GaloisField.card _ _ (by omega)

#print axioms build
#print axioms family
end
end Minimum
