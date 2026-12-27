import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.LinearAlgebra.Multilinear.Basic
import Mathlib.Data.ZMod.Basic

/- Each v i is one linear column of a Boolean affine substitution.
The injective products are the degree-|I| terms of the elementary
symmetric polynomial that use all new coordinates. -/
namespace WeightBit
open Finset Matrix
open scoped Classical
abbrev F := ZMod 2

private theorem twice (x : F) : x + x = 0 := by
  rw [← two_mul, show (2 : F) = 0 by decide, zero_mul]

private theorem bits : ∀ x : F, x = 0 ∨ x = 1 := by decide

variable {N I : Type*} [Fintype N] [Fintype I] [DecidableEq I]

def pair (x y : N → F) : F :=
  (∑ a, x a * y a) + (∑ a, x a) * (∑ a, y a)

theorem pair_add (x y z : N → F) : pair (x + y) z = pair x z + pair y z := by
  simp only [pair, Pi.add_apply, add_mul, sum_add_distrib]
  ac_rfl

def gram (v w : I → N → F) : Matrix I I F :=
  Matrix.of fun i j => pair (v i) (w j)

theorem swap (v w : I → N → F) : (gram v w).det = (gram w v).det := by
  have h : gram v w = (gram w v)ᵀ := by
    ext i j
    change pair (v i) (w j) = pair (w j) (v i)
    simp only [pair, mul_comm]
  rw [h, Matrix.det_transpose]

theorem inRow (v w : I → N → F) (i : I) (x y : N → F) :
    (gram (Function.update v i (x + y)) w).det =
    (gram (Function.update v i x) w).det + (gram (Function.update v i y) w).det := by
  let row (a : N → F) (j : I) := pair a (w j)
  have hu (a : N → F) :
      gram (Function.update v i a) w = (gram v w).updateRow i (row a) := by
    ext r c
    by_cases h : r = i <;> simp [gram, row, Function.update_apply, Matrix.updateRow_apply, h]
  have add : row (x + y) = row x + row y := funext fun j => pair_add x y (w j)
  rw [hu, hu, hu, add, Matrix.det_updateRow_add]

theorem inCol (v w : I → N → F) (i : I) (x y : N → F) :
    (gram v (Function.update w i (x + y))).det =
    (gram v (Function.update w i x)).det + (gram v (Function.update w i y)).det := by
  rw [swap v, inRow, swap _ v, swap _ v]

/-- Paired off-diagonal terms cancel, including on singular input. -/
theorem diagAdd (v : I → N → F) (i : I) (x y : N → F) :
    (gram (Function.update v i (x + y)) (Function.update v i (x + y))).det =
    (gram (Function.update v i x) (Function.update v i x)).det +
    (gram (Function.update v i y) (Function.update v i y)).det := by
  rw [inRow, inCol, inCol, swap (Function.update v i y) (Function.update v i x),
      ← add_assoc, add_assoc _ _ (gram (Function.update v i x) (Function.update v i y)).det,
      twice, add_zero]

noncomputable def volume : MultilinearMap F (fun _ : I => N → F) F :=
  MultilinearMap.mk' (fun v => (gram v v).det) diagAdd (by
    intro v i c x
    rcases bits c with hc | hc
    · rw [hc, zero_smul, zero_smul]
      have h := diagAdd v i 0 0
      rw [zero_add, twice] at h
      exact h
    · rw [hc, one_smul, one_smul])

variable [DecidableEq N]

def unitVec (a : N) : N → F := Pi.single a 1

theorem onUnits (a b : N) :
    pair (unitVec a) (unitVec b) = (if a = b then 1 else 0) + 1 := by
  simp [pair, unitVec, Pi.single_apply, ite_mul, eq_comm]

/-- The off-diagonal ones matrix squares to the identity in even size. -/
theorem evenDet (h : Even (Fintype.card I)) :
    (1 + (Matrix.of fun _ _ : I => (1 : F)) : Matrix I I F).det = 1 := by
  let J : Matrix I I F := Matrix.of fun _ _ => 1
  have h0 : (Fintype.card I : F) = 0 := by
    obtain ⟨r, hr⟩ := h
    rw [hr, Nat.cast_add, twice]
  have j2 : J * J = 0 := by
    ext i l
    simp [J, Matrix.mul_apply, h0]
  have double : J + J = 0 := by
    ext i l
    exact twice _
  have sq : (1 + J) * (1 + J) = 1 := by
    rw [add_mul, one_mul, mul_add, mul_one, j2, add_zero, add_assoc, double, add_zero]
  have q := congrArg Matrix.det sq
  rw [Matrix.det_mul, Matrix.det_one] at q
  change (1 + J).det = 1
  rcases bits (1 + J).det with bad | good
  · simp [bad] at q
  · exact good

theorem basisValue (h : Even (Fintype.card I)) (f : I → N) :
    volume (fun i => unitVec (f i)) = if Function.Injective f then 1 else 0 := by
  change (gram (fun i => unitVec (f i)) (fun i => unitVec (f i))).det = _
  split
  next inj =>
    have e : gram (fun i => unitVec (f i)) (fun i => unitVec (f i)) =
        1 + Matrix.of (fun _ _ => 1) := by
      ext i j
      simp only [gram, Matrix.of_apply, onUnits, inj.eq_iff, Matrix.add_apply, Matrix.one_apply]
    rw [e, evenDet h]
  next bad =>
    unfold Function.Injective at bad
    push_neg at bad
    obtain ⟨i, j, eq, ne⟩ := bad
    apply Matrix.det_zero_of_row_eq ne
    funext r
    simp only [gram, Matrix.of_apply, eq]

/-- All rectangular binary substitutions. I is the set of chosen new
variables and N indexes original input bits. No rank premise on v. -/
theorem pullback (h : Even (Fintype.card I)) (v : I → N → F) :
    (gram v v).det =
      ∑ f : I → N, if Function.Injective f then ∏ i, v i (f i) else 0 := by
  let g (i : I) (a : N) := v i a • unitVec a
  have hs : (fun i => ∑ a, g i a) = v := by
    funext i b
    simp [g, unitVec, Finset.sum_apply, Pi.single_apply]
  have e := (volume (N := N) (I := I)).map_sum (α := fun _ => N) g
  rw [hs] at e
  change volume v = _
  rw [e]
  apply sum_congr rfl
  intro f _
  dsimp only [g]
  rw [MultilinearMap.map_smul_univ _ (fun i => v i (f i)) (fun i => unitVec (f i)),
      basisValue h f]
  split <;> simp

#print axioms diagAdd
#print axioms evenDet
#print axioms pullback
end WeightBit
