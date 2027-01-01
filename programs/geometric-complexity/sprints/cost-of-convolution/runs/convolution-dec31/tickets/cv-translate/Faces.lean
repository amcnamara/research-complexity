import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith

/- The face order is abstract. At a fixed point the totals include
   the membership bits of the images, or all bits after integration. -/
namespace LocalFaces
open Finset

variable {F : Type} [PartialOrder F] [Fintype F] [DecidableEq F]
  [DecidableLE F]

/-- A small transverse slice sees precisely the touching terms not
    contained in the face. Taking the difference isolates the others. -/
theorem isolate (x y sx sy a b : ℝ)
    (point : x = y) (slice : sx = sy)
    (splitX : x = a + sx) (splitY : y = b + sy) : a = b := by
  linarith

/-- Descending to proper subfaces recovers each exact group from the
    equalities for all faces containing its image. -/
theorem recover (dim : F → ℕ) (strict : ∀ a b : F, a < b → dim a < dim b)
    (mass truth : F → ℝ)
    (sums : ∀ a : F, (∑ f ∈ univ.filter (· ≤ a), mass f) =
        ∑ f ∈ univ.filter (· ≤ a), truth f) (a : F) : mass a = truth a := by
  suffices ∀ n : ℕ, ∀ b : F, dim b < n → mass b = truth b from
    this (dim a + 1) a (Nat.lt_succ_self _)
  intro n
  induction n with
  | zero => intro b hb; exact (Nat.not_lt_zero _ hb).elim
  | succ n ih =>
    intro b hb
    let S := univ.filter (· ≤ b)
    have mem : b ∈ S := mem_filter.mpr ⟨mem_univ _, le_rfl⟩
    have rest : ∑ f ∈ S.erase b, mass f = ∑ f ∈ S.erase b, truth f := by
      refine sum_congr rfl fun f hf => ih f ?_
      obtain ⟨ne, sub⟩ := mem_erase.mp hf
      have lt := strict f b (lt_of_le_of_ne (mem_filter.mp sub).2 ne)
      exact lt.trans_le (Nat.le_of_lt_succ hb)
    have eq : ∑ f ∈ S, mass f = ∑ f ∈ S, truth f := sums b
    rw [← add_sum_erase S mass mem, ← add_sum_erase S truth mem, rest] at eq
    exact add_right_cancel eq

omit [PartialOrder F] [DecidableLE F] in
/-- Every face of nonzero prescribed mass has a different active label. -/
theorem pay {L : Type} [Fintype L] (τ : L → F) (w : L → ℝ)
    (nonzero : ∀ f : F, (∑ l ∈ univ.filter (fun l => τ l = f), w l) ≠ 0) :
    Fintype.card F ≤ Fintype.card L := by
  apply Fintype.card_le_of_surjective τ
  intro f
  by_contra none
  have empty : univ.filter (fun l => τ l = f) = ∅ := by
    ext l
    simp [show τ l ≠ f from fun h => none ⟨l, h⟩]
  exact nonzero f (by rw [empty, sum_empty])

#print axioms isolate
#print axioms recover
#print axioms pay

end LocalFaces
