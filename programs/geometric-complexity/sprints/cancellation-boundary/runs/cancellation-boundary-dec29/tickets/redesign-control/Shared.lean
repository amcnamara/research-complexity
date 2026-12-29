import Mathlib.Data.Matrix.Rank
import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset

/-!
A selector that chooses the same lifted column for all rows must supply
at least 2^k real features if the signed state table is exact.
-/

namespace SharedWitness
open Matrix

abbrev Bits (k : ℕ) := Fin k → Bool

def phase (a b : Bool) : ℝ := if a && b then -1 else 1

def signs (k : ℕ) : Matrix (Bits k) (Bits k) ℝ :=
  Matrix.of fun x s => ∏ i, phase (x i) (s i)

lemma localSum (a b : Bool) :
    ∑ e : Bool, phase a e * phase b e = (if a = b then (2 : ℝ) else 0) := by
  cases a <;> cases b <;> simp [Fintype.sum_bool, phase, one_add_one_eq_two]

theorem gram (k : ℕ) :
    signs k * (signs k)ᵀ = Matrix.diagonal (fun _ : Bits k => (2 : ℝ)^k) := by
  ext x y
  simp only [Matrix.mul_apply, transpose_apply, signs, of_apply, ← Finset.prod_mul_distrib]
  rw [← Fintype.prod_sum (κ := fun _ : Fin k => Bool)
    (fun i e => phase (x i) e * phase (y i) e)]
  simp only [localSum]
  by_cases h : x = y
  · subst y
    simp
  · rw [diagonal_apply_ne _ h]
    obtain ⟨i, hi⟩ := Function.ne_iff.mp h
    apply Finset.prod_eq_zero (Finset.mem_univ i)
    simp [hi]

theorem features {k : ℕ} {I : Type} [Fintype I]
    (row : Bits k → I → ℝ) (column : Bits k → I → ℝ)
    (fits : ∀ x s, ∑ i, row x i * column s i = signs k x s) :
    2^k ≤ Fintype.card I := by
  classical
  let A : Matrix (Bits k) I ℝ := Matrix.of row
  let B : Matrix I (Bits k) ℝ := Matrix.of (fun i s => column s i)
  have eqn : A * B = signs k := by
    ext x s
    exact fits x s
  have h := (rank_mul_le_left (signs k) (signs k)ᵀ).trans
    (eqn ▸ (rank_mul_le_left A B).trans (rank_le_card_width A) :
      (signs k).rank ≤ Fintype.card I)
  rw [gram, rank_diagonal] at h
  simpa [Bits, Fintype.card_fun, pow_ne_zero k (two_ne_zero : (2 : ℝ) ≠ 0)] using h

/- One of the f(i)+1 slots can store the constant. The piece and input
   can depend arbitrarily on the column, but must work for every row. -/
theorem sharedCost {k : ℕ} {P : Type} [Fintype P] (f : P → ℕ)
    (piece : Bits k → P)
    (col : ∀ s, Fin (f (piece s) + 1) → ℝ)
    (rule : ∀ _ : Bits k, ∀ p, Fin (f p + 1) → ℝ)
    (fits : ∀ x s, ∑ j, rule x (piece s) j * col s j = signs k x s) :
    2^k ≤ ∑ p, (f p + 1) := by
  classical
  let I := Σ p : P, Fin (f p + 1)
  let A : Bits k → I → ℝ := fun x i => rule x i.1 i.2
  let B : Bits k → I → ℝ := fun s i =>
    if h : i.1 = piece s then col s (h ▸ i.2) else 0
  have ok : ∀ x s, ∑ i, A x i * B s i = signs k x s := by
    intro x s
    rw [Fintype.sum_sigma, Finset.sum_eq_single (piece s)]
    · simpa [A, B] using fits x s
    · intro p _ hp
      simp [B, hp]
    · simp
  simpa [I, Fintype.card_sigma] using features A B ok

#print axioms SharedWitness.gram
#print axioms SharedWitness.features
#print axioms SharedWitness.sharedCost

end SharedWitness
