import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Dictionary
open Finset
noncomputable section
variable {I R T B : Type*} [Fintype I] [Fintype R] [Fintype T] [Fintype B]
    [DecidableEq I] [DecidableEq R]

def hits (L : I → Finset R) (x : I → R) : ℕ :=
  (univ.filter fun i => x i ∈ L i).card

/-- Count all hidden addresses, without assuming independence after a report. -/
theorem moment (L : I → Finset R) (c : ℝ) (hc : 1 ≤ c)
    (short : ∀ i, c * (L i).card ≤ Fintype.card R) :
    ∑ x, c ^ hits L x ≤ (2 * (Fintype.card R : ℝ)) ^ Fintype.card I := by
  let f (i : I) (r : R) := if r ∈ L i then c else 1
  have mass (i : I) : ∑ r, f i r ≤ 2 * Fintype.card R := by
    have aux : ∑ r, f i r ≤ ∑ r : R, (1 + (if r ∈ L i then c else 0)) := by
      apply sum_le_sum
      intro r _
      unfold f
      split <;> linarith
    have eq : univ.filter (fun r => r ∈ L i) = L i := by ext; simp
    rw [sum_add_distrib, ← sum_filter, eq, sum_const, sum_const] at aux
    simp only [nsmul_eq_mul, mul_one, card_univ] at aux
    linarith only [aux, short i]
  have same (x : I → R) : c ^ hits L x = ∏ i, f i (x i) := by
    unfold hits
    rw [← prod_const, prod_filter]
  simp_rw [same]
  rw [← Fintype.prod_sum (κ := fun _ : I => R) f]
  have nneg (i : I) : 0 ≤ ∑ r, f i r :=
    sum_nonneg (fun r _ => by unfold f; split <;> linarith)
  simpa using prod_le_prod (s := univ) (fun i _ => nneg i) (fun i _ => mass i)

/-- For fixed side information, x is a placement row, t is the common
decoy set and b is a possible report. Only the product atom cap on p is
assumed. Even an oracle choosing b after seeing x and t is covered. -/
theorem dictionary (L : T → B → I → Finset R) (c : ℝ) (hc : 1 ≤ c)
    (short : ∀ t b i, c * (L t b i).card ≤ Fintype.card R)
    (p : T → (I → R) → ℝ) (d : ℝ) (hd : 0 ≤ d)
    (cap : ∀ t x, p t x ≤ d) (k : ℕ)
    (event : T → (I → R) → Prop) [∀ t, DecidablePred (event t)]
    (witness : ∀ t x, event t x → ∃ b, k ≤ hits (L t b) x) :
    c^k * (∑ t, ∑ x, if event t x then p t x else 0) ≤
      Fintype.card T * (Fintype.card B *
        (d * (2 * (Fintype.card R : ℝ)) ^ Fintype.card I)) := by
  let w (t : T) (b : B) (x : I → R) := d * c ^ hits (L t b) x
  have pos : 0 ≤ c := by linarith only [hc]
  have nz (t : T) (b : B) (x : I → R) : 0 ≤ w t b x :=
    mul_nonneg hd (pow_nonneg pos _)
  have each (t : T) (x : I → R) :
      c^k * (if event t x then p t x else 0) ≤ ∑ b, w t b x := by
    split
    · rename_i h
      obtain ⟨b, hb⟩ := witness t x h
      refine le_trans ?_ (single_le_sum (f := fun a => w t a x)
        (fun a _ => nz t a x) (mem_univ b))
      rw [mul_comm]
      exact le_trans (mul_le_mul_of_nonneg_right (cap t x) (pow_nonneg pos _))
        (mul_le_mul_of_nonneg_left (pow_le_pow_right₀ hc hb) hd)
    · rw [mul_zero]
      exact sum_nonneg fun b _ => nz t b x
  have one (t : T) (b : B) : ∑ x, w t b x ≤
      d * (2 * (Fintype.card R : ℝ)) ^ Fintype.card I := by
    unfold w
    rw [← mul_sum]
    exact mul_le_mul_of_nonneg_left (moment _ c hc (short t b)) hd
  have many (t : T) :
      c^k * (∑ x, if event t x then p t x else 0) ≤
        Fintype.card B * (d * (2 * (Fintype.card R : ℝ)) ^ Fintype.card I) := by
    rw [mul_sum]
    refine le_trans (sum_le_sum (fun x _ => each t x)) ?_
    rw [sum_comm]
    simpa using sum_le_sum (s := univ) (fun b _ => one t b)
  rw [mul_sum]
  simpa using sum_le_sum (s := univ) (fun t _ => many t)

#print axioms moment
#print axioms dictionary
end
end Dictionary
