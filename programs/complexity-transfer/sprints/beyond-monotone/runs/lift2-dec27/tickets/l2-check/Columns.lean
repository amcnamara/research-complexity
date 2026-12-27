import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset

/-! For a fixed row, check the whole defect vector on a basis of Bob's tables.
The row, label and decoder arguments expose which choices must be public. -/
namespace CheckColumns
open Finset
abbrev Bit := ZMod 2
variable {C E Q F V W : Type}

section Interpolation
variable [Fintype C] [DecidableEq C]

def unit (i : C) : C → Bit := fun j => if i = j then 1 else 0

def Affine (g : (C → Bit) → Bit) : Prop :=
  ∀ y, g y - g 0 = ∑ i, (g (unit i) - g 0) * y i

lemma constant (a : Bit) : Affine (C := C) (fun _ => a) := by
  intro y
  simp

lemma cell (i : C) : Affine (fun y => y i) := by
  intro y
  simp [unit, ite_mul]

lemma shift {g : (C → Bit) → Bit} (hg : Affine g) (a : Bit) :
    Affine (fun y => a + g y) := by
  intro y
  simpa only [add_sub_add_left_eq_sub] using hg y

lemma linearSum [Fintype F] {g : F → (C → Bit) → Bit}
    (hg : ∀ f, Affine (g f)) (a : F → Bit) (b : Bit) :
    Affine (fun y => (∑ f, a f * g f y) - b) := by
  intro y
  simp only [sub_sub_sub_cancel_right, ← sum_sub_distrib, ← mul_sub, hg _ y,
    mul_sum, sum_mul, mul_assoc]
  exact sum_comm

lemma determine {g h : (C → Bit) → Bit} (hg : Affine g) (hh : Affine h)
    (hz : g 0 = h 0) (hu : ∀ i, g (unit i) = h (unit i)) (y : C → Bit) :
    g y = h y := by
  have hy := hg y
  simp only [hz, hu] at hy
  exact sub_left_inj.mp (hy.trans (hh y).symm)
end Interpolation

-- none indicates the constant charge wire. Unused wires have enable = false.
def table (label : F → Option (E × Q)) (mask : F → Bit)
    (y : E × Q → Bit) (f : F) (enable : Bool) : Bit :=
  mask f + if enable then (label f).elim 1 y else 0

variable [Fintype E] [Fintype Q] [Fintype F] [DecidableEq E] [DecidableEq Q]

omit [Fintype F] in
lemma wire (label : F → Option (E × Q)) (mask : F → Bit) (f : F) (a : Bool) :
    Affine (fun y => table label mask y f a) := by
  unfold table
  apply shift
  cases a with
  | false => exact constant 0
  | true =>
    cases h : label f with
    | none => exact constant 1
    | some i => exact cell i

def host (I : W → F → Bit) (σ : W → Bit) (label : F → Option (E × Q))
    (mask : F → Bit) (row : (E → Q) → F → Bool)
    (x : E → Q) (w : W) (y : E × Q → Bit) : Bit :=
  (∑ f, I w f * table label mask y f (row x f)) - σ w

def target (H : V → E → Bit) (τ : V → Bit) (decode : W → V)
    (selected : (E → Q) → W → Bool)
    (x : E → Q) (w : W) (y : E × Q → Bit) : Bit :=
  if selected x w then
    (∑ e, H (decode w) e * y (e, x e)) - τ (decode w)
  else 0

theorem allColumns (I : W → F → Bit) (σ : W → Bit)
    (label : F → Option (E × Q)) (mask : F → Bit) (row : (E → Q) → F → Bool)
    (H : V → E → Bit) (τ : V → Bit) (decode : W → V)
    (selected : (E → Q) → W → Bool)
    (hz : ∀ x w, host I σ label mask row x w 0 = target H τ decode selected x w 0)
    (hu : ∀ x w i, host I σ label mask row x w (unit i) =
      target H τ decode selected x w (unit i)) (x : E → Q) (w : W) (y : E × Q → Bit) :
    host I σ label mask row x w y = target H τ decode selected x w y := by
  apply determine _ _ (hz x w) (hu x w) y
  · exact linearSum (fun f => wire label mask f (row x f)) (I w) (σ w)
  · unfold target
    cases hs : selected x w with
    | false => exact constant 0
    | true => exact linearSum (fun e => cell (e, x e)) (H (decode w)) (τ (decode w))

omit [Fintype Q] [DecidableEq E] [DecidableEq Q] in
theorem validOutput (I : W → F → Bit) (σ : W → Bit)
    (label : F → Option (E × Q)) (mask : F → Bit) (row : (E → Q) → F → Bool)
    (H : V → E → Bit) (τ : V → Bit) (decode : W → V)
    (selected : (E → Q) → W → Bool)
    (he : ∀ x w y, host I σ label mask row x w y = target H τ decode selected x w y)
    (x : E → Q) (w : W) (y : E × Q → Bit)
    (bad : (∑ f, I w f * table label mask y f (row x f)) ≠ σ w) :
    (∑ e, H (decode w) e * y (e, x e)) ≠ τ (decode w) := by
  have ne : host I σ label mask row x w y ≠ 0 := sub_ne_zero.mpr bad
  rw [he] at ne
  intro good
  simp [target, good] at ne

#print axioms allColumns
#print axioms validOutput
end CheckColumns
