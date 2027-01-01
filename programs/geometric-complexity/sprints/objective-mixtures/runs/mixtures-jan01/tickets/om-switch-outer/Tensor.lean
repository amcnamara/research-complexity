import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace SwitchTensor
open Finset

theorem splitSelector {E : Type} [Fintype E] [DecidableEq E]
    (r : ℝ) (h : E → ℝ) (t : E) :
    r * h t = ∑ a : E, r * h a * (if a = t then 1 else 0) := by
  simp

theorem restrictRows {U Z T I : Type} [Fintype I]
    (D : U → Z → T → ℝ) (e : ℝ)
    (A : U → T → I → ℝ) (B : Z → I → ℝ)
    (row : U → T) (h : ∀ u z t, D u z t - e = ∑ i, A u t i * B z i) :
    ∀ u z, D u z (row u) - e = ∑ i, A u (row u) i * B z i := by
  exact fun u z => h u z _

theorem contact {I : Type} [Fintype I] (a v : I → ℝ) (c x y e : ℝ)
    (ha : ∀ i, 0 ≤ a i) (hv : ∀ i, 0 ≤ v i) (he : 0 < e)
    (h : y - 2*c*x + c^2 - e = ∑ i, a i * v i)
    (hx : x = c) (hy : y = c^2) : False := by
  have hsum := sum_nonneg (s := (univ : Finset I))
    (fun i _ => mul_nonneg (ha i) (hv i))
  rw [hx, hy] at h
  linarith

theorem thirdGrouping (m d : ℝ) (hm : 1 ≤ m) (hd : 0 ≤ d-m) :
    d-1 = (d-m)+(m-1) ∧ 0 ≤ d-m ∧ 0 ≤ m-1 :=
  ⟨by linarith, hd, by linarith⟩

#print axioms splitSelector
#print axioms restrictRows
#print axioms contact
#print axioms thirdGrouping
end SwitchTensor
