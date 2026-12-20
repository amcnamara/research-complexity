import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Pi

namespace OddReplica
open Finset
variable {I : Type} [Fintype I] [DecidableEq I]

def flip (j : I) (σ : I → Bool) (i : I) : Bool :=
  if i = j then !(σ i) else σ i

omit [Fintype I] in
lemma twice (j : I) (σ : I → Bool) : flip j (flip j σ) = σ := by
  funext i
  by_cases h : i = j <;> simp [flip, h]

def sgn (b : Bool) : ℝ := if b then -1 else 1
def parity (σ : I → Bool) : ℝ := ∏ i, sgn (σ i)

lemma flipped (j : I) (σ : I → Bool) : parity (flip j σ) = -parity σ := by
  unfold parity
  rw [← prod_erase_mul _ _ (mem_univ j), ← prod_erase_mul univ (fun i => sgn (σ i)) (mem_univ j)]
  have h : (∏ i ∈ univ.erase j, sgn (flip j σ i)) = ∏ i ∈ univ.erase j, sgn (σ i) := by
    apply prod_congr rfl
    intro i hi
    simp [flip, (mem_erase.mp hi).1]
  rw [h]
  cases hs : σ j <;> simp [flip, hs, sgn]

/-- A term that uses fewer than all the signs cancels in (9). -/
theorem cancel (S : Finset I) (hs : S.card < Fintype.card I)
    (f : (I → Bool) → ℝ)
    (dep : ∀ σ τ, (∀ i ∈ S, σ i = τ i) → f σ = f τ) :
    ∑ σ, parity σ * f σ = 0 := by
  have miss : ∃ j : I, j ∉ S := by
    by_contra hx
    have he : S = univ := by
      apply eq_univ_of_forall
      intro j
      by_contra hj
      exact hx ⟨j,hj⟩
    simp [he] at hs
  obtain ⟨j, hj⟩ := miss
  let e : Equiv.Perm (I → Bool) := ⟨flip j, flip j, twice j, twice j⟩
  have hx (σ : I → Bool) : parity (e σ) * f (e σ) = -(parity σ * f σ) := by
    change parity (flip j σ) * f (flip j σ) = _
    rw [flipped, dep (flip j σ) σ, neg_mul]
    intro i hi
    have hij : i ≠ j := by
      intro h
      exact hj (h ▸ hi)
    simp [flip, hij]
  have step : (∑ σ, parity σ * f σ) = -∑ σ, parity σ * f σ := by
    calc
      _ = ∑ σ, parity (e σ) * f (e σ) := (Equiv.sum_comp e (fun σ => parity σ * f σ)).symm
      _ = _ := by simp_rw [hx, sum_neg_distrib]
  linarith

/-- The signs from the pulled-back differences cancel the signed weight exactly. -/
theorem unsigned (f : (I → Bool) → ℝ) :
    ∑ σ, parity σ * (parity σ * f σ) = ∑ σ, f σ := by
  apply sum_congr rfl
  intro σ _
  rw [← mul_assoc]
  unfold parity
  rw [← prod_mul_distrib]
  have h (i : I) : sgn (σ i) * sgn (σ i) = 1 := by cases σ i <;> simp [sgn]
  simp [h]

/-- Two realizations differing in only one summand. -/
theorem redraw (x y z e : ℝ) (a : |x + z| ≤ e) (b : |y + z| ≤ e) :
    |x - y| ≤ 2 * e := by
  rw [abs_le] at *
  constructor <;> linarith

#print axioms cancel
#print axioms unsigned
#print axioms redraw
end OddReplica
