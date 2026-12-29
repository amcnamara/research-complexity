import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Tactic.Linarith

namespace PaddingPalette
open Finset Fintype

variable {W R : Type} [Fintype W] [Fintype R] {l d : ℕ}

theorem row (f : W → Fin l) : card W ^ 2 ≤
    l * ∑ w : W, ∑ x : W, (if f w = f x then 1 else 0 : ℕ) := by
  let a (i : Fin l) (w : W) := if f w = i then 1 else (0 : ℕ)
  have t : ∑ i, (∑ w, a i w) = card W := by
    rw [sum_comm]
    simp [a]
  have q : ∑ i, (∑ w, a i w)^2 = ∑ w : W, ∑ x : W,
      (if f w = f x then 1 else 0 : ℕ) := by
    simp_rw [sq, sum_mul, mul_sum]
    rw [sum_comm]
    refine sum_congr rfl fun w _ => ?_
    rw [sum_comm]
    refine sum_congr rfl fun x _ => ?_
    simp [a, ite_mul, eq_comm]
  have c : (∑ i, (∑ w, a i w))^2 ≤
      (univ : Finset (Fin l)).card * ∑ i, (∑ w, a i w)^2 := sq_sum_le_card_mul_sum_sq
  simpa only [t, q, card_univ, Fintype.card_fin] using c

theorem arithmetic {h t : ℕ} (hp : 0 < h) (spread : 2*l*d ≤ h)
    (bound : h * t^2 ≤ l * (t * (h + t*d))) : t ≤ 2*l := by
  by_contra! hb
  have ht : 0 < t := by omega
  linarith only [bound, Nat.mul_le_mul_right (t^2) spread,
    Nat.mul_lt_mul_of_pos_left hb (show 0 < h*t from Nat.mul_pos hp ht)]

/- W indexes the list entries meeting one restriction. R indexes its rows.
   Compression to Fin l is injective on the allowed symbols in each row. -/
theorem hits [DecidableEq W] (f : W → R → Fin l)
    (hp : 0 < card R) (spread : 2*l*d ≤ card R)
    (agree : ∀ w x, w ≠ x → (∑ r, (if f w r = f x r then 1 else 0 : ℕ)) ≤ d) :
    card W ≤ 2*l := by
  let a (r : R) (w x : W) := if f w r = f x r then 1 else (0 : ℕ)
  have upper (w : W) : ∑ r, ∑ x, a r w x ≤ card R + card W*d := by
    rw [sum_comm]
    calc
      _ ≤ ∑ x : W, ((if w = x then card R else 0) + d) := by
        refine sum_le_sum fun x _ => ?_
        by_cases he : w = x
        · subst x
          simp [a]
        · simpa [he, a] using agree w x he
      _ = _ := by simp [sum_add_distrib]
  apply arithmetic hp spread
  calc
    _ = ∑ _r : R, card W ^ 2 := by simp
    _ ≤ ∑ r : R, l * ∑ w, ∑ x, a r w x :=
      sum_le_sum fun r _ => row (fun w => f w r)
    _ = l * ∑ w, ∑ r, ∑ x, a r w x := by rw [← mul_sum, sum_comm]
    _ ≤ l * ∑ _w : W, (card R + card W*d) :=
      Nat.mul_le_mul_left _ (sum_le_sum fun w _ => upper w)
    _ = _ := by simp

end PaddingPalette
#print axioms PaddingPalette.row
#print axioms PaddingPalette.hits
