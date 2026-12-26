import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Perm
import Mathlib.Data.Fintype.CardEmbedding
import Mathlib.Data.Finset.Powerset
import Mathlib.Logic.Equiv.Basic
import Mathlib.Data.Finset.Sigma

/- Dense-board switching with an arbitrary prescription on a set of rows.
   The claims are cross-multiplied, so they cover infeasible pins as well. -/
namespace AddedCells

open Finset
open Equiv (Perm)
variable {α : Type} [DecidableEq α] [Fintype α]

def col (X : α → Finset α) (j : α) := univ.filter fun h => j ∈ X h

def dense (X : α → Finset α) : Prop :=
  (∀ i, 3 * Fintype.card α ≤ 4 * (X i).card) ∧
  (∀ j, 3 * Fintype.card α ≤ 4 * (col X j).card)

def fillings (X : α → Finset α) (f : α → α) (K : Finset α) :=
  univ.filter fun ρ : Perm α => (∀ i, ρ i ∈ X i) ∧ (∀ i ∈ K, ρ i = f i)

def ways (X : α → Finset α) (K : Finset α) (i j : α) (ρ : Perm α) :=
  ((X i).map ρ.symm.toEmbedding ∩ col X j) \ K

variable {X : α → Finset α} {K : Finset α}

theorem many (hd : dense X) (hk : 4 * K.card ≤ Fintype.card α)
    (i j : α) (ρ : Perm α) :
    Fintype.card α ≤ 4 * (ways X K i j ρ).card := by
  let U := (X i).map ρ.symm.toEmbedding
  let V := col X j
  have hU : 3 * Fintype.card α ≤ 4 * U.card := by
    rw [show U.card = (X i).card from card_map _]
    exact hd.1 i
  have hV : 3 * Fintype.card α ≤ 4 * V.card := hd.2 j
  have h₁ := card_union_add_card_inter U V
  have h₂ := card_le_univ (U ∪ V)
  have h₃ := le_card_sdiff K (U ∩ V)
  change Fintype.card α ≤ 4 * ((U ∩ V) \ K).card
  omega

def flipRows (i h : α) (ρ : Perm α) := (Equiv.swap i h).trans ρ

omit [Fintype α] in
theorem restore (i h j : α) (ρ : Perm α) (eq : ρ i = j) :
    let τ := flipRows i h ρ
    τ.symm j = h ∧ flipRows i (τ.symm j) τ = ρ := by
  intro τ
  have back : τ.symm j = h := by
    apply τ.injective
    rw [Equiv.apply_symm_apply]
    simp [τ, flipRows, eq]
  refine ⟨back, ?_⟩
  rw [back]
  unfold τ flipRows
  rw [← Equiv.trans_assoc, Equiv.swap_swap]
  rfl

theorem one (hd : dense X) (hk : 4 * K.card ≤ Fintype.card α)
    (f : α → α) (i : α) (free : i ∉ K) :
    (fillings X f (insert i K)).card * Fintype.card α ≤
      (fillings X f K).card * 4 := by
  let pinned := fillings X f (insert i K)
  let legal := fillings X f K
  let choices := ways X K i (f i)
  let dst (x : Σ _ : Perm α, α) := flipRows i x.2 x.1
  have he {ρ : Perm α} (hρ : ρ ∈ pinned) : ρ i = f i :=
    (mem_filter.mp hρ).2.2 i (mem_insert_self i K)
  have cost : (pinned.sigma choices).card ≤ legal.card := by
    apply card_le_card_of_injOn dst
    · rintro ⟨ρ,h⟩ hr
      rcases mem_sigma.mp hr with ⟨hρ, hw⟩
      have eq := he hρ
      rcases mem_filter.mp hρ with ⟨_, hX, hf⟩
      rcases mem_sdiff.mp hw with ⟨hi, hn⟩
      rcases mem_inter.mp hi with ⟨hu,hv⟩
      obtain ⟨c,hc,hch⟩ := mem_map.mp hu
      have him : ρ h ∈ X i := by
        change ρ.symm c = h at hch
        rwa [← hch, Equiv.apply_symm_apply]
      have hj : f i ∈ X h := (mem_filter.mp hv).2
      refine mem_filter.mpr ⟨mem_univ _, ?_, ?_⟩
      · intro r
        change ρ (Equiv.swap i h r) ∈ X r
        by_cases ri : r = i
        · simpa only [ri, Equiv.swap_apply_left] using him
        by_cases rh : r = h
        · simpa only [rh, Equiv.swap_apply_right, eq] using hj
        rw [Equiv.swap_apply_of_ne_of_ne ri rh]
        exact hX r
      · intro r hrK
        have ri : r ≠ i := fun e => free (e ▸ hrK)
        have rh : r ≠ h := fun e => hn (e ▸ hrK)
        change ρ (Equiv.swap i h r) = f r
        rw [Equiv.swap_apply_of_ne_of_ne ri rh]
        exact hf r (mem_insert_of_mem hrK)
    · let inv (τ : Perm α) : Σ _ : Perm α, α :=
        ⟨flipRows i (τ.symm (f i)) τ, τ.symm (f i)⟩
      have left : ∀ x ∈ pinned.sigma choices, inv (dst x) = x := by
        rintro ⟨ρ,h⟩ hr
        obtain ⟨a,b⟩ := restore i h (f i) ρ (he (mem_sigma.mp hr).1)
        rw [a] at b
        simp only [inv, dst, a, b]
      intro x hx y hy e
      exact (left x hx).symm.trans ((congrArg inv e).trans (left y hy))
  rw [card_sigma] at cost
  calc
    _ = ∑ _ρ ∈ pinned, Fintype.card α := by simp [pinned]
    _ ≤ ∑ ρ ∈ pinned, 4 * (choices ρ).card :=
      sum_le_sum (fun ρ _ => many hd hk i (f i) ρ)
    _ = 4 * ∑ ρ ∈ pinned, (choices ρ).card := (mul_sum ..).symm
    _ ≤ 4 * legal.card := Nat.mul_le_mul_left 4 cost
    _ = _ := Nat.mul_comm ..

/-- A specified map on m ≤ n/4 rows has probability at most (4/n)^m. -/
theorem prescribed (hd : dense X) (hk : 4 * K.card ≤ Fintype.card α) (f : α → α) :
    (fillings X f K).card * (Fintype.card α) ^ K.card ≤
      (fillings X f ∅).card * 4 ^ K.card := by
  induction K using Finset.induction_on with
  | empty => simp
  | @insert i S free ih =>
    rw [card_insert_of_not_mem free] at hk ⊢
    have hs : 4 * S.card ≤ Fintype.card α := by omega
    rw [pow_succ', pow_succ, ← Nat.mul_assoc, ← Nat.mul_assoc]
    exact (Nat.mul_le_mul_right _ (one hd hs f i free)).trans
      (by rw [Nat.mul_right_comm]; exact Nat.mul_le_mul_right 4 (ih hs))

#print axioms prescribed


/- Count events that some permutation can differ in m rows by using
   cells from a fixed common pool A. No independence of its choice is needed. -/

private theorem union_scaled {β γ : Type} [DecidableEq γ] (S : Finset β)
    (F : β → Finset γ) (d b : ℕ) (h : ∀ z ∈ S, (F z).card * d ≤ b) :
    (S.biUnion F).card * d ≤ S.card * b := by
  calc
    _ ≤ (∑ z ∈ S, (F z).card) * d := Nat.mul_le_mul_right _ card_biUnion_le
    _ = ∑ z ∈ S, (F z).card * d := sum_mul ..
    _ ≤ ∑ _z ∈ S, b := sum_le_sum h
    _ = S.card * b := by simp

def allPerms (X : α → Finset α) := fillings X id ∅

def pin (I J : Finset α) (f : ↥I ↪ ↥J) (i : α) :=
  if h : i ∈ I then (f ⟨i,h⟩).val else i

noncomputable def via (X : α → Finset α) (m : ℕ) (I J : Finset α) :=
  if I.card = m ∧ J.card = m then
    univ.biUnion (fun f : ↥I ↪ ↥J => fillings X (pin I J f) I)
  else ∅

noncomputable def covers (X : α → Finset α) (m : ℕ) (S : Finset (α × α)) :=
  via X m (S.image Prod.fst) (S.image Prod.snd)

variable {m : ℕ}

theorem cover_bound (hd : dense X) (hm : 4*m ≤ Fintype.card α)
    (S : Finset (α × α)) :
    (covers X m S).card * (Fintype.card α)^m ≤
      m.factorial * ((allPerms X).card * 4^m) := by
  let I := S.image Prod.fst
  let J := S.image Prod.snd
  by_cases h : I.card = m ∧ J.card = m
  · have c : (univ : Finset (↥I ↪ ↥J)).card = m.factorial := by
      rw [card_univ, Fintype.card_embedding_eq, Fintype.card_coe, Fintype.card_coe,
        h.1, h.2, Nat.descFactorial_self]
    change (if I.card = m ∧ J.card = m then
      univ.biUnion (fun f : ↥I ↪ ↥J => fillings X (pin I J f) I) else ∅).card * _ ≤ _
    rw [if_pos h, ← c]
    apply union_scaled
    intro f _
    have t := prescribed (K := I) hd (by rw [h.1]; exact hm) (pin I J f)
    rw [h.1] at t
    simpa [fillings, allPerms] using t
  · change (via X m I J).card * _ ≤ _
    rw [via, if_neg h]
    simp

def diff (ρ σ : Perm α) := univ.filter fun i => σ i ≠ ρ i

theorem appears {ρ σ : Perm α} (hρ : ρ ∈ allPerms X)
    (h : (diff ρ σ).card = m) :
    ρ ∈ covers X m ((diff ρ σ).image fun i => (i, σ i)) := by
  let I := diff ρ σ
  let J := I.image σ
  have hj : J.card = m := (card_image_of_injective I σ.injective).trans h
  have inJ (i : α) (hi : i ∈ I) : ρ i ∈ J := by
    refine mem_image.mpr ⟨σ.symm (ρ i), ?_, Equiv.apply_symm_apply ..⟩
    refine mem_filter.mpr ⟨mem_univ _, ?_⟩
    intro e
    rw [Equiv.apply_symm_apply] at e
    have eq := ρ.injective e
    exact (mem_filter.mp hi).2 ((congrArg σ eq).trans (Equiv.apply_symm_apply ..))
  let f : ↥I ↪ ↥J :=
    ⟨fun i => ⟨ρ i.val, inJ _ i.property⟩, fun _ _ e =>
      Subtype.ext (ρ.injective (congrArg Subtype.val e))⟩
  have fst : ((diff ρ σ).image fun i => (i, σ i)).image Prod.fst = I := by
    simp [I, image_image, Function.comp_def]
  have snd : ((diff ρ σ).image fun i => (i, σ i)).image Prod.snd = J := by
    simp [J, I, image_image, Function.comp_def]
  rw [covers, fst, snd, via, if_pos (show I.card = m ∧ J.card = m from ⟨h,hj⟩)]
  refine mem_biUnion.mpr ⟨f, mem_univ _, mem_filter.mpr
    ⟨mem_univ _, (mem_filter.mp hρ).2.1, ?_⟩⟩
  intro i hi
  simp [pin, hi, f]

/-- The required conditional union bound for a fixed good board and
    common pool A. B may pick a different witnessing matching at each ρ.
    A need not be disjoint from X. -/
theorem change_bound (hd : dense X) (hm : 4*m ≤ Fintype.card α)
    (A : Finset (α × α)) (B : Finset (Perm α))
    (legal : B ⊆ allPerms X)
    (witness : ∀ ρ ∈ B, ∃ σ : Perm α, (diff ρ σ).card = m ∧
      ∀ i ∈ diff ρ σ, (i, σ i) ∈ A) :
    B.card * (Fintype.card α)^m ≤
      A.card.choose m * (m.factorial * ((allPerms X).card * 4^m)) := by
  have sub : B ⊆ (A.powersetCard m).biUnion (covers X m) := by
    intro ρ hρ
    obtain ⟨σ,h,ha⟩ := witness ρ hρ
    refine mem_biUnion.mpr ⟨_, mem_powersetCard.mpr ⟨?_,?_⟩, appears (legal hρ) h⟩
    · exact image_subset_iff.mpr ha
    · rw [card_image_of_injective, h]
      intro i j eq
      exact congrArg Prod.fst eq
  rw [← card_powersetCard]
  apply (Nat.mul_le_mul_right _ (card_le_card sub)).trans
  exact union_scaled _ _ _ _ (fun S _ => cover_bound hd hm S)

#print axioms change_bound

end AddedCells
