import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Linarith

/-! Local steps of the two-price midpoint obstruction. -/

namespace PartnerMidpoints
open Finset

/-- Mixing one winner for each price turns every shared multiplier
position into a zero contribution on both. -/
theorem winnerMix (a b x y : ℝ) (fst : a * x = 0) (snd : b * y = 0) :
    a * ((x + y) / 2) = 0 ∨ b * ((x + y) / 2) = 0 := by
  rcases mul_eq_zero.mp fst with ha | hx
  · exact Or.inl (by rw [ha, zero_mul])
  rcases mul_eq_zero.mp snd with hb | hy
  · exact Or.inr (by rw [hb, zero_mul])
  exact Or.inl (by rw [hx, hy, add_zero, zero_div, mul_zero])

/-- A mixture with positive weight on every vertex detects any live slack. -/
theorem allLive {I : Type} (A : Finset I) (p x : I → ℝ)
    (weights : ∀ i ∈ A, 0 < p i) (hx : ∀ i ∈ A, 0 ≤ x i)
    (j : I) (hj : j ∈ A) (live : 0 < x j) : 0 < ∑ i ∈ A, p i * x i := by
  have nn : ∀ i ∈ A, 0 ≤ p i * x i :=
    fun i hi => mul_nonneg (weights i hi).le (hx i hi)
  exact lt_of_lt_of_le (mul_pos (weights j hj) live) (single_le_sum nn hj)

/-- No positive fraction of a shared source payment can be directed
to the same endpoint under two prices. Capacities can be rescaled. -/
theorem noPart (x y p a b c d : ℝ) (hx : 0 < x) (hy : 0 < y)
    (apart : a = 0 ∨ b = 0) (left : p * x ≤ c * a) (right : p * y ≤ d * b) :
    p ≤ 0 := by
  by_contra! hp
  rcases apart with ha | hb
  · rw [ha, mul_zero] at left
    exact not_le_of_gt (mul_pos hp hx) left
  · rw [hb, mul_zero] at right
    exact not_le_of_gt (mul_pos hp hy) right

/-- An injection from tests each having a private row to physical rows. -/
theorem exclusive {I P : Type} [Fintype I] [Fintype P] (live : P → I → Prop)
    (one : ∀ p, ∃ i, live p i ∧ ∀ q, live q i → q = p) :
    Fintype.card P ≤ Fintype.card I := by
  choose f hf using one
  apply Fintype.card_le_of_injective f
  intro p q h
  exact (hf q).2 p (by rw [← h]; exact (hf p).1)

#print axioms winnerMix
#print axioms allLive
#print axioms noPart
#print axioms exclusive
end PartnerMidpoints
