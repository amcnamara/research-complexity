import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

open Finset

namespace DenseHallScore

variable {I : Type} [Fintype I]

noncomputable def score (w : I → ℝ) (f : I → Prop) [DecidablePred f] : ℝ :=
  ∑ i, if f i then w i else 0

private theorem inc (w : I → ℝ) (hw : ∀ i, 0 ≤ w i)
    (x y : I → Prop) [DecidablePred x] [DecidablePred y]
    (sub : ∀ i, x i → y i) : score w x ≤ score w y := by
  apply sum_le_sum
  intro i _
  by_cases h : x i
  · simp only [if_pos h, if_pos (sub i h), le_refl]
  · rw [if_neg h]
    split
    · exact hw _
    · exact le_refl _

/-- One distinguished observation S and two partners X,Y. The core
    outputs U,V are in the same polarity as the scored events. For
    the zero polarity use containment of absent coordinates. -/
theorem charge (w : I → ℝ) (hw : ∀ i, 0 ≤ w i)
    (S U V X Y : I → Prop) [DecidablePred S] [DecidablePred U]
    [DecidablePred V] [DecidablePred X] [DecidablePred Y]
    (hs : ∀ i, S i → U i)
    (hx : ∀ i, V i → X i) (hy : ∀ i, V i → Y i)
    (t : ℝ) (large : t < score w S) :
    (t < score w U ∧ score w V ≤ t) ∨
      t < score w (fun i => X i ∧ Y i) := by
  by_cases h : score w V ≤ t
  · exact .inl ⟨lt_of_lt_of_le large (inc w hw S U hs), h⟩
  · exact .inr (lt_of_lt_of_le (lt_of_not_ge h)
      (inc w hw V _ (fun i hi => ⟨hx i hi, hy i hi⟩)))

/-- Conditional independence is given for the two core inputs at
    each fixed placement, with an arbitrary law on placements. -/
theorem jointBound {L : Type} [Fintype L]
    (p u v : L → ℝ) (theta bad tail : ℝ)
    (pos : ∀ l, 0 ≤ p l) (mass : ∑ l, p l = 1)
    (hu : ∀ l, 0 ≤ u l ∧ u l ≤ 1) (hv : ∀ l, 0 ≤ v l ∧ v l ≤ 1)
    (low : ∀ l, min (u l) (v l) ≤ theta)
    (cover : bad ≤ (∑ l, p l * (u l * v l)) + tail) :
    bad ≤ theta + tail := by
  have bound : ∀ l, u l * v l ≤ theta := by
    intro l
    refine le_trans (le_min ?_ ?_) (low l)
    · simpa using mul_le_mul_of_nonneg_left (hv l).2 (hu l).1
    · simpa using mul_le_mul_of_nonneg_right (hu l).2 (hv l).1
  have sum := sum_le_sum (s := univ)
    (fun l _ => mul_le_mul_of_nonneg_left (bound l) (pos l))
  rw [← sum_mul, mass, one_mul] at sum
  linarith

#print axioms charge
#print axioms jointBound
end DenseHallScore
