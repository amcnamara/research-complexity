import Mathlib.Data.Matrix.Rank
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Positivity

namespace AdaptiveFitting

-- The one-sided factors follow l3-total-reads/Intersection.lean at ad6a8c4cac02.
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

/-- Factor through the image so the number of coordinates really is the rank. -/
theorem imageFactor (W : Matrix X X ℚ) :
    ∃ (U : Matrix X (Fin W.rank) ℚ) (V : Matrix (Fin W.rank) X ℚ), U * V = W := by
  classical
  let f := W.mulVecLin
  let e := (Module.finBasis ℚ (LinearMap.range f)).equivFun
  let a := (LinearMap.range f).subtype.comp e.symm.toLinearMap
  let b := e.toLinearMap.comp f.rangeRestrict
  refine ⟨LinearMap.toMatrix' a, LinearMap.toMatrix' b, ?_⟩
  have eq : a.comp b = Matrix.toLin' W := by
    rw [Matrix.toLin'_apply']
    apply LinearMap.ext
    intro x
    change (e.symm (e (f.rangeRestrict x))).val = f x
    rw [e.symm_apply_apply]
    rfl
  rw [← LinearMap.toMatrix'_comp, eq, LinearMap.toMatrix'_toLin']

/-- Bound the size of a center slice. Passing ordered pairs need not receive
    any weight except on the diagonal. We only need parity on the support. -/
theorem slice (flip : X → Finset E) (k : ℕ)
    (size : ∀ i, (flip i).card = k) (distinct : Function.Injective flip)
    (W : Matrix X X ℚ) (diagW : ∀ i, W i i ≠ 0)
    (parity : ∀ i h, W i h ≠ 0 → Even (flip i \ flip h).card) :
    Fintype.card X ≤ W.rank * (Fintype.card E + 1) ^ (k / 2) := by
  classical
  obtain ⟨U, V, uv⟩ := imageFactor W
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
  let Z := Fin W.rank × (I → Option E)
  let L : Matrix X Z ℚ := Matrix.of fun i z => U i z.1 * A i z.2
  let R : Matrix Z X ℚ := Matrix.of fun z i => V z.1 i * B z.2 i
  have product (i h : X) : (L * R) i h = W i h * K i h := by
    have w : (U * V) i h = W i h := congrArg (fun M : Matrix X X ℚ => M i h) uv
    rw [← entry, ← w, Matrix.mul_apply, Matrix.mul_apply, Matrix.mul_apply,
        Fintype.sum_prod_type, Finset.sum_mul]
    refine sum_congr rfl fun t _ => ?_
    rw [Finset.mul_sum]
    exact sum_congr rfl fun z _ => mul_mul_mul_comm (U i t) (A i z) (V t h) (B z h)
  have diag (i : X) : W i i * K i i ≠ 0 := by
    apply mul_ne_zero (diagW i)
    apply prod_ne_zero_iff.mpr
    intro j _
    simp
    positivity
  have zero (i h : X) (ne : i ≠ h) : W i h * K i h = 0 := by
    by_cases bad : W i h = 0
    · exact mul_eq_zero_of_left bad _
    apply mul_eq_zero_of_right
    let a := flip i \ flip h
    have le : a.card ≤ k := (card_le_card sdiff_subset).trans (size i).le
    have pos : 0 < a.card := by
      apply Nat.pos_of_ne_zero
      intro empty
      have sub : flip i ⊆ flip h := sdiff_eq_empty_iff_subset.mp (card_eq_zero.mp empty)
      exact ne (distinct (eq_of_subset_of_card_le sub (by rw [size h, size i])))
    obtain ⟨t, ht⟩ := parity i h bad
    change a.card = _ at ht
    let j : I := ⟨t - 1, by omega⟩
    have val : a.card = 2 * (j.val + 1) := by unfold j; simp; omega
    apply prod_eq_zero (mem_univ j)
    change (↑a.card : ℚ) - _ = 0
    rw [val]
    simp
  have diagonal : L * R = Matrix.diagonal (fun i => W i i * K i i) := by
    ext i h
    rw [product, Matrix.diagonal_apply]
    split
    · subst h; rfl
    exact zero i h (by assumption)
  have h := (Matrix.rank_mul_le_left L R).trans (Matrix.rank_le_card_width L)
  rw [diagonal, Matrix.rank_diagonal] at h
  simpa [diag, Z, I, Fintype.card_fun] using h

#print axioms factor
#print axioms imageFactor
#print axioms slice
end AdaptiveFitting
