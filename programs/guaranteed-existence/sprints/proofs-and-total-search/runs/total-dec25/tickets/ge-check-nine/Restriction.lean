import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic

/-! Count restrictions on a support fixed in advance. No joint distribution
of distinct columns or bound on their coefficients is assumed. -/

namespace SupportCheck
open Finset
abbrev Pin := Bool × Bool
abbrev Block := Option Bool × Option Bool

def width (b : Block) : ℕ :=
  b.1.isSome.toNat + b.2.isSome.toNat

def fits (m : Option Bool) (x : Bool) : Bool :=
  m.isNone || (m == some x)

def keep (b : Block) (r : Pin) : Bool :=
  fits (if r.1 then b.1 else b.2) r.2

def liftBit (r : Pin) (x : Bool) : Bool × Bool :=
  if r.1 then (r.2, xor x r.2) else (xor x r.2, r.2)

theorem section_xor (r : Pin) (x : Bool) :
    xor (liftBit r x).1 (liftBit r x).2 = x := by
  rcases r with ⟨_|_, _|_⟩ <;> cases x <;> rfl

theorem projected (b : Block) (r : Pin) :
    keep b r = true ↔ ∃ x : Bool, fits b.1 (liftBit r x).1 = true ∧
                                     fits b.2 (liftBit r x).2 = true := by
  rcases b with ⟨_|(_|_), _|(_|_)⟩ <;> rcases r with ⟨_|_, _|_⟩ <;> decide

noncomputable def mark (b : Block) (r : Pin) : ℝ := if keep b r then 1 else 0

theorem block_cost (b : Block) :
    (∑ r : Pin, mark b r) ≤ 4 * (3/4 : ℝ)^width b := by
  rw [Fintype.sum_prod_type]
  simp only [Fintype.sum_bool]
  rcases b with ⟨_|(_|_), _|(_|_)⟩ <;>
    norm_num [mark, width, keep, fits]

variable {I J : Type*} [Fintype I] [DecidableEq I] [Fintype J]

def size (b : I → Block) := ∑ i, width (b i)

noncomputable def alive (b : I → Block) (r : I → Pin) :=
  ∏ i, mark (b i) (r i)

theorem survival (b : I → Block) :
    (∑ r, alive b r) ≤ (Fintype.card (I → Pin) : ℝ) * (3/4 : ℝ)^size b := by
  have h := Fintype.prod_sum (κ := fun _ : I => Pin) (fun i r => mark (b i) r)
  unfold alive size
  rw [← h]
  calc
    _ ≤ ∏ i, 4 * (3/4 : ℝ)^width (b i) := by
      apply prod_le_prod _ (fun i _ => block_cost (b i))
      intro i _
      apply sum_nonneg
      intro j _
      unfold mark
      split <;> norm_num
    _ = _ := by
      rw [prod_mul_distrib, prod_const, card_univ, ← Finset.prod_pow_eq_pow_sum]
      simp [Fintype.card_fun, Pin]

omit [DecidableEq I] in
theorem mark_one (b : I → Block) (r : I → Pin) (h : alive b r ≠ 0) :
    alive b r = 1 := by
  apply prod_eq_one
  intro i hi
  unfold mark
  split
  · rfl
  · rename_i hn
    exfalso
    exact h (prod_eq_zero hi (show mark (b i) (r i) = 0 by simp [mark, hn]))

/-- A single choice kills all wide columns, even for overlapping supports. -/
theorem prune (b : J → I → Block) (q : ℕ) (few : (Fintype.card J : ℝ) < (4/3 : ℝ)^q) :
    ∃ r : I → Pin, ∀ j, q < size (b j) → alive (b j) r = 0 := by
  by_contra! hc
  let z (j : J) (r : I → Pin) : ℝ := if q < size (b j) then alive (b j) r else 0
  have lower (r : I → Pin) : 1 ≤ ∑ j, z j r := by
    obtain ⟨j, hj, hj'⟩ := hc r
    have e : z j r = 1 := by simp [z, hj, mark_one _ _ hj']
    rw [← e]
    refine single_le_sum (f := fun i => z i r) ?_ (mem_univ j)
    intro i _
    simp only [z, alive]
    split
    · exact prod_nonneg (fun _ _ => by unfold mark; split <;> norm_num)
    · exact le_rfl
  let R : ℝ := Fintype.card (I → Pin)
  have rp : 0 < R := by unfold R; positivity
  have upper (j : J) : (∑ r, z j r) ≤ R * (3/4 : ℝ)^q := by
    by_cases h : q < size (b j)
    · simp only [z, if_pos h]
      exact (survival (b j)).trans (mul_le_mul_of_nonneg_left
        (pow_le_pow_of_le_one (by norm_num) (by norm_num) h.le) rp.le)
    · simp only [z, if_neg h, sum_const_zero]
      positivity
  have hh : R ≤ (Fintype.card J : ℝ) * (R * (3/4 : ℝ)^q) := by
    have h := sum_le_sum (s := univ) (fun r _ => lower r)
    rw [sum_comm] at h
    simpa [R] using h.trans (sum_le_sum (s := univ) (fun j _ => upper j))
  have strict := mul_lt_mul_of_pos_right few (show 0 < R * (3/4 : ℝ)^q by positivity)
  apply (lt_irrefl R)
  refine (hh.trans_lt strict).trans_eq ?_
  rw [mul_left_comm, ← mul_pow]
  norm_num

/-- The test values are the raw functional applied to the projected cubes.
The required small-width estimate is absolute. No sign condition is used. -/
theorem alternative (b : J → I → Block) (q : ℕ) (a : J → ℝ)
    (test : (I → Pin) → J → ℝ) (B : ℝ) (pos : 0 < B)
    (normalized : ∀ r, ∑ j, a j * test r j = 1)
    (zero : ∀ r j, alive (b j) r = 0 → test r j = 0)
    (small : ∀ r j, size (b j) ≤ q → |test r j| ≤ 1 / B) :
    (4/3 : ℝ)^q ≤ Fintype.card J ∨ B ≤ ∑ j, |a j| := by
  refine or_iff_not_imp_left.mpr fun h => ?_
  obtain ⟨r, hr⟩ := prune b q (lt_of_not_ge h)
  have ht (j : J) : |test r j| ≤ 1 / B := by
    rcases le_or_gt (size (b j)) q with hq|hq
    · exact small r j hq
    · rw [zero r j (hr j hq), abs_zero]
      positivity
  have hsum : 1 ≤ (∑ j, |a j|) / B := by
    calc
      _ = |∑ j, a j * test r j| := by rw [normalized r, abs_one]
      _ ≤ ∑ j, |a j * test r j| := abs_sum_le_sum_abs _ _
      _ ≤ ∑ j, |a j| * (1 / B) := by
        apply sum_le_sum
        intro j _
        rw [abs_mul]
        exact mul_le_mul_of_nonneg_left (ht j) (abs_nonneg _)
      _ = _ := by rw [← sum_mul]; ring
  simpa using (le_div_iff₀ pos).mp hsum

#print axioms section_xor
#print axioms projected
#print axioms block_cost
#print axioms survival
#print axioms prune
#print axioms alternative

end SupportCheck
