import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Union
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
The finite induction of instability.md, after the projected disjointness lemma.
The raw set contains explicitly added labels. close also marks the blocks
with more than half the mask dimension marked. A round meets every live set.
-/

open Finset
namespace SLQMetric

variable {A I : Type*} [DecidableEq A]

theorem peel (s : I → Finset A) (close : Finset A → Finset A) (r k : ℕ)
    (size : ∀ i, (s i).card ≤ k)
    (factor : ∀ p, (close p).card ≤ 4 * p.card)
    (round : ∀ p : Finset A, p.card ≤ 8*r*k*k →
      ∃ q : Finset A, q.card ≤ p.card + 8*r*k ∧
        close p ⊆ close q ∧
        ∀ i, s i ⊆ close p ∨ ∃ x ∈ s i, x ∉ close p ∧ x ∈ close q) :
    ∃ G : Finset A, G.card ≤ 32*r*k^2 ∧ ∀ i, s i ⊆ G := by
  have steps (j : ℕ) (hj : j ≤ k) :
      ∃ p : Finset A, p.card ≤ 8*r*k*j ∧
        ∀ i, (s i \ close p).card + j ≤ k := by
    induction j with
    | zero =>
      refine ⟨∅, by simp, ?_⟩
      intro i
      simpa using (card_le_card (sdiff_subset :
        (s i \ close ∅) ⊆ s i)).trans (size i)
    | succ j ih =>
      obtain ⟨p,hp,active⟩ := ih (by omega)
      obtain ⟨q,hq,mono,hit⟩ := round p
        (hp.trans (Nat.mul_le_mul_left _ (by omega)))
      refine ⟨q, ?_, ?_⟩
      · rw [Nat.mul_succ]
        exact hq.trans (Nat.add_le_add_right hp _)
      intro i
      rcases hit i with done | ⟨x,hx,hout,hin⟩
      · have empty : s i \ close q = ∅ := sdiff_eq_empty_iff_subset.mpr
          (done.trans mono)
        simpa [empty] using hj
      have strict : s i \ close q ⊂ s i \ close p := by
        constructor
        · intro y hy
          obtain ⟨hy1,hy2⟩ := mem_sdiff.mp hy
          exact mem_sdiff.mpr ⟨hy1,fun h => hy2 (mono h)⟩
        · intro he
          exact (mem_sdiff.mp (he (mem_sdiff.mpr ⟨hx,hout⟩))).2 hin
      have lt := card_lt_card strict
      have hi := active i
      omega
  obtain ⟨p,hp,covered⟩ := steps k le_rfl
  refine ⟨close p, ?_, ?_⟩
  · calc
      _ ≤ 4 * p.card := factor p
      _ ≤ 4 * (8*r*k*k) := Nat.mul_le_mul_left _ hp
      _ = _ := by ring
  intro i
  apply sdiff_eq_empty_iff_subset.mp
  apply card_eq_zero.mp
  have hi := covered i
  omega

/-- Final parameter contradiction in (25), with all counts viewed as reals. -/
theorem noBoundedFactor (D u t r : ℝ) (h : 0 < D)
    (side : 8*u ≤ D) (many : D ≤ 6*t) (small : 500*r ≤ D)
    (params : D*t ≤ u*t + D*t/8 + r*(D+t)) : False := by
  have ht : 0 < t := by linarith
  have a := mul_le_mul_of_nonneg_right side ht.le
  have b := mul_le_mul_of_nonneg_right small (add_pos h ht).le
  have c := mul_le_mul_of_nonneg_left many h.le
  linarith [mul_pos h ht]

#print axioms peel
#print axioms noBoundedFactor
end SLQMetric
