import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Tactic

/-! Compatibility of (34) from two local identities. The value at
an omitted index is the common pair of merges divided by the size.
The second identity is the local forgetting conclusion in a rank gap. -/

namespace MarkChoice
open Finset

variable {I : Type*} [Fintype I] [DecidableEq I]
variable {k : ℕ} {a : I → ℕ} {X Y : Finset I} {j : I}
variable {D : Finset I → ℝ} {target : I → ℝ}

def cost (a : I → ℕ) (X : Finset I) : ℕ := ∑ j ∈ univ \ X, a j

structure Eligible (k : ℕ) (a : I → ℕ) (X : Finset I) : Prop where
  missing : ∃ j, j ∉ X
  level : X.card < k
  fit : cost a X ≤ 2^(k-X.card)

structure Local (k : ℕ) (a : I → ℕ) (D : Finset I → ℝ) (target : I → ℝ) : Prop where
  omitted : ∀ X, Eligible k a X → ∀ j, j ∉ X → D X = target j
  forget : ∀ X, Eligible k a X → ∀ j ∈ X,
    cost a X + a j ≤ 2^(k-X.card+1) → D X = D (X.erase j)

theorem eraseChoice (hx : Eligible k a X) (hj : j ∈ X)
    (small : a j ≤ 2^(k-X.card)) :
    Eligible k a (X.erase j) ∧ cost a X + a j ≤ 2^(k-X.card+1) := by
  have h : cost a X + a j ≤ 2^(k-X.card+1) := by
    rw [pow_succ]
    exact (add_le_add hx.fit small).trans (by omega)
  refine ⟨⟨⟨j, by simp⟩, lt_of_le_of_lt (card_erase_le ..) hx.level, ?_⟩, h⟩
  have he : univ \ X.erase j = insert j (univ \ X) := by
    ext v
    by_cases e : v = j <;> simp [e]
  have hp := card_pos.mpr (show X.Nonempty from ⟨j, hj⟩)
  have hk := hx.level
  have hm : k - (X.erase j).card = k-X.card+1 := by
    rw [card_erase_of_mem hj]
    omega
  unfold cost at *
  rw [he, sum_insert (by simp [hj]), hm, add_comm]
  exact h

theorem matchAt (rule : Local k a D target) (hx : Eligible k a X)
    (small : a j ≤ 2^(k-X.card)) : D X = target j := by
  by_cases hj : j ∈ X
  · obtain ⟨hz, hc⟩ := eraseChoice hx hj small
    exact (rule.forget X hx j hj hc).trans
      (rule.omitted _ hz j (by simp))
  exact rule.omitted _ hx j hj

theorem ordered (rule : Local k a D target) (hx : Eligible k a X)
    (hy : Eligible k a Y) (hle : X.card ≤ Y.card) : D X = D Y := by
  obtain ⟨t, ht⟩ := hy.missing
  have small : a t ≤ 2^(k-X.card) := by
    calc
      _ ≤ cost a Y := single_le_sum (f := a) (fun _ _ => Nat.zero_le _)
        (show t ∈ univ \ Y by simp [ht])
      _ ≤ 2^(k-Y.card) := hy.fit
      _ ≤ _ := Nat.pow_le_pow_right (by decide) (Nat.sub_le_sub_left hle _)
  exact (matchAt rule hx small).trans (rule.omitted _ hy t ht).symm

theorem agree (rule : Local k a D target) (hx : Eligible k a X)
    (hy : Eligible k a Y) : D X = D Y := by
  rcases le_total X.card Y.card with h | h
  · exact ordered rule hx hy h
  · exact (ordered rule hy hx h).symm

theorem unit (rule : Local k a D target) (hx : Eligible k a X)
    (hj : a j = 1) : D X = target j := by
  apply matchAt rule hx
  rw [hj]
  exact Nat.one_le_pow _ _ (by decide)

theorem omitOne (hi : Fintype.card I ≤ k) (hj : a j ≤ 2^(k-Fintype.card I+1)) :
    Eligible k a (univ.erase j) := by
  have hp := Fintype.card_pos_iff.mpr (show Nonempty I from ⟨j⟩)
  have hs : (univ.erase j).card = Fintype.card I - 1 := by
    rw [card_erase_of_mem (mem_univ j), card_univ]
  have he : univ \ univ.erase j = {j} := by ext v; simp
  refine ⟨⟨j, by simp⟩, by omega, ?_⟩
  unfold cost
  rw [he, sum_singleton, show k - (univ.erase j).card = k-Fintype.card I+1 by omega]
  exact hj

theorem exactWidth (rule : Local k a D target) (hx : Eligible k a X)
    (hi : Fintype.card I ≤ k) (hj : a j ≤ 2^(k-Fintype.card I+1)) :
    D X = target j := by
  obtain ⟨t, ht⟩ := hx.missing
  have hs : X.card < Fintype.card I := by
    rw [← card_univ]
    exact card_lt_card (ssubset_iff_of_subset (subset_univ X) |>.mpr
      ⟨t, mem_univ _, ht⟩)
  exact matchAt rule hx (hj.trans (Nat.pow_le_pow_right (by decide) (by omega)))

#print axioms eraseChoice
#print axioms matchAt
#print axioms ordered
#print axioms agree
#print axioms unit
#print axioms omitOne
#print axioms exactWidth

end MarkChoice
