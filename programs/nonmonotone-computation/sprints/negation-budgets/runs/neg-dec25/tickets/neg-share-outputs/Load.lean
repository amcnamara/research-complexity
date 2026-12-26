import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Max
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-!
The pointwise charge at the last visit of each output word. T is a term
index. V indexes steps of a path, in chronological order. The support of
the counted shares depends on the entire path. Even the coefficients on
a path need not be bounded by one. The last application averages over
paths given a lower bound on expected charge at each step.
-/
noncomputable section
namespace WordLoad
open Finset
open scoped Classical

variable {T V Y Ω : Type*} [Fintype T] [Fintype V] [Fintype Y]
  [LinearOrder V] [Fintype Ω]

omit [LinearOrder V] in
theorem terminal (u : V → ℝ) (pay : ℝ)
    (once : ∀ i j, u i ≠ 0 → u j ≠ 0 → i = j)
    (cap : ∀ i, u i ≤ pay) (pos : 0 ≤ pay) :
    ∑ i, u i ≤ pay := by
  by_cases hx : ∃ i, u i ≠ 0
  · obtain ⟨i, hi⟩ := hx
    rw [sum_eq_single_of_mem i (mem_univ i)]
    · exact cap i
    · intro j _ hji
      by_contra hj
      exact hji (once j i hj hi)
  · have h0 : ∀ i, u i = 0 := by simpa using hx
    simpa [h0] using pos

theorem path (word : V → Y) (w cost : V → T → ℝ) (P : Y → ℝ)
    (npos : ∀ y, 0 ≤ P y) (nonneg : ∀ j t, 0 ≤ cost j t)
    (once : ∀ t i j, w i t ≠ 0 → w j t ≠ 0 → i = j)
    (persist : ∀ i j, i ≤ j → word i = word j → ∀ t, w i t ≤ cost j t)
    (limit : ∀ j, ∑ t, cost j t ≤ P (word j)) :
    ∑ i, ∑ t, w i t ≤ ∑ y, P y := by
  let hit (y : Y) (i : V) (t : T) := if word i = y then w i t else 0
  have slice (y : Y) : ∑ i, ∑ t, hit y i t ≤ P y := by
    let S := univ.filter fun i => word i = y
    by_cases h : S.Nonempty
    · let j := S.max' h
      have hy : word j = y := (mem_filter.mp (S.max'_mem h)).2
      rw [sum_comm]
      refine (sum_le_sum (s := univ) (g := cost j) ?_).trans ?_
      · intro t _
        refine terminal _ _ ?_ ?_ (nonneg j t)
        · intro a b ha hb
          apply once t a b
          · intro hz
            simp [hit, hz] at ha
          · intro hz
            simp [hit, hz] at hb
        · intro i
          by_cases hi : word i = y
          · have ij : i ≤ j := le_max' S i (mem_filter.mpr ⟨mem_univ i, hi⟩)
            simpa [hit, hi] using persist i j ij (hi.trans hy.symm) t
          · simpa [hit, hi] using nonneg j t
      · simpa [hy] using limit j
    · have miss (i : V) : word i ≠ y :=
        fun hi => h ⟨i, mem_filter.mpr ⟨mem_univ i, hi⟩⟩
      simpa [hit, miss] using npos y
  calc
    _ = ∑ y, ∑ i, ∑ t, hit y i t := by
      rw [sum_comm (s := (univ : Finset Y))]
      refine sum_congr rfl fun i _ => ?_
      rw [sum_comm]
      simp [hit]
    _ ≤ _ := sum_le_sum fun y _ => slice y

theorem average (p : Ω → ℝ) (word : Ω → V → Y) (w cost : Ω → V → T → ℝ)
    (P : Y → ℝ) (q : V → ℝ)
    (prob : ∀ a, 0 ≤ p a) (total : ∑ a, p a = 1)
    (npos : ∀ y, 0 ≤ P y) (nonneg : ∀ a j t, 0 ≤ cost a j t)
    (once : ∀ a t i j, w a i t ≠ 0 → w a j t ≠ 0 → i = j)
    (persist : ∀ a i j, i ≤ j → word a i = word a j → ∀ t, w a i t ≤ cost a j t)
    (limit : ∀ a j, ∑ t, cost a j t ≤ P (word a j))
    (step : ∀ i, q i ≤ ∑ a, p a * ∑ t, w a i t) :
    ∑ i, q i ≤ ∑ y, P y := by
  calc
    _ ≤ ∑ i, ∑ a, p a * ∑ t, w a i t := sum_le_sum fun i _ => step i
    _ = ∑ a, p a * ∑ i, ∑ t, w a i t := by simp_rw [mul_sum]; rw [sum_comm]
    _ ≤ ∑ a, p a * ∑ y, P y := sum_le_sum fun a _ =>
      mul_le_mul_of_nonneg_left (path _ _ _ _ npos (nonneg a) (once a)
        (persist a) (limit a)) (prob a)
    _ = _ := by rw [← sum_mul, total, one_mul]

#print axioms terminal
#print axioms path
#print axioms average
end WordLoad
