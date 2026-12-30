import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Common thresholds without probability or integration. A layer removes
   the least positive height and preserves every pair minimum exactly. -/
open Finset
namespace Scenario
noncomputable section

variable {I J K : Type} [Fintype I] [Fintype J] [Fintype K]
variable (u v : K → J) (d : K → ℝ)

def value (a : J → ℝ) (x : J → ℝ) : ℝ :=
  (∑ j, a j * x j) + ∑ e, d e * min (x (u e)) (x (v e))

def bits (z : J → ℝ) : Prop := ∀ j, z j = 0 ∨ z j = 1

def lit (x : ℝ) : ℝ := if 0 < x then 1 else 0

def support (x : J → ℝ) : Finset J := univ.filter (fun j => 0 < x j)

private theorem split_min (x y t : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (lx : 0 < x → t ≤ x) (ly : 0 < y → t ≤ y) :
    min x y = min (x - t * lit x) (y - t * lit y) + t * min (lit x) (lit y) := by
  rcases hx.eq_or_lt with h | h
  · rw [← h, min_eq_left hy]
    rcases hy.eq_or_lt with k | k
    · rw [← k]; simp [lit]
    simp [lit, k, sub_nonneg.mpr (ly k)]
  rcases hy.eq_or_lt with k | k
  · rw [← k, min_eq_right hx]
    simp [lit, h, sub_nonneg.mpr (lx h)]
  simp [lit, h, k, min_sub_sub_right]

private theorem extract (a x : J → ℝ) (t : ℝ) (hx : ∀ j, 0 ≤ x j)
    (least : ∀ j, 0 < x j → t ≤ x j) :
    value u v d a x = value u v d a (fun j => x j - t * lit (x j)) +
      t * value u v d a (fun j => lit (x j)) := by
  unfold value
  have hpair : ∀ e, d e * min (x (u e)) (x (v e)) =
      d e * min (x (u e) - t * lit (x (u e))) (x (v e) - t * lit (x (v e))) +
      t * (d e * min (lit (x (u e))) (lit (x (v e)))) := by
    intro e
    rw [split_min _ _ t (hx _) (hx _) (least _) (least _)]
    ring
  have hsingle : ∀ j, a j * x j = a j * (x j - t * lit (x j)) + t * (a j * lit (x j)) := by
    intro j; ring
  conv_lhs =>
    lhs; arg 2; ext j; rw [hsingle]
  conv_lhs =>
    rhs; arg 2; ext e; rw [hpair]
  rw [sum_add_distrib, sum_add_distrib, ← mul_sum, ← mul_sum]
  ring

theorem threshold (a : J → ℝ) (B : ℝ)
    (cap : ∀ z, bits z → value u v d a z ≤ B)
    (w : ℝ) (x : J → ℝ) (hw : 0 ≤ w) (box : ∀ j, 0 ≤ x j ∧ x j ≤ w) :
    value u v d a x ≤ w * B := by
  classical
  suffices ∀ n : ℕ, (support x).card ≤ n → value u v d a x ≤ w * B from
    this _ le_rfl
  intro n
  induction n using Nat.strong_induction_on generalizing x w with
  | h n ih =>
    intro hcard
    by_cases ne : (support x).Nonempty
    · obtain ⟨i, hi, small⟩ := exists_min_image _ x ne
      let t := x i
      have ht : 0 < t := (mem_filter.mp hi).2
      have least (j : J) (h : 0 < x j) : t ≤ x j :=
        small j (mem_filter.mpr ⟨mem_univ _, h⟩)
      let y := fun j => x j - t * lit (x j)
      have wt : 0 ≤ w - t := sub_nonneg.mpr (box i).2
      have hbox (j : J) : 0 ≤ y j ∧ y j ≤ w - t := by
        rcases (box j).1.eq_or_lt with h | h
        · simp [y, ← h, lit, wt]
        simp [y, lit, h, sub_nonneg.mpr (least j h), (box j).2]
      have sub : support y ⊆ support x := by
        intro j hj
        have hy : 0 < y j := (mem_filter.mp hj).2
        refine mem_filter.mpr ⟨mem_univ _, ?_⟩
        by_contra h
        have eq : x j = 0 := le_antisymm (le_of_not_gt h) (box j).1
        simp [y, eq, lit] at hy
      have drop : (support y).card < n := by
        apply lt_of_lt_of_le _ hcard
        apply card_lt_card
        refine (ssubset_iff_of_subset sub).mpr ⟨i, hi, ?_⟩
        have pos : 0 < x i := ht
        simp [support, y, lit, t, pos]
      have rest := ih _ drop _ _ wt hbox le_rfl
      have top := cap (fun j => lit (x j)) (by
        intro j
        dsimp only [lit]
        split <;> simp)
      rw [extract u v d a x t (fun j => (box j).1) least]
      exact (add_le_add rest (mul_le_mul_of_nonneg_left top ht.le)).trans_eq (by ring)
    · have he : x = fun _ => 0 := by
        funext j
        exact le_antisymm (le_of_not_gt fun h => ne ⟨j, mem_filter.mpr ⟨mem_univ _, h⟩⟩)
          (box j).1
      have hB := cap (fun _ => 0) (fun _ => Or.inl rfl)
      rw [he]
      simpa [value] using (mul_le_mul_of_nonneg_left hB hw)

/-- Overlap is needed only for arcs with nonnegative weights. Zero-mass
    scenarios cause no division and the pair data can lie below zero. -/
theorem simultaneous (a : I → J → ℝ) (c p : I → ℝ) (x : I → J → ℝ) (y : K → ℝ)
    (hd : ∀ e, 0 ≤ d e) (hp : ∀ i, 0 ≤ p i) (ht : ∑ i, p i = 1)
    (box : ∀ i j, 0 ≤ x i j ∧ x i j ≤ p i)
    (overlap : ∀ e, y e ≤ ∑ i, min (x i (u e)) (x i (v e)))
    (B : ℝ) (cap : ∀ i z, bits z → c i + value u v d (a i) z ≤ B) :
    (∑ i, (p i * c i + ∑ j, a i j * x i j)) + ∑ e, d e * y e ≤ B := by
  have bound (i : I) : p i * c i + value u v d (a i) (x i) ≤ p i * B := by
    have hh := threshold u v d (a i) (B - c i) (fun z h => by linarith [cap i z h])
      (p i) (x i) (hp i) (box i)
    linarith only [hh]
  have hy : ∑ e, d e * y e ≤ ∑ i, ∑ e, d e * min (x i (u e)) (x i (v e)) := by
    rw [sum_comm (s := univ) (t := univ) (f := fun i e => d e * min (x i (u e)) (x i (v e)))]
    apply sum_le_sum
    intro e _
    rw [← mul_sum]
    exact mul_le_mul_of_nonneg_left (overlap e) (hd e)
  calc
    _ ≤ ∑ i, (p i * c i + value u v d (a i) (x i)) := by
      simp only [value, sum_add_distrib, ← add_assoc]
      exact add_le_add_left hy _
    _ ≤ ∑ i, p i * B := sum_le_sum (fun i _ => bound i)
    _ = B := by rw [← sum_mul, ht, one_mul]

def outflow (j : J) : ℝ := by
  classical
  exact ∑ e, if u e = j then d e else 0

def score (s t : J → ℝ) (c : ℝ) (z : J → ℝ) : ℝ :=
  c - ((∑ j, s j * (1 - z j)) + (∑ j, t j * z j) +
    ∑ e, d e * z (u e) * (1 - z (v e)))

theorem outflow_sum (z : J → ℝ) :
    (∑ j, outflow u d j * z j) = ∑ e, d e * z (u e) := by
  classical
  simp only [outflow, sum_mul]
  rw [sum_comm]
  simp

theorem binary_min {x y : ℝ} (hx : x = 0 ∨ x = 1) (hy : y = 0 ∨ y = 1) :
    min x y = x*y := by
  rcases hx with h | h <;> rcases hy with k | k <;> simp [h, k]

theorem directed (s t : J → ℝ) (c : ℝ) (z : J → ℝ) (hz : bits z) :
    score u v d s t c z = (c - ∑ j, s j) +
      value u v d (fun j => s j - t j - outflow u d j) z := by
  have hp (e : K) : d e * z (u e) * (1 - z (v e)) =
      d e * z (u e) - d e * min (z (u e)) (z (v e)) := by
    rw [binary_min (hz _) (hz _)]
    ring
  unfold value score
  simp_rw [hp, sub_mul, mul_sub, mul_one, sum_sub_distrib, outflow_sum]
  ring

/-- Conversely, represent an attractive binary quadratic objective by
    one directed block with one positive part per unary coefficient. -/
def source (a : J → ℝ) (j : J) := max 0 (a j + outflow u d j)
def sink (a : J → ℝ) (j : J) := source u d a j - (a j + outflow u d j)

theorem encode (a : J → ℝ) (c : ℝ) :
    (∀ j, 0 ≤ source u d a j ∧ 0 ≤ sink u d a j) ∧
    ∀ z, bits z → score u v d (source u d a) (sink u d a)
      (c + ∑ j, source u d a j) z = c + value u v d a z := by
  constructor
  · intro j
    exact ⟨le_max_left _ _, sub_nonneg.mpr (le_max_right _ _)⟩
  intro z hz
  have hu : (fun j => source u d a j - sink u d a j - outflow u d j) = a := by
    funext j
    unfold sink
    ring
  rw [directed _ _ _ _ _ _ _ hz, add_sub_cancel_right, hu]

/-- Forcing any single whose unary coefficient has been moved to the
    offset cannot lower the relaxed value. -/
theorem force [DecidableEq J] (a : J → ℝ) (j : J) (z : J → ℝ)
    (hd : ∀ e, 0 ≤ d e) (hz : bits z) (ha : a j = 0) :
    value u v d a z ≤ value u v d a (fun i => if i = j then 1 else z i) := by
  let y : J → ℝ := fun i => if i = j then 1 else z i
  have hs (i : J) : a i * z i = a i * y i := by
    by_cases he : i = j
    · simp [he, ha]
    simp [y, he]
  have he (i : J) : z i ≤ y i := by
    by_cases he : i = j
    · have h₁ : z i ≤ 1 := by rcases hz i with h | h <;> simp [h]
      simpa only [y, if_pos he] using h₁
    simp [y, he]
  unfold value
  apply add_le_add (le_of_eq (sum_congr rfl fun i _ => hs i))
  exact sum_le_sum fun e _ => mul_le_mul_of_nonneg_left
    (min_le_min (he _) (he _)) (hd e)

#print axioms encode
#print axioms force

#print axioms simultaneous
#print axioms directed

#print axioms threshold

end
end Scenario
