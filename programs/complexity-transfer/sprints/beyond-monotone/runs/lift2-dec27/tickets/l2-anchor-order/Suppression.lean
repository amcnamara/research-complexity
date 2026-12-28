import Mathlib.Data.Bool.Basic

/-! The suppressed path uses one conjunction per side. -/
namespace Suppression

/-- The labels t are the prefix parities of internal demands, with
label false at the first edge. On a correct path the local products
on this label class equal the first product. -/
theorem firstBit {I : Type} (x y t : I → Bool) (first : I) (q : Bool)
    (start : t first = false)
    (good : ∀ i, (x i && y i) = (q ^^ t i)) :
    q = true ↔
      (∀ i, t i = false → x i = true) ∧ (∀ i, t i = false → y i = true) := by
  constructor
  · intro h
    have both : ∀ i, t i = false → (x i = true ∧ y i = true) := by
      intro i hi
      simpa [h, hi] using good i
    exact ⟨fun i hi => (both i hi).1, fun i hi => (both i hi).2⟩
  · rintro ⟨hx, hy⟩
    have he := good first
    simpa [hx first start, hy first start, start] using he.symm

/-- A common slot forces the active color to agree with one fixed
later coordinate. No earlier index is assumed to stay fixed. -/
theorem sameColor {I C : Type} (a y : I → C) (i j : I)
    (base : a i = a j) (active : y i = y j) (later : y j = a j) : y i = a i :=
  active.trans (later.trans base.symm)

#print axioms firstBit
#print axioms sameColor
end Suppression
