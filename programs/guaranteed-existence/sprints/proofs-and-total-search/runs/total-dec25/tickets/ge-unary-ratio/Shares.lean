import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

/-! Coefficient identities and equality of raw row sums for a refinement
which sees one full output and skips a share position everywhere else. -/
namespace UnaryShares

def mixed : List (ℤ × ℤ) → ℤ
  | [] => 0
  | (a, b) :: l => (a - b) * (l.map Prod.fst).prod + b * mixed l

theorem telescope (l : List (ℤ × ℤ)) :
    mixed l = (l.map Prod.fst).prod - (l.map Prod.snd).prod := by
  induction l with
  | nil => simp [mixed]
  | cons x l ih =>
    rcases x with ⟨a,b⟩
    simp only [mixed, List.map_cons, List.prod_cons, ih]
    ring

def bit (p : Bool) : ℤ := if p then 1 else 0

theorem carry : ∀ p q : Bool,
    bit p + bit q - bit (p ^^ q) = 2 * bit p * bit q := by decide

theorem escape (p : Bool) (q z : ℤ) :
    bit p = bit p * z + bit p * (bit p + q - z) - bit p * q := by
  cases p <;> simp [bit]

variable {I H : Type} [Fintype I] [Fintype H] [DecidableEq I] [DecidableEq H]

def unitRow (i a : I) : ZMod 2 := if a = i then 1 else 0

def isRow (i : I) (x : I → H → ZMod 2) : Prop :=
  ∀ a, ∑ k, x a k = unitRow i a

def shift (i j : I) (h : H) (x : I → H → ZMod 2) : I → H → ZMod 2 :=
  fun a k => x a k + if k = h then unitRow j a - unitRow i a else 0

omit [Fintype I] [Fintype H] in
theorem undo (i j : I) (h : H) (x : I → H → ZMod 2) :
    shift j i h (shift i j h x) = x := by
  funext a k
  by_cases e : k = h
  · simp only [shift, e, if_true]
    ring
  · simp [shift, e]

omit [Fintype I] in
theorem rowShift (i j : I) (h : H) (x : I → H → ZMod 2) :
    isRow j (shift i j h x) ↔ isRow i x := by
  simp only [isRow, shift, Finset.sum_add_distrib, Finset.sum_ite_eq', Finset.mem_univ,
    if_true]
  apply forall_congr'
  intro a
  rw [← sub_eq_zero, show (∑ k, x a k) + (unitRow j a - unitRow i a) - unitRow j a =
    (∑ k, x a k) - unitRow i a by ring, sub_eq_zero]

omit [Fintype I] [Fintype H] in
theorem fixedOutput (i j : I) (h : H) (s : Finset I) (hi : i ∈ s) (hj : j ∈ s)
    (x : I → H → ZMod 2) (k : H) :
    ∑ a ∈ s, shift i j h x a k = ∑ a ∈ s, x a k := by
  by_cases e : k = h
  · simp [shift, unitRow, e, Finset.sum_add_distrib, Finset.sum_sub_distrib, hi, hj]
  · simp [shift, e]

open scoped Classical in
theorem equalRows (i j : I) (h : H) (s : Finset I) (hi : i ∈ s) (hj : j ∈ s)
    (score : (I → H → ZMod 2) → ℤ)
    (locality : ∀ x y, (∀ a k, k ≠ h → x a k = y a k) →
      (∀ k, ∑ a ∈ s, x a k = ∑ a ∈ s, y a k) → score x = score y) :
    (∑ x, if isRow i x then score x else 0) =
      ∑ x, if isRow j x then score x else 0 := by
  let e : (I → H → ZMod 2) ≃ (I → H → ZMod 2) :=
    ⟨shift i j h, shift j i h, undo i j h, undo j i h⟩
  apply Fintype.sum_equiv e
  intro x
  have eq : score (shift i j h x) = score x :=
    locality _ _ (fun a k hk => by simp [shift, hk]) (fixedOutput i j h s hi hj x)
  change (if isRow i x then score x else 0) =
    if isRow j (shift i j h x) then score (shift i j h x) else 0
  simp only [rowShift, eq]

#print axioms telescope
#print axioms carry
#print axioms escape
#print axioms equalRows
end UnaryShares
