import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
The numerical obstruction for fractional donor windows. A row is one traversal
of the same cells. The column order may reverse between rows. The two endpoints
of a row cost no joining fee in this bound. This is a statement about prices
and credits, independent of the availability of a sound computation.
-/
namespace WindowSweep

open Finset
noncomputable section
variable {Z : Type} [Fintype Z]

def rise (p q : Z → ℝ) := ∑ z, max (q z - p z) 0

def distCost (p q : Z → ℝ) := max (rise p q) (rise q p)

def cost (f : ℕ → Z → ℝ) (n : ℕ) := ∑ i ∈ range n, distCost (f i) (f (i+1))

theorem rise_nonneg (p q : Z → ℝ) : 0 ≤ rise p q :=
  sum_nonneg fun _ _ => le_max_right _ _

theorem rise_triangle (p q s : Z → ℝ) : rise p s ≤ rise p q + rise q s := by
  unfold rise
  rw [← sum_add_distrib]
  refine sum_le_sum fun z _ => max_le ?_ ?_
  · linarith [le_max_left (q z - p z) (0:ℝ), le_max_left (s z - q z) (0:ℝ)]
  · exact add_nonneg (le_max_right _ _) (le_max_right _ _)

theorem path_le (f : ℕ → Z → ℝ) (n : ℕ) :
    ∀ a b, a ≤ n → b ≤ n → rise (f a) (f b) ≤ cost f n := by
  induction n with
  | zero =>
    intro a b ha hb
    have : a = 0 := by omega
    have : b = 0 := by omega
    subst a b
    simp [rise, cost]
  | succ n ih =>
    intro a b ha hb
    have hn : 0 ≤ distCost (f n) (f (n+1)) :=
      (rise_nonneg _ _).trans (le_max_left _ _)
    unfold cost
    rw [sum_range_succ]
    change _ ≤ cost f n + distCost (f n) (f (n+1))
    by_cases e : a = n+1
    · subst a
      by_cases g : b = n+1
      · subst b
        have hh := (rise_nonneg _ _).trans (ih n n le_rfl le_rfl)
        simp only [show rise (f (n+1)) (f (n+1)) = 0 by simp [rise]]
        exact add_nonneg hh hn
      · rw [add_comm (cost f n)]
        exact (rise_triangle _ (f n) _).trans
          (add_le_add (le_max_right _ _) (ih n b le_rfl (by omega)))
    · by_cases g : b = n+1
      · subst b
        exact (rise_triangle _ (f n) _).trans
          (add_le_add (ih a n (by omega) le_rfl) (le_max_left _ _))
      · exact (ih a b (by omega) (by omega)).trans (le_add_of_nonneg_right hn)

/-- Per-label upper bound on all entries in one column. -/
def peakBound (f : ℕ → Z → ℝ) (n : ℕ) (z : Z) :=
  f 0 z + ∑ i ∈ range n, max (f (i+1) z - f i z) 0

omit [Fintype Z] in
theorem le_peak (f : ℕ → Z → ℝ) (n i : ℕ) (hi : i ≤ n) (z : Z) :
    f i z ≤ peakBound f n z := by
  unfold peakBound
  apply sub_le_iff_le_add'.mp
  rw [← sum_range_sub (fun j => f j z) i]
  exact (sum_le_sum (s := range i) fun j _ => le_max_left (f (j+1) z - f j z) (0:ℝ)).trans
    (sum_le_sum_of_subset_of_nonneg (range_mono hi) (fun _ _ _ => le_max_right _ _))

theorem peak_total (f : ℕ → Z → ℝ) (n : ℕ) (hm : ∑ z, f 0 z ≤ 1) :
    ∑ z, peakBound f n z ≤ 1 + cost f n := by
  unfold peakBound cost
  rw [sum_add_distrib, sum_comm (s := univ) (t := range n)]
  exact add_le_add hm (sum_le_sum fun i _ => le_max_left _ _)


theorem cost_nonneg (f : ℕ → Z → ℝ) (n : ℕ) : 0 ≤ cost f n :=
  sum_nonneg fun _ _ => (rise_nonneg _ _).trans (le_max_left _ _)

/-- A cell's excess over the column bound uses only horizontal variations. -/
theorem point_le (p a m d : Z → ℝ) (b X : ℝ)
    (hm : ∀ z, a z ≤ m z) (hd : ∀ z, 0 ≤ d z ∧ d z ≤ b)
    (hb : 0 ≤ b) (hx : rise a p ≤ X) :
    ∑ z, p z * d z ≤ (∑ z, m z * d z) + b * X := by
  apply le_trans _ (add_le_add le_rfl (mul_le_mul_of_nonneg_left hx hb))
  unfold rise
  rw [mul_sum, ← sum_add_distrib]
  refine sum_le_sum fun z _ => ?_
  have h : p z ≤ m z + max (p z - a z) 0 := by
    linarith [hm z, le_max_left (p z - a z) (0:ℝ)]
  apply (mul_le_mul_of_nonneg_right h (hd z).1).trans
  rw [add_mul, mul_comm b]
  exact add_le_add le_rfl (mul_le_mul_of_nonneg_left (hd z).2 (le_max_right _ _))

/-- A column with small cost relative to H, the cap per label. -/
theorem cheap_column (W : ℕ) (v : ℕ → ℝ) (H : ℝ)
    (hw : H ≤ (W:ℝ)+1) (hv : ∀ a, 0 ≤ v a) :
    ∃ a ∈ range (W+1), H * v a ≤ ∑ j ∈ range (W+1), v j := by
  apply exists_le_of_sum_le (nonempty_range_iff.mpr (Nat.succ_ne_zero W))
  rw [← mul_sum, sum_const, nsmul_eq_mul, card_range, Nat.cast_succ]
  exact mul_le_mul_of_nonneg_right hw (sum_nonneg fun a _ => hv a)


/-- A label can collect at most H bits. The array b gives the amount
consumed at a vertex and its row sum is at most c. Both d and ownership p
may be fractional. Horizontal switches cost c and vertical changes cost one.
The grid has R+1 rows of W+1 cells each, with width at least H. -/
theorem sweep (R W : ℕ) (H c : ℝ) (p d : ℕ → ℕ → Z → ℝ) (b : ℕ → ℕ → ℝ)
    (hh : 0 ≤ H) (hw : H ≤ (W:ℝ)+1)
    (hp : ∀ i ≤ R, ∀ j ≤ W, ∀ z, 0 ≤ p i j z)
    (hpack : ∀ i ≤ R, ∀ j ≤ W, ∑ z, p i j z ≤ 1)
    (hb : ∀ i ≤ R, ∀ j ≤ W, 0 ≤ b i j)
    (hc : ∀ i ≤ R, ∑ j ∈ range (W+1), b i j ≤ c)
    (hd : ∀ i ≤ R, ∀ j ≤ W, ∀ z, 0 ≤ d i j z ∧ d i j z ≤ b i j)
    (hcap : ∀ z, ∑ i ∈ range (R+1), ∑ j ∈ range (W+1), d i j z ≤ H) :
    (∑ i ∈ range (R+1), ∑ j ∈ range (W+1), ∑ z, p i j z * d i j z) ≤
      H + c * (∑ i ∈ range (R+1), cost (p i) W) +
        ∑ j ∈ range (W+1), cost (fun i => p i j) R := by
  let v := fun j => cost (fun i => p i j) R
  obtain ⟨a, ha', ha⟩ := cheap_column W v H hw (fun _ => cost_nonneg _ _)
  have hwa := Nat.le_of_lt_succ (mem_range.mp ha')
  let m := peakBound (fun i => p i a) R
  have hm : ∀ i ≤ R, ∀ z, p i a z ≤ m z := fun i hi z =>
    le_peak (fun i => p i a) R i hi z
  have hm0 : ∀ z, 0 ≤ m z := fun z =>
    (hp 0 (Nat.zero_le _) a hwa z).trans (hm 0 (Nat.zero_le _) z)
  have htot : ∑ z, m z ≤ 1 + v a :=
    peak_total (fun i => p i a) R (hpack 0 (Nat.zero_le _) a hwa)
  have row : ∀ i ≤ R,
      (∑ j ∈ range (W+1), ∑ z, p i j z * d i j z) ≤
      (∑ z, m z * (∑ j ∈ range (W+1), d i j z)) + c * cost (p i) W := by
    intro i hi
    calc
      _ ≤ ∑ j ∈ range (W+1), ((∑ z, m z * d i j z) + b i j * cost (p i) W) := by
        refine sum_le_sum fun j hj => ?_
        have hjw := Nat.le_of_lt_succ (mem_range.mp hj)
        exact point_le _ (p i a) _ _ _ _ (hm i hi) (hd i hi j hjw) (hb i hi j hjw)
          (path_le (p i) W a j hwa hjw)
      _ ≤ _ := by
        rw [sum_add_distrib, sum_comm, ← sum_mul]
        simp only [mul_sum]
        exact add_le_add le_rfl (mul_le_mul_of_nonneg_right (hc i hi) (cost_nonneg _ _))
  calc
    _ ≤ ∑ i ∈ range (R+1), ((∑ z, m z * (∑ j ∈ range (W+1), d i j z)) +
                              c * cost (p i) W) :=
      sum_le_sum fun i hi => row i (Nat.le_of_lt_succ (mem_range.mp hi))
    _ ≤ (1 + v a) * H + c * (∑ i ∈ range (R+1), cost (p i) W) := by
      rw [sum_add_distrib, sum_comm, ← mul_sum]
      refine add_le_add ?_ le_rfl
      apply le_trans _ (mul_le_mul_of_nonneg_right htot hh)
      rw [sum_mul]
      refine sum_le_sum fun z _ => ?_
      rw [← mul_sum]
      exact mul_le_mul_of_nonneg_left (hcap z) (hm0 z)
    _ ≤ _ := by
      change _ ≤ H + c * _ + ∑ j ∈ range (W+1), v j
      linarith

#print axioms sweep
end
end WindowSweep
