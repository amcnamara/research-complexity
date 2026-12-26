import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace HallDecode
open Finset

variable {ι α : Type}

/-- The loss from excluding any prescribed set of occupied columns in (9).
    The weights may already include restriction to a panel. -/
theorem avoidColumns [DecidableEq α]
    (I : Finset ι) (V : ι → Finset α) (p : ι → ℝ)
    (hp : ∀ i ∈ I, 0 ≤ p i) (b : ℝ) (T : Finset α)
    (marg : ∀ x ∈ T, ∑ i ∈ I, (if x ∈ V i then p i else 0) ≤ b) :
    (∑ i ∈ I, p i) - T.card * b ≤
      ∑ i ∈ I, (if Disjoint T (V i) then p i else 0) := by
  induction T using Finset.induction_on with
  | empty => simp
  | @insert x T hx ih =>
    have prev := ih (fun y hy => marg y (mem_insert_of_mem hy))
    have loss := marg x (mem_insert_self x T)
    have step : (∑ i ∈ I, (if Disjoint T (V i) then p i else 0)) ≤
        (∑ i ∈ I, (if Disjoint (insert x T) (V i) then p i else 0)) +
        (∑ i ∈ I, (if x ∈ V i then p i else 0)) := by
      rw [← sum_add_distrib]
      apply sum_le_sum
      intro i hi
      by_cases h : x ∈ V i
      · simp only [h, if_true]
        split <;> split <;> linarith [hp i hi]
      · have equiv : Disjoint (insert x T) (V i) ↔ Disjoint T (V i) := by
          simp [disjoint_insert_left, h]
        simp [equiv, h]
    rw [card_insert_of_not_mem hx, Nat.cast_add, Nat.cast_one]
    linarith

/-- If every position of a random list of disjoint panels is good with
    probability greater than half, one list has more than half good.
    This step does not use independence of the positions. -/
theorem manyGood (I : Finset ι) (p : ι → ℝ) (good : ι → ℕ → ℝ) (t : ℕ)
    (hp : ∀ i ∈ I, 0 ≤ p i) (mass : ∑ i ∈ I, p i = 1) (ht : 0 < t)
    (marg : ∀ j < 2*t, (1:ℝ)/2 < ∑ i ∈ I, p i * good i j) :
    ∃ i ∈ I, (t : ℝ) < ∑ j ∈ range (2*t), good i j := by
  by_contra! bad
  have A : ∑ j ∈ range (2*t), (1:ℝ)/2 <
      ∑ j ∈ range (2*t), ∑ i ∈ I, p i * good i j :=
    sum_lt_sum_of_nonempty (nonempty_range_iff.mpr (by omega))
      (fun j hj => marg j (mem_range.mp hj))
  rw [sum_comm, sum_const, card_range, nsmul_eq_mul] at A
  have B : (∑ i ∈ I, ∑ j ∈ range (2*t), p i * good i j) ≤ ∑ i ∈ I, p i * t := by
    apply sum_le_sum
    intro i hi
    rw [← mul_sum]
    exact mul_le_mul_of_nonneg_left (bad i hi) (hp i hi)
  rw [← sum_mul, mass] at B
  push_cast at A
  linarith

def fall (r : ℕ → ℕ) (i : ℕ) : ℝ := if r (i+1) < r i then 1 else 0

/-- Count strict decreases along any one history. -/
theorem countFalls (r : ℕ → ℕ) (t : ℕ) (dec : ∀ i < t, r (i+1) ≤ r i) :
    (∑ i ∈ range t, fall r i) + r t ≤ (r 0 : ℝ) := by
  induction t with
  | zero => simp
  | succ t ih =>
    have prev := ih (fun i hi => dec i (by omega))
    have step : fall r t + r (t+1) ≤ (r t : ℝ) := by
      unfold fall
      split
      · exact_mod_cast (show 1 + r (t+1) ≤ r t by omega)
      · simpa using (Nat.cast_le (α := ℝ) |>.mpr (dec t (by omega)))
    rw [sum_range_succ]
    linarith

/-- Inequality (15) uses a step without a drop when there are R possible
    ranks and R steps. Hits are odd comparisons on injection tests. -/
theorem hit (r : ℕ → ℕ) (R : ℕ) (rank : r 0 < R)
    (dec : ∀ i < R, r (i+1) ≤ r i) (passed : ℕ → Prop)
    (same : ∀ i < R, r (i+1) = r i → passed i) :
    ∃ i < R, passed i := by
  by_contra! bad
  have h : ∑ i ∈ range R, fall r i = (R : ℝ) := by
    calc
      _ = ∑ _i ∈ range R, (1:ℝ) := by
        refine sum_congr rfl ?_
        intro i hi
        have hlt := mem_range.mp hi
        have ne : r (i+1) ≠ r i := fun he => bad i hlt (same i hlt he)
        simp [fall, lt_of_le_of_ne (dec i hlt) ne]
      _ = _ := by simp
  have step := countFalls r R dec
  have hR : (r 0 : ℝ) < R := by exact_mod_cast rank
  linarith [show (0:ℝ) ≤ r R from Nat.cast_nonneg _]

/-- Last averaging step in (17). Histories and draws can be correlated
    within a single index. The hypotheses concern their common weights. -/
theorem noRecovery (I : Finset ι) (p : ι → ℝ) (r : ι → ℕ → ℕ) (R : ℕ)
    (hp : ∀ i ∈ I, 0 ≤ p i) (mass : ∑ i ∈ I, p i = 1)
    (rank : ∀ i ∈ I, r i 0 < R) (dec : ∀ i ∈ I, ∀ j < 4*R, r i (j+1) ≤ r i j)
    (yes testYes testNo errNo : ℕ → ℝ)
    (complete : ∀ j < 4*R, 2/3 ≤ yes j)
    (sound : ∀ j < 4*R, errNo j ≤ 1/3)
    (compare : ∀ j < 4*R, testYes j - testNo j ≤ 1/12)
    (negative : ∀ j < 4*R, testNo j ≤ errNo j)
    (positive : ∀ j < 4*R, yes j ≤ testYes j + ∑ i ∈ I, p i * fall (r i) j) :
    False := by
  have A : ∑ j ∈ range (4*R), (1:ℝ)/4 ≤
      ∑ j ∈ range (4*R), ∑ i ∈ I, p i * fall (r i) j := by
    apply sum_le_sum
    intro j hj
    have ht := mem_range.mp hj
    linarith [complete j ht, sound j ht, compare j ht, negative j ht, positive j ht]
  rw [sum_comm, sum_const, card_range, nsmul_eq_mul] at A
  have B : (∑ i ∈ I, ∑ j ∈ range (4*R), p i * fall (r i) j) ≤
      ∑ i ∈ I, p i * ((R:ℝ) - 1) := by
    apply sum_le_sum
    intro i hi
    rw [← mul_sum]
    apply mul_le_mul_of_nonneg_left _ (hp i hi)
    have upper : (r i 0 : ℝ) + 1 ≤ R := by exact_mod_cast rank i hi
    linarith [countFalls (r i) (4*R) (dec i hi),
              show (0:ℝ) ≤ r i (4*R) from Nat.cast_nonneg _]
  rw [← sum_mul, mass] at B
  push_cast at A
  linarith

/-- A coordinate is reconstructed at the known sum of ranks in (19). -/
theorem coordinate (w r u c y : ℕ) (bound : r ≤ w) (bit : y ≤ 1)
    (total : c = r + u) :
    (∃ a ≤ w, 2*a+1 ≤ 2*r+y ∧ c ≤ a+u) ↔ y = 1 := by
  constructor
  · rintro ⟨a, _, _, _⟩
    omega
  · intro _
    exact ⟨r, bound, by omega, by omega⟩

/-- Weight clips are increasing in the underlying increasing answer and
    weight. In particular these messages can cross a block boundary. -/
def clip (u v z : ℕ) (y : Prop) : Prop := v < z ∨ (u ≤ z ∧ y)

theorem clipMono {u v x z : ℕ} {y t : Prop} (hz : x ≤ z) (ht : y → t) :
    clip u v x y → clip u v z t := by
  rintro (hi | ⟨h, f⟩)
  · exact Or.inl (lt_of_lt_of_le hi hz)
  · exact Or.inr ⟨le_trans h hz, ht f⟩

/-- The local one-NOT merge, including weights outside both children. -/
theorem merge (u v c z : ℕ) (y : Prop) (split₁ : u < c) (split₂ : c ≤ v) :
    ((clip u (c-1) z y ∧ ¬ c ≤ z) ∨ (clip c v z y ∧ c ≤ z)) ↔ clip u v z y := by
  unfold clip
  by_cases h : y <;> simp [h] <;> omega

/-- Clipping a high rank at an all-true tail preserves the translated
    even and odd cuts used in (20). -/
theorem shiftCuts (r c w y j : ℕ) (lo : c ≤ r)
    (tail : c+w < r → y = 1) (thresh : j ≤ 2*w+1) :
    (2*c+j ≤ 2*r+y ↔ j ≤ 2*min (r-c) w+y) := by
  omega

/-- The row-by-row charge for a disjoint OR with hard restrictions. -/
theorem rankCost (r : ℕ → ℕ) (M W Q : ℕ) (cap : r M < Q)
    (gain : ∀ i < M, r i + W ≤ r (i+1)) : 1 + M*W ≤ Q := by
  have lower : ∀ m ≤ M, m*W ≤ r m := by
    intro m
    induction m with
    | zero => simp
    | succ m ih =>
      intro hm
      rw [Nat.succ_mul]
      exact le_trans (Nat.add_le_add_right (ih (by omega)) W) (gain m hm)
  have := lower M (by omega)
  omega

#print axioms clipMono
#print axioms merge
#print axioms shiftCuts
#print axioms rankCost
#print axioms avoidColumns
#print axioms manyGood
#print axioms countFalls
#print axioms hit
#print axioms noRecovery
#print axioms coordinate
end HallDecode
