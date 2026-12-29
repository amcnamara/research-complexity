import Mathlib.Data.Finset.Card

/- A promise can be partial. Cross-conflict means that opposite
certificates actually disagree on a common address. -/
namespace CrossConflict
open Finset

variable {X I V : Type} [DecidableEq I]

/-- A deterministic tree on rows. The total number of row queries on a
path counts all reads in every batch, even repetitions. -/
inductive Reads (row : X → I → V) (out : X → Bool) : (X → Prop) → ℕ → Prop
  | leaf {P n} (c : Bool) (correct : ∀ x, P x → out x = c) :
      Reads row out P n
  | batch {P n d} (Q : Finset I) (cost : Q.card + d ≤ n)
      (rest : ∀ t : {i // i ∈ Q} → V,
        Reads row out (fun x => P x ∧ ∀ i, ∀ h : i ∈ Q, row x i = t ⟨i,h⟩) d) :
      Reads row out P n

def Cross (row : X → I → V) (out : X → Bool) (P : X → Prop)
    (S : X → Finset I) : Prop :=
  ∀ x y, P x → P y → out x = false → out y = true →
    ∃ i, i ∈ S x ∧ i ∈ S y ∧ row x i ≠ row y i

theorem product (row : X → I → V) (out : X → Bool)
    (a b : ℕ) (P : X → Prop) (S : X → Finset I)
    (small0 : ∀ x, P x → out x = false → (S x).card ≤ a)
    (small1 : ∀ x, P x → out x = true → (S x).card ≤ b)
    (cross : Cross row out P S) :
    Reads row out P (a*b) := by
  classical
  induction b generalizing P S with
  | zero =>
    by_cases neg : ∃ x, P x ∧ out x = false
    · obtain ⟨x,hx,vx⟩ := neg
      refine Reads.leaf false ?_
      intro y hy
      cases vy : out y with
      | false => rfl
      | true =>
        obtain ⟨i,_,hi,_⟩ := cross x y hx hy vx vy
        have := card_pos.mpr ⟨i,hi⟩
        have := small1 y hy vy
        omega
    · apply Reads.leaf true
      intro x hx
      cases e : out x
      · exact False.elim (neg ⟨x,hx,e⟩)
      · rfl
  | succ b ih =>
    by_cases neg : ∃ x, P x ∧ out x = false
    · obtain ⟨z,hz,vz⟩ := neg
      refine Reads.batch (S z) (d := a*b) ?_ ?_
      · have := small0 z hz vz
        rw [Nat.mul_succ]
        omega
      intro t
      refine ih _ (fun x => S x \ S z) ?_ ?_ ?_
      · intro x hx vx
        exact le_trans (card_le_card sdiff_subset) (small0 x hx.1 vx)
      · intro y hy vy
        obtain ⟨i,hz',hy',_⟩ := cross z y hz hy.1 vz vy
        have strict : S y \ S z ⊂ S y := by
          refine ⟨sdiff_subset, ?_⟩
          intro rev
          exact (mem_sdiff.mp (rev hy')).2 hz'
        exact Nat.lt_succ_iff.mp (lt_of_lt_of_le (card_lt_card strict) (small1 y hy.1 vy))
      · intro x y hx hy vx vy
        obtain ⟨i,ix,iy,bad⟩ := cross x y hx.1 hy.1 vx vy
        have fresh : i ∉ S z := by
          intro old
          exact bad ((hx.2 i old).trans (hy.2 i old).symm)
        exact ⟨i,mem_sdiff.mpr ⟨ix,fresh⟩,mem_sdiff.mpr ⟨iy,fresh⟩,bad⟩
    · apply Reads.leaf true
      intro x hx
      cases e : out x
      · exact False.elim (neg ⟨x,hx,e⟩)
      · rfl

/-- Combine all pins on two compatible paths in one table. -/
theorem paste (x y : I → V) (A B : Finset I)
    (compat : ∀ i ∈ A, i ∈ B → x i = y i) :
    ∃ z : I → V, (∀ i ∈ A, z i = x i) ∧ (∀ i ∈ B, z i = y i) := by
  refine ⟨fun i => if i ∈ A then x i else y i, ?_, ?_⟩
  · intro i hi
    exact if_pos hi
  · intro i hi
    by_cases ha : i ∈ A
    · exact (if_pos ha).trans (compat i ha hi)
    · exact if_neg ha

#print axioms product
#print axioms paste
end CrossConflict

namespace CrossConflict
open Finset
variable {I V Z : Type} [DecidableEq I] [DecidableEq Z]

theorem spare (pool A B : Finset Z) (m n : ℕ)
    (a : A.card ≤ m) (b : B.card ≤ n) (size : m+n < pool.card) :
    ∃ j ∈ pool, j ∉ A ∧ j ∉ B := by
  have h := card_union_le A B
  obtain ⟨j,hj,out⟩ := exists_mem_not_mem_of_card_lt_card
      (show (A ∪ B).card < pool.card by omega)
  exact ⟨j,hj,fun ha => out (mem_union_left _ ha),fun hb => out (mem_union_right _ hb)⟩

/-- On unmarked promised tables choose one certified default d and,
if the decision differs, a positive path for the NP event. The marked
answers must agree with the override for every table. -/
theorem forcedTree (P : (I → V) → Prop) (out d : (I → V) → Bool)
    (pool : Finset Z) (w : Bool → ℕ) (q : ℕ)
    (room : ∀ c, w c + q < pool.card) (both : w false + w true < pool.card)
    (rows : (I → V) → Finset I) (marks flips : (I → V) → Finset Z)
    (rsize : ∀ x, P x → (rows x).card ≤ w (d x))
    (msize : ∀ x, P x → (marks x).card ≤ w (d x))
    (fsize : ∀ x, P x → (flips x).card ≤ q)
    (cert : (I → V) → Bool → Z → Bool → Prop)
    (hit : (I → V) → Bool → Z → Prop)
    (valid : ∀ y z j, j ∈ pool → ∃ b, (∀ c, cert y z j c → c = b) ∧
      (hit y z j ↔ z ≠ b))
    (copy : ∀ x, P x → ∀ y, (∀ i ∈ rows x, y i = x i) →
      ∀ z j, j ∉ marks x → cert y z j (d x))
    (keep : ∀ x, P x → out x ≠ d x → ∀ z j, j ∉ flips x → hit x z j) :
    Reads (fun x => x) out P (w false * w true) := by
  classical
  have forced (x) (px : P x) : d x = out x := by
    by_contra ne
    obtain ⟨j,hj,a,b⟩ := spare pool (marks x) (flips x) _ _
        (msize x px) (fsize x px) (room (d x))
    obtain ⟨t,unique,h⟩ := valid x (d x) j hj
    exact (h.mp (keep x px (Ne.symm ne) _ j b))
      (unique _ (copy x px x (fun _ _ => rfl) _ j a))
  refine product _ out _ _ P rows ?_ ?_ ?_
  · intro x px hx
    simpa [forced x px,hx] using rsize x px
  · intro y py hy
    simpa [forced y py,hy] using rsize y py
  intro x y px py hx hy
  have dx := (forced x px).trans hx
  have dy := (forced y py).trans hy
  by_contra no
  have eq : ∀ i ∈ rows x, i ∈ rows y → x i = y i := by
    intro i ix iy
    by_contra h
    exact no ⟨i,ix,iy,h⟩
  obtain ⟨u,ux,uy⟩ := paste x y _ _ eq
  obtain ⟨j,hj,a,b⟩ := spare pool (marks x) (marks y) _ _
    (msize x px) (msize y py) (by rw [dx,dy]; exact both)
  obtain ⟨t,unique,_⟩ := valid u false j hj
  have xt := unique _ (copy x px u ux _ j a)
  have yt := unique _ (copy y py u uy _ j b)
  exact Bool.false_ne_true (dx.symm.trans (xt.trans (yt.symm.trans dy)))

#print axioms spare
#print axioms forcedTree
end CrossConflict
