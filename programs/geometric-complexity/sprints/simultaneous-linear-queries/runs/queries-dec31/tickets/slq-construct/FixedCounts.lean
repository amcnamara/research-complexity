import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

/- Exact cancellation for the fixed-count restriction (Lee, arXiv:2612.07975v2,
   Lemma 5.1) used by the supervisor. The underlying identity is the
   Schönhage partial product in Coppersmith, SIAM J. Comput. 11, p. 467. -/
namespace FixedCounts

open Finset

-- Entry orders A: 11 12 13 22 23, B: 11 12 21 31, C: 11 12 21 22.
-- The sign in the fifth product is on A.
def x : Fin 5 → Fin 5 → ℤ :=
  ![![1,1,0,0,0], ![1,0,1,0,0], ![1,0,0,1,0], ![1,0,0,0,1], ![-1,0,0,0,0]]

def y : Fin 5 → Fin 4 → ℤ :=
  ![![1,0,1,0], ![0,0,0,1], ![0,-1,1,0], ![0,1,0,1], ![0,0,1,1]]

def z : Fin 5 → Fin 4 → ℤ :=
  ![![1,0,0,0], ![1,0,-1,0], ![0,1,0,0], ![0,1,1,0], ![1,1,0,0]]

def colA : Fin 5 → ℕ := ![1,2,3,2,3]
def rowA : Fin 5 → ℕ := ![1,1,1,2,2]
def rowB : Fin 4 → ℕ := ![1,1,2,3]
def colB : Fin 4 → ℕ := ![1,2,1,1]
def rowC : Fin 4 → ℕ := ![1,1,2,2]
def colC : Fin 4 → ℕ := ![1,2,1,2]

def traceCoeff (a : Fin 5) (b c : Fin 4) : ℤ :=
  if colA a = rowB b ∧ colB b = rowC c ∧ colC c = rowA a then 1 else 0

def actual (a : Fin 5) (b c : Fin 4) : ℤ := ∑ l, x l a * y l b * z l c

def mark (s k : ℕ) : ℤ := if s = k then 1 else 0

def diff (a : Fin 5) (b c : Fin 4) : ℤ :=
  2*(mark (rowB b) 1 - mark (colA a) 1) + mark (rowC c) 2 - mark (colB b) 2

set_option maxHeartbeats 800000 in
theorem base (a : Fin 5) (b c : Fin 4) :
    (actual a b c = 0 → traceCoeff a b c = 0) ∧
    (actual a b c ≠ 0 → 0 ≤ diff a b c) ∧
    (diff a b c = 0 → actual a b c = traceCoeff a b c) := by
  fin_cases a <;> fin_cases b <;> fin_cases c <;>
    simp only [actual, Fin.sum_univ_succ] <;> decide

/-- Equality for every coefficient, including triples with mismatching indices. -/
theorem fixed {m : ℕ} (a : Fin m → Fin 5) (b c : Fin m → Fin 4)
    (hj : (∑ i, mark (rowB (b i)) 1) = ∑ i, mark (colA (a i)) 1)
    (hk : (∑ i, mark (rowC (c i)) 2) = ∑ i, mark (colB (b i)) 2) :
    (∑ l : Fin m → Fin 5, (∏ i, x (l i) (a i)) *
      (∏ i, y (l i) (b i)) * (∏ i, z (l i) (c i))) =
    ∏ i, traceCoeff (a i) (b i) (c i) := by
  have hd : ∑ i, diff (a i) (b i) (c i) = 0 := by
    simp only [diff, sum_sub_distrib, sum_add_distrib, ← mul_sum, hj, hk]
    ring
  calc
    _ = ∏ i, actual (a i) (b i) (c i) := by
      unfold actual
      rw [Fintype.prod_sum]
      simp only [prod_mul_distrib]
    _ = _ := by
      by_cases hz : ∃ i, actual (a i) (b i) (c i) = 0
      · obtain ⟨i, h⟩ := hz
        rw [prod_eq_zero (mem_univ i) h,
          prod_eq_zero (mem_univ i) ((base _ _ _).1 h)]
      · have hpos : ∀ i ∈ univ, 0 ≤ diff (a i) (b i) (c i) :=
          fun i _ => (base _ _ _).2.1 (fun h => hz ⟨i,h⟩)
        have he := (sum_eq_zero_iff_of_nonneg hpos).mp hd
        exact prod_congr rfl fun i hi => (base _ _ _).2.2 (he i hi)

theorem mass {m : ℕ} (l : Fin m → Fin 5) :
    (∑ c : Fin m → Fin 4, |∏ i, z (l i) (c i)|) ≤ (2:ℤ)^m := by
  have h (j : Fin 5) : (∑ i, |z j i|) ≤ 2 := by
    fin_cases j <;> simp only [Fin.sum_univ_succ] <;> decide
  calc
    _ = ∏ j, ∑ i, |z (l j) i| := by
      rw [Fintype.prod_sum]
      simp only [abs_prod]
    _ ≤ ∏ _j : Fin m, (2:ℤ) :=
      prod_le_prod (fun _ _ => sum_nonneg (fun _ _ => abs_nonneg _)) (fun j _ => h (l j))
    _ = _ := by simp

#print axioms fixed
#print axioms mass

/-- The surviving-term restriction of Lee, Lemma 5.1, over the integers.
    Local terms here run from zero through four. -/
theorem pruned {m r : ℕ} (a : Fin m → Fin 5) (b c : Fin m → Fin 4)
    (hj : (∑ i, mark (rowB (b i)) 1) = ∑ i, mark (colA (a i)) 1)
    (hk : (∑ i, mark (rowC (c i)) 2) = ∑ i, mark (colB (b i)) 2)
    (hr : (univ.filter (fun i => colA (a i) ≠ 1)).card = r) :
    (∑ l ∈ univ.filter (fun l : Fin m → Fin 5 =>
        r ≤ (univ.filter (fun i => l i ≠ 4)).card),
      (∏ i, x (l i) (a i)) * (∏ i, y (l i) (b i)) * (∏ i, z (l i) (c i))) =
    ∏ i, traceCoeff (a i) (b i) (c i) := by
  rw [← fixed a b c hj hk]
  apply sum_subset (filter_subset _ _)
  intro l hl hd
  by_cases hz : ∃ i, x (l i) (a i) = 0
  · obtain ⟨i, hi⟩ := hz
    rw [prod_eq_zero (mem_univ i) hi, zero_mul, zero_mul]
  · exfalso
    apply hd
    refine mem_filter.mpr ⟨hl, ?_⟩
    rw [← hr]
    apply card_le_card
    intro i hi
    obtain ⟨hm, hn⟩ := mem_filter.mp hi
    refine mem_filter.mpr ⟨hm, ?_⟩
    intro he
    have h : ∀ e : Fin 5, colA e ≠ 1 → x 4 e = 0 := by decide
    exact hz ⟨i, by rw [he]; exact h _ hn⟩

#print axioms pruned
end FixedCounts
