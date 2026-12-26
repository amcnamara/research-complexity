import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators

/- A record chooses a partition of the variables. Its parts have fixed
representatives. No independence of the partition and the colors is assumed. -/
namespace RankRecord

open Finset

variable {M K : ℕ}
abbrev Word (M K : ℕ) := Fin M → Fin K

def fixed (f : Fin M → Fin M) : Finset (Fin M) := univ.filter (fun i => f i = i)

theorem nontrivial (f : Fin M → Fin M) (touch : Finset (Fin M))
    (mate : ∀ i ∈ touch, ∃ j, j ≠ i ∧ f j = f i) :
    touch.card + 2 * (fixed f).card ≤ 2 * M := by
  let rem := univ \ fixed f
  have incl : touch ⊆ rem ∪ rem.image f := by
    intro i hi
    by_cases he : f i = i
    · obtain ⟨j, ne, e⟩ := mate i hi
      have hj : f j ≠ j := by rw [e, he]; exact Ne.symm ne
      apply mem_union_right
      exact mem_image.mpr ⟨j, by simp [rem, fixed, hj], e.trans he⟩
    · exact mem_union_left _ (by simp [rem, fixed, he])
  have h := (card_le_card incl).trans (card_union_le _ _)
  have hm : (rem.image f).card ≤ rem.card := card_image_le
  have hs : rem.card + (fixed f).card = M := by
    simpa using card_sdiff_add_card_eq_card (subset_univ (fixed f))
  omega

variable {R : Type} [Fintype R] [DecidableEq R]

def fiber (code : Word M K → R) (r : R) := univ.filter (fun x => code x = r)

omit [Fintype R] in
theorem fiberCount (code : Word M K → R) (r : R) (f : Fin M → Fin M)
    (root : ∀ i, f (f i) = f i)
    (equal : ∀ x, code x = r → ∀ i, x i = x (f i)) :
    (fiber code r).card ≤ K ^ (fixed f).card := by
  let save : ↥(fiber code r) → (↥(fixed f) → Fin K) := fun x i => x.val i.val
  have inj : Function.Injective save := by
    intro x y e
    apply Subtype.ext
    funext i
    have hx := equal x.val (mem_filter.mp x.property).2 i
    have hy := equal y.val (mem_filter.mp y.property).2 i
    exact hx.trans ((congrFun e ⟨f i, by simp [fixed, root]⟩).trans hy.symm)
  simpa [Fintype.card_fun] using Fintype.card_le_of_injective save inj

/-- Fewer than K^(ceil(M/4)) records leave some coloring with a strict
majority of untouched sites. Specialize to the comparison and forest bits. -/
theorem isolated (code : Word M K → R) (f : R → Fin M → Fin M)
    (touch : R → Finset (Fin M))
    (mate : ∀ r i, i ∈ touch r → ∃ j, j ≠ i ∧ f r j = f r i)
    (root : ∀ r i, f r (f r i) = f r i)
    (equal : ∀ (x : Word M K) i, x i = x (f (code x) i))
    (pos : 0 < K) (small : Fintype.card R < K ^ ((M + 3) / 4)) :
    ∃ x, 2 * (touch (code x)).card < M := by
  by_contra bad
  have one (r : R) : (fiber code r).card ≤ K ^ (M - (M+3)/4) := by
    by_cases h : ∃ x, code x = r
    · obtain ⟨x, hx⟩ := h
      have many : M ≤ 2 * (touch r).card :=
        Nat.le_of_not_gt (fun lt => bad ⟨x, by rw [hx]; exact lt⟩)
      have sz := nontrivial (f r) (touch r) (mate r)
      apply (fiberCount code r (f r) (root r) (by
        intro y hy i
        simpa [hy] using equal y i)).trans
      exact Nat.pow_le_pow_right pos (by omega)
    · have emp : fiber code r = ∅ := eq_empty_iff_forall_notMem.mpr
        (fun x hm => h ⟨x, (mem_filter.mp hm).2⟩)
      simp [emp]
  have total : (univ : Finset (Word M K)).card =
      ∑ r : R, (fiber code r).card :=
    card_eq_sum_card_fiberwise (f := code) (fun _ _ => mem_univ _)
  have bound := total.le.trans (sum_le_sum (fun r _ => one r))
  have le : K ^ M ≤ Fintype.card R * K ^ (M-(M+3)/4) := by
    simpa [Fintype.card_fun] using bound
  have lt := Nat.mul_lt_mul_of_pos_right small (Nat.pow_pos (n := M-(M+3)/4) pos)
  rw [← pow_add, show (M+3)/4 + (M-(M+3)/4) = M by omega] at lt
  exact (Nat.not_lt_of_ge le) lt

/-- Integer form of the palette bound with one extra bit in the exponent. -/
theorem palette (s m k : ℕ) (large : 8*s < k*m) :
    2^(2*s) < (2^k)^((m+3)/4) := by
  rw [← pow_mul]
  apply Nat.pow_lt_pow_right (by decide : 1 < 2)
  have h := Nat.mul_le_mul_left k (show m ≤ (m+3)/4 * 4 by omega)
  rw [← Nat.mul_assoc] at h
  omega

#print axioms palette
#print axioms nontrivial
#print axioms fiberCount
#print axioms isolated
end RankRecord
