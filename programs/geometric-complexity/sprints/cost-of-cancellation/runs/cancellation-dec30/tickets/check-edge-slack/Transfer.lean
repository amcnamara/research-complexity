import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.Max
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- From one prefix estimate per row order to an additive nonnegative-rank
   bound for arbitrary excess on the zeros of a binary table. -/
namespace EdgeSlack

open Finset

variable {R D K : Type}

/-- This set is a prefix in every decreasing order of f, with arbitrary
    tie breaking. The whole tied level at the boundary is included. -/
def Top (f : R → ℝ) (s : Finset R) : Prop :=
  ∀ x ∈ s, ∀ y, f x ≤ f y → y ∈ s

/-- Finite summation by parts. Peel off the smallest positive weight
    and charge it to the current prefix before descending to a shorter one. -/
theorem peel (d f : R → ℝ) {M : ℝ}
    (bound : ∀ s : Finset R, Top f s → ∑ x ∈ s, d x ≤ M)
    (s : Finset R) (g : R → ℝ) (B : ℝ) (hB : 0 ≤ B)
    (pos : ∀ x ∈ s, 0 < g x) (cap : ∀ x ∈ s, g x ≤ B)
    (order : ∀ x ∈ s, ∀ y, f x ≤ f y → y ∈ s ∧ g x ≤ g y) :
    ∑ x ∈ s, d x * g x ≤ M * B := by
  classical
  induction s using Finset.strongInductionOn generalizing g B with
  | _ s ih =>
    by_cases hs : s.Nonempty
    · obtain ⟨z, hz, hm⟩ := s.exists_min_image g hs
      let u := s.filter (fun x => g z < g x)
      have us : u ⊂ s := filter_ssubset.mpr ⟨z, hz, lt_irrefl _⟩
      have small : ∑ x ∈ u, d x * (g x - g z) ≤ M * (B - g z) := by
        apply ih u us (fun x => g x - g z) (B - g z) (sub_nonneg.mpr (cap z hz))
        · intro x hx
          exact sub_pos.mpr (mem_filter.mp hx).2
        · intro x hx
          exact sub_le_sub_right (cap x (mem_filter.mp hx).1) _
        · intro x hx y hxy
          obtain ⟨hx', hlt⟩ := mem_filter.mp hx
          obtain ⟨hy, hge⟩ := order x hx' y hxy
          exact ⟨mem_filter.mpr ⟨hy, hlt.trans_le hge⟩, sub_le_sub_right hge _⟩
      have eq : ∑ x ∈ u, d x * (g x - g z) = ∑ x ∈ s, d x * (g x - g z) := by
        apply sum_subset us.1
        intro x hx hx'
        have e : g x = g z := le_antisymm
          (le_of_not_gt fun h => hx' (mem_filter.mpr ⟨hx, h⟩)) (hm x hx)
        rw [e, sub_self, mul_zero]
      rw [eq] at small
      simp only [mul_sub, sum_sub_distrib, ← sum_mul] at small
      have top : Top f s := fun x hx y hxy => (order x hx y hxy).1
      have charge := mul_le_mul_of_nonneg_right (bound s top) (pos z hz).le
      linarith only [small, charge]
    · have hM : 0 ≤ M := by
        simpa using bound ∅ (by simp [Top])
      rw [not_nonempty_iff_eq_empty.mp hs, sum_empty]
      exact mul_nonneg hM hB

/-- One column of one product. No upper bound on the original factors. -/
theorem capped [Fintype R] (d f : R → ℝ) {M b : ℝ}
    (bound : ∀ s : Finset R, Top f s → ∑ x ∈ s, d x ≤ M)
    (hf : ∀ x, 0 ≤ f x) (hb : 0 ≤ b) :
    ∑ x, d x * min 1 (f x * b) ≤ M := by
  classical
  let g := fun x => min 1 (f x * b)
  have nn (x : R) : 0 ≤ g x := le_min zero_le_one (mul_nonneg (hf x) hb)
  let s := univ.filter (fun x => 0 < g x)
  have eq : ∑ x ∈ s, d x * g x = ∑ x, d x * g x := by
    apply sum_filter_of_ne
    intro x _ h
    exact lt_of_le_of_ne (nn x) fun he => h (by rw [← he, mul_zero])
  change ∑ x, d x * g x ≤ M
  rw [← eq]
  have main : ∑ x ∈ s, d x * g x ≤ M * 1 := by
    apply peel d f bound s g 1 zero_le_one
    · exact fun _ h => (mem_filter.mp h).2
    · exact fun _ _ => min_le_left _ _
    · intro x hx y hxy
      have step : g x ≤ g y := min_le_min le_rfl (mul_le_mul_of_nonneg_right hxy hb)
      exact ⟨mem_filter.mpr ⟨mem_univ y, ((mem_filter.mp hx).2).trans_le step⟩, step⟩
  simpa using main

variable [Fintype K]

/-- The signed reward of the capped terms is bounded below even if the
    factorization has unbounded overpayment on positive cells. -/
theorem cell (h : K → ℝ) {v e : ℝ}
    (hv : v = 0 ∨ v = 1) (he : 0 ≤ e)
    (hn : ∀ k, 0 ≤ h k) (total : ∑ k, h k = v + e) :
    v / 10 - (9 / 10) * ((1 - v) * e) ≤
      ∑ k, (v - 9 / 10) * min 1 (h k) := by
  rw [← mul_sum]
  rcases hv with h0 | h1
  · have le : ∑ k, min 1 (h k) ≤ ∑ k, h k :=
      sum_le_sum fun _ _ => min_le_right _ _
    rw [h0, zero_add] at total
    rw [h0]
    linarith
  · have ge : 1 ≤ ∑ k, min 1 (h k) := by
      by_cases small : ∀ k, h k ≤ 1
      · simp only [fun k => min_eq_right (small k), total, h1]
        exact le_add_of_nonneg_right he
      · push_neg at small
        obtain ⟨j, hj⟩ := small
        have one : min 1 (h j) ≤ ∑ k, min 1 (h k) :=
          single_le_sum (f := fun k => min 1 (h k))
            (fun k _ => le_min zero_le_one (hn k)) (mem_univ j)
        rwa [min_eq_left hj.le] at one
    rw [h1]
    linarith

variable [Fintype R] [Fintype D]

/-- For every row score f there is one budget per column bounding
    the signed sum over every prefix that ends at a level boundary.
    Sorting once by f and taking the prefix maximum supplies these budgets. -/
def PrefixBound (V : R → D → ℝ) (U : ℝ) : Prop :=
  ∀ f : R → ℝ, ∃ M : D → ℝ, (∑ y, M y) ≤ U ∧
    ∀ y (s : Finset R), Top f s → ∑ x ∈ s, (V x y - 9 / 10) ≤ M y

/-- The unnormalized estimate for one product with one common row score. -/
theorem product (V : R → D → ℝ) {U : ℝ} (hp : PrefixBound V U)
    (f : R → ℝ) (b : D → ℝ) (hf : ∀ x, 0 ≤ f x) (hb : ∀ y, 0 ≤ b y) :
    ∑ y, ∑ x, (V x y - 9 / 10) * min 1 (f x * b y) ≤ U := by
  obtain ⟨M, cost, allc⟩ := hp f
  exact le_trans (sum_le_sum fun y _ =>
    capped (fun x => V x y - 9 / 10) f (allc y) hf (hb y)) cost

/-- For the edge table, P = t N, H = 2^(t + m), and the number of
    cells is P H. The hypotheses count ones and the excess on zeros.
    K indexes any nonnegative factorization, including a minimum one. -/
theorem transfer (V E : R → D → ℝ) (a : K → R → ℝ) (b : K → D → ℝ)
    {C H P δ : ℝ} (hP : 0 < P) (hH : 0 < H)
    (binary : ∀ x y, V x y = 0 ∨ V x y = 1)
    (error : ∀ x y, 0 ≤ E x y)
    (left : ∀ k x, 0 ≤ a k x) (right : ∀ k y, 0 ≤ b k y)
    (factor : ∀ x y, ∑ k, a k x * b k y = V x y + E x y)
    (ones : ∑ y, ∑ x, V x y = P * H / 4)
    (zeros : ∑ y, ∑ x, (1 - V x y) * E x y = 3 * P * H * δ / 4)
    (hp : PrefixBound V (C * H)) :
    1 / 40 ≤ C * Fintype.card K / P + 27 * δ / 40 := by
  let pay := fun k x y => (V x y - 9 / 10) * min 1 (a k x * b k y)
  have low : ∑ y, ∑ x, (V x y / 10 - (9 / 10) * ((1 - V x y) * E x y)) ≤
      ∑ y, ∑ x, ∑ k, pay k x y :=
    sum_le_sum fun y _ => sum_le_sum fun x _ =>
      cell (fun k => a k x * b k y) (binary x y) (error x y)
        (fun k => mul_nonneg (left k x) (right k y)) (factor x y)
  have swap : ∑ y, ∑ x, ∑ k, pay k x y = ∑ k, ∑ y, ∑ x, pay k x y := by
    calc
      _ = ∑ y, ∑ k, ∑ x, pay k x y := sum_congr rfl fun _ _ => sum_comm
      _ = _ := sum_comm
  rw [swap] at low
  have high : ∑ k, ∑ y, ∑ x, pay k x y ≤ ∑ _k : K, C * H :=
    sum_le_sum fun k _ => product V hp (a k) (b k) (left k) (right k)
  have main := low.trans high
  simp only [sum_sub_distrib, div_eq_mul_inv, ← sum_mul, ← mul_sum, ones, zeros, sum_const, card_univ,
    nsmul_eq_mul] at main
  rw [div_add' _ _ _ hP.ne', le_div_iff₀ hP]
  apply le_of_mul_le_mul_right _ hH
  linarith only [main]

#print axioms peel
#print axioms capped
#print axioms cell
#print axioms transfer

end EdgeSlack
