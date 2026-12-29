import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.Group.Int

/- Independent check of the local orientation, rectangle cancellation
   and the decoder for any charged box on its own half. -/
namespace BoxSide
open Finset

inductive Label where
  | a | b | c
open Label

def step : Label → Label → ℤ
  | a, b => 1
  | b, a => -1
  | _, _ => 0

def face : Label → Label → Label → ℤ
  | a, b, c | b, c, a | c, a, b => 1
  | a, c, b | c, b, a | b, a, c => -1
  | _, _, _ => 0

theorem flux (u v w : Label) :
    face u v w = step u v + step v w + step w u := by
  cases u <;> cases v <;> cases w <;> rfl

theorem reverseStep (u v : Label) : step u v = -step v u := by
  cases u <;> cases v <;> rfl

variable (L : ℕ → ℕ → Label)

def east (x y : ℕ) := step (L x y) (L (x+1) y)
def north (x y : ℕ) := step (L x y) (L x (y+1))
def cell (x y : ℕ) :=
  face (L x y) (L (x+1) y) (L (x+1) (y+1)) +
  face (L x y) (L (x+1) (y+1)) (L x (y+1))

theorem splitCell (x y : ℕ) :
    cell L x y = (north L (x+1) y - north L x y) -
      (east L x (y+1) - east L x y) := by
  unfold cell east north
  rw [flux, flux, reverseStep (L (x+1) (y+1)) (L x y),
    reverseStep (L (x+1) (y+1)) (L x (y+1)), reverseStep (L x (y+1)) (L x y)]
  omega

theorem telescope (f : ℕ → ℤ) (n : ℕ) :
    ∑ i ∈ range n, (f (i+1) - f i) = f n - f 0 := by
  induction n with
  | zero => simp
  | succ n ih => rw [sum_range_succ, ih]; omega

/-- Translate L to any lower-left corner before applying this identity. -/
theorem rectangle (w h : ℕ) :
    (∑ x ∈ range w, ∑ y ∈ range h, cell L x y) =
      (∑ y ∈ range h, (north L w y - north L 0 y)) -
      (∑ x ∈ range w, (east L x h - east L x 0)) := by
  simp_rw [splitCell, sum_sub_distrib]
  rw [sum_comm (s := range w) (t := range h) (f := fun x y => north L (x+1) y),
      sum_comm (s := range w) (t := range h) (f := fun x y => north L x y)]
  have pair (s : Finset ℕ) (n : ℕ) (f : ℕ → ℕ → ℤ) :
      (∑ j ∈ s, ∑ i ∈ range n, f j (i+1)) - (∑ j ∈ s, ∑ i ∈ range n, f j i) =
        (∑ j ∈ s, f j n) - (∑ j ∈ s, f j 0) := by
    simp_rw [← sum_sub_distrib]
    exact sum_congr rfl fun j _ => telescope (f j) n
  rw [pair (range h) w (fun y x => north L x y), pair (range w) h (east L)]

/-- Agreement excludes any strictly positive and strictly negative pair.
    The queried box need not have unanimous individual face signs. -/
theorem chargedBox {ι : Type} (s : Finset ι) (z : ι → ℤ)
    (agree : ∀ i ∈ s, ∀ j ∈ s, 0 < z i → 0 ≤ z j)
    (right : Bool) (d : ℤ)
    (total : ∑ j ∈ s, z j = if right then d else 1-d)
    (i : ι) (mem : i ∈ s) (live : z i ≠ 0) :
    (right ^^ decide (z i < 0)) = decide (0 < d) := by
  classical
  have decomp := add_sum_erase s z mem
  rcases lt_or_gt_of_ne live with neg | pos
  · have rest : ∑ j ∈ s.erase i, z j ≤ 0 := by
      apply sum_nonpos
      intro j hj
      have h := agree j (mem_of_mem_erase hj) i mem
      omega
    cases right <;> simp [neg] at total ⊢ <;> omega
  · have rest : 0 ≤ ∑ j ∈ s.erase i, z j := by
      apply sum_nonneg
      intro j hj
      exact agree i mem j (mem_of_mem_erase hj) pos
    have nz : ¬z i < 0 := by omega
    cases right <;> simp [nz] at total ⊢ <;> omega

#print axioms flux
#print axioms rectangle
#print axioms chargedBox
end BoxSide
