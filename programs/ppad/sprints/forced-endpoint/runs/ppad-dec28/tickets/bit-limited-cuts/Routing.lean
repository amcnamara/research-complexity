import Mathlib.Data.Matrix.Rank
import Mathlib.LinearAlgebra.Matrix.Block
import Mathlib.LinearAlgebra.Matrix.NonsingularInverse

/- Alternating pins on copy selectors. The selector is read in path order,
   so a reversed edge uses the complement of the printed bit. -/
namespace Routing
open Finset Matrix

def pin : ℕ → Bool
  | 0 => false
  | i + 1 => !(pin i)

def decode (a : ℕ → Bool) (i : ℕ) := (pin i) ^^ (a i)

def reads (a b d : Bool) : Bool := if d then b else a

def Valid (n : ℕ) (a d : ℕ → Bool) : Prop :=
  ∀ i, i < n → reads (a i) (a (i+1)) (d i) = pin i

theorem monotonePath {n : ℕ} {a d : ℕ → Bool} (h : Valid n a d)
    (i j : ℕ) (hij : i ≤ j) (hj : j ≤ n) : decode a i ≤ decode a j := by
  induction j, hij using Nat.le_induction with
  | base => exact le_rfl
  | succ j _ ih =>
    refine (ih (by omega)).trans ?_
    have step := h j (by omega)
    simp only [decode, pin]
    revert step
    generalize pin j = b, a j = u, a (j + 1) = v, d j = e
    cases b <;> cases u <;> cases v <;> cases e <;> decide

theorem diagonalExists (n : ℕ) (x : Bool) :
    Valid n (fun i => (pin i) ^^ x) (fun _ => x) ∧
    ∀ i, decode (fun j => (pin j) ^^ x) i = x := by
  constructor
  · intro i _
    simp only [pin]
    cases x <;> cases pin i <;> rfl
  · intro i
    change (pin i ^^ (pin i ^^ x)) = x
    cases x <;> cases pin i <;> rfl

theorem diagonalUnique {n : ℕ} {a d : ℕ → Bool} (h : Valid n a d)
    (x : Bool) (hl : decode a 0 = x) (hr : decode a n = x) :
    (∀ i, i ≤ n → a i = ((pin i) ^^ x)) ∧ (∀ i, i < n → d i = x) := by
  have data (i) (hi : i ≤ n) : a i = ((pin i) ^^ x) := by
    have hx : decode a i = x :=
      le_antisymm ((monotonePath h i n hi le_rfl).trans_eq hr)
        (hl.symm.trans_le (monotonePath h 0 i (Nat.zero_le _) hi))
    rw [← hx]
    unfold decode
    cases pin i <;> cases a i <;> rfl
  refine ⟨data, ?_⟩
  intro i hi
  have step := h i hi
  rw [data i hi.le, data (i+1) hi, pin] at step
  revert step
  generalize pin i = b, d i = e
  cases b <;> cases x <;> cases e <;> decide

#print axioms monotonePath
#print axioms diagonalExists
#print axioms diagonalUnique

section MatrixBound

variable {K E I J : Type} [Field K] [Fintype E] [Fintype I] [Fintype J]

/-- Summation in a fibre preserves the nonzero diagonal when the
    diagonal completion is unique, even for arbitrary field weights. -/
theorem routedRank [LinearOrder I] (w : I → I → E → K)
    (lower : ∀ x y, y < x → ∀ e, w x y e = 0)
    (diag : ∀ x, ∃! e, w x x e ≠ 0) :
    (Matrix.of fun x y => ∑ e, w x y e).rank = Fintype.card I := by
  classical
  let M : Matrix I I K := fun x y => ∑ e, w x y e
  have ht : M.BlockTriangular id := by
    intro x y hy
    exact sum_eq_zero fun e _ => lower x y hy e
  have hn (x : I) : M x x ≠ 0 := by
    obtain ⟨e, he, hu⟩ := diag x
    change ∑ i, w x x i ≠ 0
    rwa [sum_eq_single e (fun i _ hi => by_contra fun h => hi (hu i h))
      (fun h => False.elim (h (mem_univ _)))]
  apply rank_of_isUnit M
  rw [isUnit_iff_isUnit_det, det_of_upperTriangular ht, isUnit_iff_ne_zero]
  exact prod_ne_zero_iff.mpr (fun i _ => hn i)

/-- For each cut j, orient the side with more row bits first.
    Read b j column bits on that side and c j row bits on its complement.
    The other arguments of each factor can use its entire row or column.
    Factor the *sum* through the disjoint union of these small index sets. -/
theorem productSum (r b c : J → ℕ)
    (col : ∀ j, I → Fin (2 ^ b j)) (row : ∀ j, I → Fin (2 ^ c j))
    (f : ∀ j, Fin (r j) → I → Fin (2 ^ b j) → K)
    (g : ∀ j, Fin (r j) → Fin (2 ^ c j) → I → K)
    (M : Matrix I I K)
    (eq : ∀ x y, M x y =
      ∑ j, ∑ a, f j a x (col j y) * g j a (row j x) y) :
    M.rank ≤ ∑ j, r j * 2 ^ (b j + c j) := by
  let P := Σ j, Fin (r j) × Fin (2 ^ b j) × Fin (2 ^ c j)
  let U : Matrix I P K := fun x p =>
    if row p.1 x = p.2.2.2 then f p.1 p.2.1 x p.2.2.1 else 0
  let V : Matrix P I K := fun p y =>
    if col p.1 y = p.2.2.1 then g p.1 p.2.1 p.2.2.2 y else 0
  have prod : M = U * V := by
    ext x y
    rw [eq, Matrix.mul_apply]
    simp [P, U, V, Fintype.sum_sigma, Fintype.sum_prod_type, ite_mul, mul_ite]
  calc
    M.rank = (U * V).rank := congrArg Matrix.rank prod
    _ ≤ U.rank := rank_mul_le_left U V
    _ ≤ Fintype.card P := rank_le_card_width U
    _ = _ := by simp [P, Fintype.card_sigma, Fintype.card_prod, pow_add]

/-- The target has full rank 2^p. Each of the r j summands on cut j loses
    at least d bits on the same comparison matrix. -/
theorem simultaneous (p d : ℕ) (hd : d ≤ p) (r b c : J → ℕ)
    (bias : ∀ j, b j + c j + d ≤ p)
    (w : Fin (2 ^ p) → Fin (2 ^ p) → E → K)
    (lower : ∀ x y, y < x → ∀ e, w x y e = 0)
    (diag : ∀ x, ∃! e, w x x e ≠ 0)
    (col : ∀ j, Fin (2 ^ p) → Fin (2 ^ b j))
    (row : ∀ j, Fin (2 ^ p) → Fin (2 ^ c j))
    (f : ∀ j, Fin (r j) → Fin (2 ^ p) → Fin (2 ^ b j) → K)
    (g : ∀ j, Fin (r j) → Fin (2 ^ c j) → Fin (2 ^ p) → K)
    (eq : ∀ x y, (∑ e, w x y e) =
      ∑ j, ∑ a, f j a x (col j y) * g j a (row j x) y) :
    2 ^ d ≤ ∑ j, r j := by
  have h := productSum r b c col row f g (Matrix.of fun x y => ∑ e, w x y e) eq
  rw [routedRank w lower diag, Fintype.card_fin] at h
  apply Nat.le_of_mul_le_mul_right _ (show 0 < 2 ^ (p - d) by exact pow_pos (by decide) _)
  rw [← pow_add, Nat.add_sub_of_le hd, sum_mul]
  exact h.trans (sum_le_sum fun j _ => Nat.mul_le_mul_left _
    (Nat.pow_le_pow_right (by decide) (Nat.le_sub_of_add_le (bias j))))

#print axioms routedRank
#print axioms productSum
#print axioms simultaneous
end MatrixBound
end Routing
