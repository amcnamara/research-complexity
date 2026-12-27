import Allocation
import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.Prod

/- Given normalized gates, build nonnegative row and column functions
   indexed by precisely four labels per node except two at the output. -/
namespace ShiftCheck
open Finset
noncomputable section

variable {I : Type} [Fintype I]

def spin (v : ℝ) : ℝ := 2*v-1

def score (w : I → I → ℝ) (bias z : I → ℝ) (i : I) : ℝ :=
  bias i + ∑ j, w i j * z j

structure Trace (w : I → I → ℝ) (bias : I → ℝ) (level : I → ℕ)
    (z : I → ℝ) : Prop where
  bits : ∀ i, z i = 0 ∨ z i = 1
  gap : ∀ i, level i ≠ 0 → 1 ≤ spin (z i) * score w bias z i

def reserve (w : I → I → ℝ) (bias : I → ℝ) (level : I → ℕ)
    (q z : I → ℝ) (i : I) : ℝ :=
  if level i = 0 then (1 - q i) / 2
  else q i * (spin (z i) * score w bias z i - 1 / 2)

def arc (w : I → I → ℝ) (q z : I → ℝ) (i j : I) : ℝ :=
  q j / 2 * (|w j i| - w j i * spin (z i) * spin (z j))

def price (w : I → I → ℝ) (bias : I → ℝ) (level : I → ℕ)
    (q z : I → ℝ) (i : I) : ℝ :=
  reserve w bias level q z i + ∑ j, arc w q z i j

variable {w : I → I → ℝ} {bias q x y : I → ℝ} {level : I → ℕ}

theorem price_nonneg (hx : Trace w bias level x) (pos : ∀ i, 0 ≤ q i)
    (total : (∑ i, if level i = 0 then q i else 0) ≤ 1) (i : I) :
    0 ≤ price w bias level q x i := by
  apply add_nonneg
  · unfold reserve
    split
    · next h =>
        have sub : q i ≤ 1 := by
          have sub' := (single_le_sum (f := fun a => if level a = 0 then q a else 0)
            (fun a _ => by dsimp only; split <;> first | exact pos a | exact le_rfl) (mem_univ i)).trans total
          simpa only [if_pos h] using sub'
        linarith
    · next h => exact mul_nonneg (pos i) (by linarith [hx.gap i h])
  · apply sum_nonneg
    intro j _
    refine mul_nonneg (div_nonneg (pos j) (by norm_num)) ?_
    rcases hx.bits i with hi|hi <;> rcases hx.bits j with hj|hj <;>
      simp only [spin, hi, hj] <;> linarith [le_abs_self (w j i), neg_le_abs (w j i)]

def cross (w : I → I → ℝ) (q x y : I → ℝ) (i j : I) : ℝ :=
  q i * (x i - y i) * (w i j * (x j - y j))

def primary (level : I → ℕ) (x y : I → ℝ) (i : I) : ℝ :=
  if level i = 0 then (x i-y i)^2 else 0

theorem reserve_eq (hx : Trace w bias level x) (hy : Trace w bias level y)
    (dag : ∀ j i, w j i ≠ 0 → level i < level j) (q : I → ℝ) (i : I) :
    (x i-y i)^2 * (reserve w bias level q x i + reserve w bias level q y i) =
      primary level x y i - q i * (x i-y i)^2 + ∑ j, cross w q x y i j := by
  by_cases h : level i = 0
  · have zero (j : I) : w i j = 0 := by
      by_contra hn
      have := dag i j hn
      omega
    simp [reserve, primary, h, cross, zero]
    ring
  · have lin : (∑ j, cross w q x y i j) =
        q i * (x i-y i) * (score w bias x i - score w bias y i) := by
      simp only [cross, score, add_sub_add_left_eq_sub, ← sum_sub_distrib, ← mul_sub, mul_sum]
    rw [lin]
    rcases hx.bits i with ha|ha <;> rcases hy.bits i with hb|hb <;>
      simp only [reserve, primary, h, if_false, spin, ha, hb] <;> ring

theorem arc_eq (hx : Trace w bias level x) (hy : Trace w bias level y)
    (q : I → ℝ) (i j : I) :
    (x i-y i)^2 * (arc w q x i j + arc w q y i j) =
      |w j i| * q j * (x i-y i)^2 - cross w q x y j i := by
  rcases hx.bits i with ha|ha <;> rcases hy.bits i with hb|hb <;>
    simp only [arc, cross, spin, ha, hb] <;> ring

variable [DecidableEq I] {o : I} {ε : ℝ}

theorem balance (hx : Trace w bias level x) (hy : Trace w bias level y)
    (dag : ∀ j i, w j i ≠ 0 → level i < level j)
    (fix : ∀ i, q i = (if i = o then ε else 0) + ∑ j, |w j i| * q j)
    (yes : x o = 1) (no : y o = 0) :
    (∑ i, (x i-y i)^2 * (price w bias level q x i + price w bias level q y i)) =
      (∑ i, primary level x y i) - ε := by
  have node (i : I) :
      (x i-y i)^2 * (price w bias level q x i + price w bias level q y i) =
      primary level x y i - (if i = o then ε else 0) * (x i-y i)^2 +
        (∑ j, cross w q x y i j) - ∑ j, cross w q x y j i := by
    unfold price
    rw [add_add_add_comm, mul_add, reserve_eq hx hy dag, ← sum_add_distrib, mul_sum]
    simp_rw [arc_eq hx hy q i]
    rw [sum_sub_distrib, ← sum_mul]
    linear_combination -(x i - y i)^2 * fix i
  simp_rw [node]
  have rev : (∑ i, ∑ j, cross w q x y j i) = ∑ i, ∑ j, cross w q x y i j := sum_comm
  simp only [sum_sub_distrib, sum_add_distrib, rev, add_sub_cancel_right]
  simp [ite_mul, yes, no]

abbrev Label (I : Type) := I × Bool × Bool

def others (o : I) : Finset (Label I) :=
  (univ.erase o) ×ˢ (univ ×ˢ univ)

def lastTwo (o : I) : Finset (Label I) := {o} ×ˢ ({true} ×ˢ univ)

theorem disjoint (o : I) : Disjoint (others o) (lastTwo o) := by
  apply disjoint_left.mpr
  rintro ⟨i, a, b⟩
  by_cases eq : i = o <;> simp [others, lastTwo, eq]

theorem count (o : I) :
    (others o ∪ lastTwo o).card = 4 * Fintype.card I - 2 := by
  have : 0 < Fintype.card I := Fintype.card_pos_iff.mpr ⟨o⟩
  rw [card_union_of_disjoint (disjoint o)]
  simp [others, lastTwo, card_product, card_erase_of_mem (mem_univ o)]
  omega

def pick (a : Bool) (z : ℝ) : ℝ := if a then z else 1-z

def row (x s : I → ℝ) (l : Label I) :=
  pick l.2.1 (x l.1) * (if l.2.2 then s l.1 else 1)

def col (y t : I → ℝ) (l : Label I) :=
  pick (!l.2.1) (y l.1) * (if l.2.2 then 1 else t l.1)

theorem pick_nonneg {z : ℝ} (hz : z = 0 ∨ z = 1) (a : Bool) : 0 ≤ pick a z := by
  cases a <;> rcases hz with h|h <;> simp [pick, h]

theorem sum_products (hx : ∀ i, x i = 0 ∨ x i = 1) (hy : ∀ i, y i = 0 ∨ y i = 1)
    (yes : x o = 1) (no : y o = 0) (s t : I → ℝ) :
    (∑ l ∈ others o ∪ lastTwo o, row x s l * col y t l) =
      ∑ i, (x i-y i)^2 * (s i + t i) := by
  rw [sum_union (disjoint o), ← sum_erase_add _ _ (mem_univ o)]
  unfold others lastTwo
  rw [sum_product, sum_product]
  congr 1
  · refine sum_congr rfl fun i _ => ?_
    rw [sum_product]
    rcases hx i with a|a <;> rcases hy i with b|b <;>
      simp [Fintype.sum_bool, row, col, pick, a, b]
  · simp [sum_product, Fintype.sum_bool, row, col, pick, yes, no]

/-- A formal nonnegative outer product list for any accepting and rejecting
    families of traces. The primary summands use ordinary Hamming distance.
    The hypotheses about weights and signed separation come from normalization. -/
theorem rectangle {X Y : Type} (a : X → I → ℝ) (b : Y → I → ℝ)
    (ha : ∀ u, Trace w bias level (a u)) (hb : ∀ v, Trace w bias level (b v))
    (yes : ∀ u, a u o = 1) (no : ∀ v, b v o = 0)
    (d : ℕ) (U : ℝ) (unit : 1 ≤ U) (eps : 0 ≤ ε) (cap : ε * U ^ d ≤ 1)
    (depth : ∀ i, level i ≤ d)
    (dag : ∀ j i, w j i ≠ 0 → level i < level j)
    (bound : ∀ j, ∑ i, |w j i| ≤ U) :
    ∃ (L : Finset (Label I)) (A : X → Label I → ℝ) (B : Y → Label I → ℝ),
      L.card = 4 * Fintype.card I - 2 ∧
      (∀ u l, 0 ≤ A u l) ∧ (∀ v l, 0 ≤ B v l) ∧
      ∀ u v, (∑ l ∈ L, A u l * B v l) = (∑ i, primary level (a u) (b v) i) - ε := by
  obtain ⟨q, pos, fix, total⟩ := allocate w level d o U ε unit eps cap depth dag bound
  let S := price w bias level q
  refine ⟨others o ∪ lastTwo o, fun u => row (a u) (S (a u)),
    fun v => col (b v) (S (b v)), count o, ?_, ?_, ?_⟩
  · intro u l
    refine mul_nonneg (pick_nonneg ((ha u).bits l.1) _) ?_
    split
    · exact price_nonneg (ha u) pos total _
    · exact zero_le_one
  · intro v l
    refine mul_nonneg (pick_nonneg ((hb v).bits l.1) _) ?_
    split
    · exact zero_le_one
    · exact price_nonneg (hb v) pos total _
  · intro u v
    exact (sum_products (ha u).bits (hb v).bits (yes u) (no v) _ _).trans
      (balance (ha u) (hb v) dag fix (yes u) (no v))

#print axioms price_nonneg
#print axioms balance
#print axioms count
#print axioms sum_products
#print axioms rectangle

end
end ShiftCheck
