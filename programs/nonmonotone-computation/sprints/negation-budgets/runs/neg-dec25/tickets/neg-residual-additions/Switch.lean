import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Perm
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

end AddedCells
