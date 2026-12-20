import Mathlib.Tactic.Linarith
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic

namespace SliceOrbit
open Finset

/-- Closing the four directed differences when the total increment vanishes. -/
theorem cycle {G : Type} [AddCommGroup G] (F : G → ℝ)
    (y a b c d : G) (zero : a+b+c+d=0) :
    (F (y+a) - F y) +
    (F (y+a+b) - F (y+a)) +
    (F (y+a+b+c) - F (y+a+b)) +
    (F (y+a+b+c+d) - F (y+a+b+c)) = 0 := by
  have h : y+a+b+c+d = y := by
    rw [add_assoc y a, add_assoc y, add_assoc y, zero, add_zero]
  rw [h]
  linarith

/-- The mean total contrast is small if each component increment
changes little in mean on translating into a closed path. -/
theorem box {X : Type} (S : Finset X) (U V : Fin 4 → X → ℝ)
    (gap err : ℝ)
    (step : ∀ x ∈ S, gap ≤ ∑ i, U i x)
    (path : ∀ x ∈ S, ∑ i, V i x = 0)
    (translate : ∀ i, ∑ x ∈ S, U i x ≤ (∑ x ∈ S, V i x) + err) :
    (S.card : ℝ)*gap ≤ 4*err := by
  have a := sum_le_sum step
  rw [sum_const, nsmul_eq_mul, sum_comm] at a
  have b := sum_le_sum (s:=univ) fun i _ => translate i
  rw [sum_add_distrib, sum_comm (s:=univ) (t:=S) (f:=V),
       sum_eq_zero path, sum_const, card_univ, Fintype.card_fin,
       nsmul_eq_mul, zero_add] at b
  norm_num at b
  exact a.trans b

#print axioms cycle
#print axioms box
end SliceOrbit

namespace SliceOrbit

/-- Re-evaluation after toggling the first bit and increasing the
translation index preserves the measurement at arbitrary precision. -/
theorem translate (k : ℕ) (x d : Fin k → ℝ) (l : ℕ)
    {T : Type} (record : (Fin k → ℝ) → T) :
    record (fun j => x j + d j - (↑(l+1:ℕ):ℝ)*d j) =
      record (fun j => x j - l*d j) := by
  congr 1
  funext j
  rw [Nat.cast_succ, add_mul, one_mul]
  linarith

#print axioms translate
end SliceOrbit
