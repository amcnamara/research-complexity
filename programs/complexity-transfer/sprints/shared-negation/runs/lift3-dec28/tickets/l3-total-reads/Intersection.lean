import Mathlib.Data.Matrix.Rank
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Positivity

namespace Intersections
open Finset

variable {E : Type} [DecidableEq E]

def left (F : Finset E) (j : ℕ) : Option E → ℚ
  | none => -(2 * (j + 1 : ℚ))
  | some e => if e ∈ F then 1 else 0

def right (D : Finset E) : Option E → ℚ
  | none => 1
  | some e => if e ∈ D then 0 else 1

variable [Fintype E]

theorem factor (F D : Finset E) (j : ℕ) :
    ∑ e, left F j e * right D e = (↑(F \ D).card : ℚ) - 2 * (j + 1 : ℚ) := by
  rw [Fintype.sum_option]
  have eq (e : E) : left F j (some e) * right D (some e) =
      if e ∈ F \ D then (1 : ℚ) else 0 := by
    by_cases f : e ∈ F <;> by_cases d : e ∈ D <;> simp [left, right, f, d]
  simp_rw [eq]
  simp [left, right, ← sum_filter, sub_eq_add_neg, add_comm]
  congr 1
  ext e
  simp

variable {X : Type} [Fintype X]

/-- Constant-size flip sets with even one-sided differences, as obtained in one record.
    Expand the shifted intersection product in coordinates with a constant term. -/
theorem bound (flip : X → Finset E) (k : ℕ)
    (size : ∀ i, (flip i).card = k) (distinct : Function.Injective flip)
    (parity : ∀ i j, Even (flip i \ flip j).card) :
    Fintype.card X ≤ (Fintype.card E + 1) ^ (k / 2) := by
  classical
  let I := Fin (k / 2)
  let A : Matrix X (I → Option E) ℚ := Matrix.of fun i f => ∏ j : I, left (flip i) j.val (f j)
  let B : Matrix (I → Option E) X ℚ := Matrix.of fun f i => ∏ j : I, right (flip i) (f j)
  let K (i h : X) := ∏ j : I, ((↑(flip i \ flip h).card : ℚ) - 2 * (j.val + 1 : ℚ))
  have entry (i h : X) : (A * B) i h = K i h := by
    rw [Matrix.mul_apply]
    simp only [A, B, Matrix.of_apply, ← prod_mul_distrib]
    rw [← Fintype.prod_sum (fun (j : I) e => left (flip i) j.val e * right (flip h) e)]
    simp_rw [factor]
    rfl
  have diag (i : X) : K i i ≠ 0 := by
    apply prod_ne_zero_iff.mpr
    intro j _
    simp
    positivity
  have zero (i h : X) (ne : i ≠ h) : K i h = 0 := by
    let a := flip i \ flip h
    have le : a.card ≤ k := (card_le_card sdiff_subset).trans (size i).le
    have pos : 0 < a.card := by
      apply Nat.pos_of_ne_zero
      intro bad
      have empty : a = ∅ := card_eq_zero.mp bad
      have sub : flip i ⊆ flip h := sdiff_eq_empty_iff_subset.mp empty
      exact ne (distinct (eq_of_subset_of_card_le sub (by rw [size h, size i])))
    obtain ⟨t, ht⟩ := parity i h
    change a.card = _ at ht
    let j : I := ⟨t - 1, by omega⟩
    have val : a.card = 2 * (j.val + 1) := by unfold j; simp; omega
    apply prod_eq_zero (mem_univ j)
    change (↑a.card : ℚ) - _ = 0
    rw [val]
    simp
  have diagonal : A * B = Matrix.diagonal (fun i => K i i) := by
    ext i h
    rw [entry, Matrix.diagonal_apply]
    split
    · subst h; rfl
    exact zero i h (by assumption)
  have h := (Matrix.rank_mul_le_left A B).trans (Matrix.rank_le_card_width A)
  rw [diagonal, Matrix.rank_diagonal] at h
  simpa [diag, I, Fintype.card_fun] using h

#print axioms factor
#print axioms bound
end Intersections
