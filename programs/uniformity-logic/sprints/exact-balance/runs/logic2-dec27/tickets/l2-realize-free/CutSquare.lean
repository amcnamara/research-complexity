import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Centred squares from the two cuts. All masses use the same retained
observation. There is no positivity hypothesis on a whole moment matrix. -/
namespace CutSquare
open Finset

/-- Cost three for the bad-root count. ha is the partial vertical cut,
hs is the partition of starts and hv, hh are the missing-step counts. -/
theorem charge (d a u f s h t hf nv ng nh ix b0 b1 : ℝ)
    (hd : d = a + u + 2 * f)
    (ha : t = a - hf + ng) (hs : s = t - ix + b0 + b1)
    (hv : nv = h) (hh : nh = h) :
    d - s = u + (2 * f - 3 * h) + hf + (nv - ng) +
        ix + (nh - b0) + (h - b1) := by
  linarith

variable {ι κ τ : Type} [Fintype ι] [Fintype κ] [Fintype τ]

/-- After retaining a second event, every alternate arc in the
average costs at least two units before subtracting the remote cut. -/
theorem alternate (w cover : ι → ℝ) (d : ℝ)
    (norm : ∑ i, w i = 1) (pos : ∀ i, 0 ≤ w i)
    (budget : ∑ i, w i * cover i ≤ 1 / 4)
    (two : ∀ i, 2 ≤ d + cover i) : 3 / 4 ≤ d - 1 := by
  have h : ∑ i, w i * 2 ≤ ∑ i, w i * (d + cover i) :=
    sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (two i) (pos i)
  simp only [mul_add, sum_add_distrib, ← sum_mul, norm, one_mul] at h
  linarith

/-- Terms indexed by ι, κ, τ are those of D-1, R, Z respectively.
The two tested identities use the same arrays on the overlaps.
Only products of Z terms are required to be nonnegative here. -/
theorem twoCuts
    (r : κ → ℝ) (z : τ → ℝ)
    (dd : ι → ι → ℝ) (dr : ι → κ → ℝ) (dz : ι → τ → ℝ)
    (rz : κ → τ → ℝ) (zz : τ → τ → ℝ)
    (testD : ∀ i, ∑ j, dd i j = (∑ a, dr i a) - ∑ b, dz i b)
    (testZ : ∀ b, ∑ i, dz i b = (∑ a, rz a b) - ∑ c, zz b c)
    (cheap : ∀ a, ∑ b, rz a b ≤ 1 / 4 * r a)
    (extra : ∀ a, 3 / 4 * r a ≤ ∑ i, dr i a)
    (hz : ∀ b, 0 ≤ z b) (hzz : ∀ b c, 0 ≤ zz b c) :
    1 / 2 * ((∑ a, r a) - ∑ b, z b) ≤ ∑ i, ∑ j, dd i j := by
  have lo := sum_le_sum (s := univ) (fun a _ => extra a)
  have hi := sum_le_sum (s := univ) (fun a _ => cheap a)
  rw [← mul_sum] at lo hi
  have vz : 0 ≤ ∑ b, z b := sum_nonneg fun b _ => hz b
  have vzz : 0 ≤ ∑ b, ∑ c, zz b c :=
    sum_nonneg fun b _ => sum_nonneg fun c _ => hzz b c
  have cross : ∑ i, ∑ b, dz i b = (∑ a, ∑ b, rz a b) - ∑ b, ∑ c, zz b c := by
    rw [sum_comm]
    simp_rw [testZ]
    rw [sum_sub_distrib, sum_comm (f := fun b a => rz a b)]
  simp_rw [testD]
  rw [sum_sub_distrib, cross, sum_comm (f := dr)]
  linarith

/-- A short complete order gives the same target by a unary test. -/
theorem short (d : ι → ℝ) (dd : ι → ι → ℝ)
    (nonneg : ∀ i, 0 ≤ d i) (heavy : ∀ i, 3 * d i ≤ ∑ j, dd i j) :
    1 / 2 * ((∑ i, d i) - 1) ≤ (∑ i, ∑ j, dd i j) - 2 * (∑ i, d i) + 1 := by
  have a : 0 ≤ ∑ i, d i := sum_nonneg fun i _ => nonneg i
  have b := sum_le_sum (s := univ) (fun i _ => heavy i)
  rw [← mul_sum] at b
  linarith

/-- Combine the conditional lower bound with the incidence calculation. -/
theorem split (p q delta : ℝ) (ident : p = q + delta)
    (bound : 1 / 2 * delta ≤ q) : p ≤ 3 * q := by
  linarith

end CutSquare

#print axioms CutSquare.charge
#print axioms CutSquare.alternate
#print axioms CutSquare.twoCuts
#print axioms CutSquare.short
#print axioms CutSquare.split
