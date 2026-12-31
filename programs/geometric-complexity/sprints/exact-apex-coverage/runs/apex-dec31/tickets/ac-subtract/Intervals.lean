import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Unit cells are sampled at integer and half-integer parameters,
   indexed after doubling. No differentiation or tie-breaking. -/
namespace ApexIntervals
open Finset
noncomputable section

abbrev Sample := ℕ → ℝ

def Safe (f : Sample) (i : ℕ) : Prop :=
  f (2*i) + f (2*(i+1)) ≤ 2*f (2*i+1)

def Interval (f : Sample) : Prop :=
  ∀ i j k : ℕ, i ≤ j → j ≤ k → 0 < f (2*i) → 0 < f (2*k) → 0 < f (2*j)

def cut (f : Sample) : Sample := fun n => max (f n) 0

theorem crossing {f : Sample} {i : ℕ} (concave : Safe f i)
    (gap : ¬ Safe (cut f) i) :
    (f (2*i) ≤ 0 ∧ 0 < f (2*(i+1))) ∨ (0 < f (2*i) ∧ f (2*(i+1)) ≤ 0) := by
  by_cases l : 0 < f (2*i)
  · by_cases r : 0 < f (2*(i+1))
    · exfalso
      apply gap
      unfold Safe cut
      rw [max_eq_left l.le, max_eq_left r.le]
      exact concave.trans (by linarith [le_max_left (f (2*i+1)) 0])
    · exact Or.inr ⟨l, le_of_not_gt r⟩
  · by_cases r : 0 < f (2*(i+1))
    · exact Or.inl ⟨le_of_not_gt l, r⟩
    · exfalso
      apply gap
      unfold Safe cut
      rw [max_eq_right (le_of_not_gt l), max_eq_right (le_of_not_gt r)]
      linarith [le_max_right (f (2*i+1)) 0]

def bad (N : ℕ) (f : Sample) : Finset ℕ := by
  classical
  exact (range N).filter fun i => ¬ Safe f i

theorem two (N : ℕ) (f : Sample) (h : Interval f) (concave : ∀ i, Safe f i) :
    (bad N (cut f)).card ≤ 2 := by
  classical
  let U := (range N).filter fun i => f (2*i) ≤ 0 ∧ 0 < f (2*(i+1))
  let V := (range N).filter fun i => 0 < f (2*i) ∧ f (2*(i+1)) ≤ 0
  have u : U.card ≤ 1 := by
    apply card_le_one.mpr
    intro i hi j hj
    have x := (mem_filter.mp hi).2
    have y := (mem_filter.mp hj).2
    rcases lt_trichotomy i j with a|a|a
    · exact False.elim ((not_lt.mpr y.1) (h (i+1) j (j+1) a (by omega) x.2 y.2))
    · exact a
    · exact False.elim ((not_lt.mpr x.1) (h (j+1) i (i+1) a (by omega) y.2 x.2))
  have v : V.card ≤ 1 := by
    apply card_le_one.mpr
    intro i hi j hj
    have x := (mem_filter.mp hi).2
    have y := (mem_filter.mp hj).2
    rcases lt_trichotomy i j with a|a|a
    · exact False.elim ((not_lt.mpr x.2) (h i (i+1) j (by omega) a x.1 y.1))
    · exact a
    · exact False.elim ((not_lt.mpr y.2) (h j (j+1) i (by omega) a y.1 x.1))
  have sub : bad N (cut f) ⊆ U ∪ V := by
    intro i hi
    obtain ⟨ir, ig⟩ := mem_filter.mp hi
    apply mem_union.mpr
    rcases crossing (concave i) ig with a|a
    · exact Or.inl (mem_filter.mpr ⟨ir,a⟩)
    · exact Or.inr (mem_filter.mpr ⟨ir,a⟩)
  exact (card_le_card sub).trans ((card_union_le U V).trans (by omega))

theorem nonneg_sum {f g : Sample} {i : ℕ} (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hf : Safe f i) (hg : Safe g i) : Safe (fun n => a*f n+b*g n) i := by
  simp only [Safe] at *
  linarith [mul_le_mul_of_nonneg_left hf ha, mul_le_mul_of_nonneg_left hg hb]

theorem meet {f g : Sample} {i : ℕ} (hf : Safe f i) (hg : Safe g i) :
    Safe (fun n => min (f n) (g n)) i := by
  simp only [Safe] at *
  rcases le_total (f (2*i+1)) (g (2*i+1)) with h|h
  · rw [min_eq_left h]
    exact le_trans (add_le_add (min_le_left _ _) (min_le_left _ _)) hf
  · rw [min_eq_right h]
    exact le_trans (add_le_add (min_le_right _ _) (min_le_right _ _)) hg

theorem budget (N : ℕ) (fs : List Sample)
    (hf : ∀ f ∈ fs, Interval f ∧ ∀ i, Safe f i) :
    ∃ E : Finset ℕ, E.card ≤ 2 * fs.length ∧
      ∀ i ∈ range N, i ∉ E → ∀ f ∈ fs, Safe (cut f) i := by
  classical
  induction fs with
  | nil => exact ⟨∅, by simp, by simp⟩
  | cons f fs ih =>
    obtain ⟨E, cost, prop⟩ := ih (fun g hg => hf g (List.mem_cons_of_mem _ hg))
    have hh := hf f (by simp)
    refine ⟨bad N (cut f) ∪ E, ?_, ?_⟩
    · apply (card_union_le _ _).trans
      rw [List.length_cons]
      have := two N f hh.1 hh.2
      omega
    · intro i hi ne g hg
      rcases List.mem_cons.mp hg with rfl|mem
      · by_contra gap
        exact ne (mem_union.mpr (Or.inl (mem_filter.mpr ⟨hi, gap⟩)))
      · exact prop i hi (fun h => ne (mem_union.mpr (Or.inr h))) g mem

/-- The parabola price at integer parameter i or the next half. -/
theorem endpoints (i j : ℤ) :
    2*i*j-j^2 ≤ i^2 ∧ (2*i+1)*j-j^2 ≤ i^2+i := by
  have h : 0 ≤ (j-i)*(j-i-1) := by
    rcases le_or_gt j i with h|h
    · exact mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
    · exact mul_nonneg (by omega) (by omega)
  constructor <;> nlinarith [sq_nonneg (j-i)]

theorem unit (i : ℝ) : i^2+(i+1)^2-2*(i^2+i) = 1 := by ring

theorem strict_gap (l r m l' r' m' ε : ℝ)
    (strict : 4*ε < 1) (curv : 1 ≤ l+r-2*m)
    (hl : l-ε ≤ l') (hr : r-ε ≤ r') (hm : m' ≤ m+ε) :
    2*m' < l'+r' := by linarith

theorem transfer (N : ℕ) (fs : List Sample) (other : Finset ℕ) (target : Sample)
    (hf : ∀ f ∈ fs, Interval f ∧ ∀ i, Safe f i)
    (process : ∀ i ∈ range N, i ∉ other →
      (∀ f ∈ fs, Safe (cut f) i) → Safe target i)
    (demand : ∀ i ∈ range N, ¬ Safe target i) :
    N ≤ 2 * fs.length + other.card := by
  obtain ⟨E, cost, prop⟩ := budget N fs hf
  have sub : range N ⊆ E ∪ other := by
    intro i hi
    by_contra n
    exact demand i hi (process i hi (fun h => n (mem_union.mpr (.inr h)))
      (prop i hi (fun h => n (mem_union.mpr (.inl h)))))
  have h := (card_le_card sub).trans (card_union_le E other)
  rw [card_range] at h
  omega

#print axioms crossing
#print axioms two
#print axioms nonneg_sum
#print axioms meet
#print axioms budget
#print axioms endpoints
#print axioms unit
#print axioms strict_gap
#print axioms transfer

end
end ApexIntervals
