import Mathlib.Data.Finset.Card
import Mathlib.Data.Nat.Basic
import Mathlib.Data.Finset.Filter

/-! A short teaching set for one accepted table, followed by a projection.
No procedure for finding the accepted table is assumed. -/
namespace SparseTransfer
open Finset
variable {A I : Type}

def UniqueOn (Y : Finset (A → Bool)) (y : A → Bool) (S : Finset A) :=
  ∀ z ∈ Y, (∀ a ∈ S, z a = y a) → z = y

theorem isolate (h : ℕ) (Y : Finset (A → Bool)) (non : Y.Nonempty)
    (size : Y.card < 2^(h+1)) :
    ∃ y ∈ Y, ∃ S : Finset A, S.card ≤ h ∧ UniqueOn Y y S := by
  classical
  induction h generalizing Y with
  | zero =>
    obtain ⟨y, hy⟩ := non
    refine ⟨y, hy, ∅, by simp, fun z hz _ => ?_⟩
    by_contra ne
    have := one_lt_card.mpr ⟨z, hz, y, hy, ne⟩
    omega
  | succ h ih =>
    obtain ⟨u, hu⟩ := non
    by_cases same : ∀ v ∈ Y, v = u
    · exact ⟨u, hu, ∅, by simp, fun z hz _ => same z hz⟩
    push_neg at same
    obtain ⟨v, hv, ne⟩ := same
    obtain ⟨a, diff⟩ := Function.ne_iff.mp ne
    let P := fun z : A → Bool => z a = u a
    have split := filter_card_add_filter_neg_card_eq_card (s := Y) P
    have step (Q : (A → Bool) → Prop) [DecidablePred Q]
        (localQ : ∀ x y, x a = y a → Q y → Q x)
        (live : (Y.filter Q).Nonempty) (short : (Y.filter Q).card < 2^(h+1)) :
        ∃ y ∈ Y, ∃ S : Finset A, S.card ≤ h+1 ∧ UniqueOn Y y S := by
      obtain ⟨y, hy, S, hs, iso⟩ := ih _ live short
      obtain ⟨mem, good⟩ := mem_filter.mp hy
      refine ⟨y, mem, insert a S, (card_insert_le _ _).trans (Nat.succ_le_succ hs), ?_⟩
      intro z hz agree
      exact iso z (mem_filter.mpr ⟨hz, localQ z y (agree a (mem_insert_self _ _)) good⟩)
        (fun b hb => agree b (mem_insert_of_mem hb))
    rw [Nat.pow_succ _ (h+1)] at size
    by_cases small : (Y.filter P).card < 2^(h+1)
    · exact step P (fun _ _ e f => e.trans f) ⟨u, mem_filter.mpr ⟨hu, rfl⟩⟩ small
    · exact step (fun z => ¬P z) (fun _ _ e f g => f (e.symm.trans g))
        ⟨v, mem_filter.mpr ⟨hv, diff⟩⟩ (by omega)

/-- Each flag is placed in its own free coordinate. Fixed coordinates
agree with y, and a located bit differs precisely on its flag. -/
theorem projection (Y : Finset (A → Bool)) (y z : A → Bool) (S : Finset A)
    (hy : y ∈ Y) (iso : UniqueOn Y y S) (loc : I ↪ A) (flags : I → Bool)
    (free : ∀ i, loc i ∉ S)
    (bit : ∀ i, z (loc i) = y (loc i) ↔ flags i = false)
    (fixed : ∀ a, (∀ i, loc i ≠ a) → z a = y a) :
    z ∈ Y ↔ ∀ i, flags i = false := by
  classical
  constructor
  · intro hz i
    have eq : z = y := iso z hz fun a ha => fixed a fun j e => free j (e.symm ▸ ha)
    exact (bit i).mp (congrFun eq _)
  · intro zero
    suffices z = y by rwa [this]
    funext a
    by_cases hit : ∃ i, loc i = a
    · obtain ⟨i, rfl⟩ := hit
      exact (bit i).mpr (zero i)
    · exact fixed a fun i h => hit ⟨i, h⟩

end SparseTransfer
#print axioms SparseTransfer.isolate
#print axioms SparseTransfer.projection
