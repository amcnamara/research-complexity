import Mathlib.Topology.MetricSpace.Pseudo.Defs
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Floor.Ring
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
open Finset
noncomputable section
namespace IntegralSpan

/- A fractional grid with two unit-weight anchor and selector comparisons.
Inputs to the numerical result are the averaged direct list constraints,
after allowing one extra position of slack per auxiliary wire. -/

def coeff (n i : ℕ) : ℝ := 1 + (i:ℝ)/n

def discrepancy (n : ℕ) (v : ℕ → ℤ) (b : ℝ) (i : ℕ) :=
  (v i : ℝ) - b * coeff n i

def compensated (n : ℕ) (v : ℕ → ℤ) (b : ℝ) (s : Finset ℕ) :=
  (∑ i ∈ s, (v i : ℝ)) + b * (2*(n:ℝ) - (⌊∑ i ∈ s, coeff n i⌋ : ℤ))

private theorem bracket (n : ℕ) (v : ℕ → ℤ) (b : ℝ) (hb : 0 ≤ b) (s : Finset ℕ) :
    let u := (∑ i ∈ s, discrepancy n v b i) + b*(2*n)
    u ≤ compensated n v b s ∧ compensated n v b s ≤ u + b := by
  dsimp only [discrepancy, compensated]
  rw [sum_sub_distrib, ← mul_sum]
  have lo := Int.floor_le (∑ i ∈ s, coeff n i)
  have hi := Int.lt_floor_add_one (∑ i ∈ s, coeff n i)
  constructor
  · linarith [mul_le_mul_of_nonneg_left lo hb]
  · linarith [mul_le_mul_of_nonneg_left hi.le hb]

/-- The most positive and most negative subsets pay for all coefficient
errors. No restriction is placed on the new integer multiplicities. -/
theorem oscillation (n : ℕ) (v : ℕ → ℤ) (b B : ℝ) (hb : 0 ≤ b)
    (width : ∀ s ⊆ range n, ∀ t ⊆ range n,
      compensated n v b s - compensated n v b t ≤ B) :
    (∑ i ∈ range n, |discrepancy n v b i|) ≤ B + b := by
  let e := discrepancy n v b
  let P := (range n).filter (fun i => 0 ≤ e i)
  let N := (range n).filter (fun i => ¬ 0 ≤ e i)
  have w := width P (filter_subset _ _) N (filter_subset _ _)
  have hi := (bracket n v b hb P).1
  have lo := (bracket n v b hb N).2
  have expr : (∑ i ∈ range n, |e i|) = (∑ i ∈ P, e i) - ∑ i ∈ N, e i := by
    unfold P N
    rw [sum_filter, sum_filter, ← sum_sub_distrib]
    refine sum_congr rfl fun i _ => ?_
    by_cases hp : 0 ≤ e i
    · simp [hp, abs_of_nonneg hp]
    · simp [hp, abs_of_neg (lt_of_not_ge hp)]
  change (∑ i ∈ range n, |e i|) ≤ _
  rw [expr]
  unfold e at *
  linarith

private theorem pair (n t i : ℕ) (v : ℕ → ℤ) (b : ℝ)
    (hl : 1/4 ≤ b*t/n) (hu : b*t/n ≤ 1/2) :
    1/4 ≤ |discrepancy n v b i| + |discrepancy n v b (t+i)| := by
  have gap : discrepancy n v b (t+i) - discrepancy n v b i =
      ((v (t+i) - v i : ℤ) : ℝ) - b*t/n := by
    unfold discrepancy coeff
    rw [Nat.cast_add,Int.cast_sub]
    ring
  have h1 := le_abs_self (discrepancy n v b i)
  have h2 := le_abs_self (discrepancy n v b (t+i))
  have h3 := neg_le_abs (discrepancy n v b i)
  have h4 := neg_le_abs (discrepancy n v b (t+i))
  rcases (show v (t+i) - v i ≤ 0 ∨ 1 ≤ v (t+i) - v i by omega) with nonpos | pos
  · have h : ((v (t+i) - v i : ℤ) : ℝ) ≤ 0 := by exact_mod_cast nonpos
    linarith
  · have h : 1 ≤ ((v (t+i) - v i : ℤ) : ℝ) := by exact_mod_cast pos
    linarith

/-- Every direct integral representation pays linear span. The only
inputs from the circuit comparison are the average-anchor bounds and
the two-subset oscillation bound. -/
theorem linear (n : ℕ) (hn : 4 ≤ n) (v : ℕ → ℤ) (b B : ℝ) (hb : 1 ≤ b)
    (anchor : b ≤ B)
    (width : ∀ s ⊆ range n, ∀ t ⊆ range n,
      compensated n v b s - compensated n v b t ≤ B) :
    (n:ℝ) ≤ 32*B := by
  have hn' : 4 ≤ (n:ℝ) := by exact_mod_cast hn
  have np : 0 < (n:ℝ) := by linarith
  by_cases big : (n:ℝ)/4 ≤ b
  · linarith
  let t := ⌈(n:ℝ)/(4*b)⌉₊
  have bp : 0 < 4*b := by linarith
  have lo : (n:ℝ) ≤ (t:ℝ) * (4*b) :=
    (div_le_iff₀ bp).mp (Nat.le_ceil _)
  have hi : ((t:ℝ)-1) * (4*b) < (n:ℝ) := by
    apply (lt_div_iff₀ bp).mp
    have ceil : (t:ℝ) < (n:ℝ)/(4*b) + 1 :=
      Nat.ceil_lt_add_one (div_nonneg np.le bp.le)
    linarith
  have low : 1/4 ≤ b*t/n := (le_div_iff₀ np).mpr (by linarith)
  have high : b*t/n ≤ 1/2 := (div_le_iff₀ np).mpr (by linarith)
  have half : 2*t ≤ n := by
    have h : 2*(t:ℝ) ≤ n := by
      nlinarith [mul_le_mul_of_nonneg_left hb (Nat.cast_nonneg (α := ℝ) t)]
    exact_mod_cast h
  let E (i : ℕ) := |discrepancy n v b i|
  have budget : (∑ i ∈ range n, E i) ≤ B + b :=
    oscillation n v b B (by linarith) width
  have first : ∑ i ∈ range (n-t), E i ≤ ∑ i ∈ range n, E i :=
    sum_le_sum_of_subset_of_nonneg (range_mono (Nat.sub_le n t))
      (fun i _ _ => abs_nonneg _)
  have second : ∑ i ∈ range (n-t), E (t+i) ≤ ∑ i ∈ range n, E i := by
    have r := sum_range_add E t (n-t)
    rw [Nat.add_sub_of_le (by omega : t ≤ n)] at r
    have pos : 0 ≤ ∑ i ∈ range t, E i := sum_nonneg fun _ _ => abs_nonneg _
    linarith
  have p : ∑ _i ∈ range (n-t), (1/4:ℝ) ≤ ∑ i ∈ range (n-t), (E i + E (t+i)) :=
    sum_le_sum fun i _ => pair n t i v b low high
  rw [sum_const,card_range,nsmul_eq_mul, Nat.cast_sub (by omega : t ≤ n),sum_add_distrib] at p
  have half' : 2*(t:ℝ) ≤ n := by exact_mod_cast half
  linarith

#print axioms oscillation
#print axioms linear

end IntegralSpan
end
