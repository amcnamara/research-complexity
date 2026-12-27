import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Data.Finset.Max

/-!
Each pair of successive pieces of a physical trace gives a time span.
Exceptional intervals can contain many spans. The bound below charges
the exceptional intervals as a set, regardless of this multiplicity.
-/
namespace SparseLift
open Finset

abbrev Span := ℕ × ℕ
def points (s : Span) := Icc s.1 s.2
def width (s : Span) := s.2 + 1 - s.1
def fat (s : Span) := Icc (s.1 - width s) (s.2 + width s)
def inside (s t : Span) := t.1 ≤ s.1 ∧ s.2 ≤ t.2
def overlaps (s t : Span) := s.1 ≤ t.2 ∧ t.1 ≤ s.2

theorem fat_mono {s t : Span} (sub : inside s t) : fat s ⊆ fat t := by
  unfold inside at sub
  intro i hi
  simp only [fat, mem_Icc, width] at hi ⊢
  omega

theorem fat_jump {s t : Span} (touch : overlaps s t) (grow : 2*width s ≤ width t) :
    fat s ⊆ fat t := by
  unfold overlaps at touch
  unfold width at grow
  intro i hi
  simp only [fat, mem_Icc, width] at hi ⊢
  omega

theorem card_fat (s : Span) : (fat s).card ≤ 3 * width s := by
  simp only [fat, Nat.card_Icc, width]
  omega

/-- A large span lies in an exceptional interval or meets a span at
least twice as long. A maximal width through each dilated point suffices. -/
theorem absorption (spans exceptions : Finset Span) (B : ℕ)
    (step : ∀ s ∈ spans, B < width s →
      (∃ t ∈ exceptions, inside s t) ∨
      (∃ t ∈ spans, overlaps s t ∧ 2 * width s ≤ width t)) :
    (spans.biUnion points).card ≤ spans.card * B + 3 * ∑ t ∈ exceptions, width t := by
  let small := spans.filter (fun s => width s ≤ B)
  have cover : spans.biUnion points ⊆ small.biUnion points ∪ exceptions.biUnion fat := by
    intro i hi
    obtain ⟨s, hs, is⟩ := mem_biUnion.mp hi
    by_cases h : width s ≤ B
    · exact mem_union_left _ (mem_biUnion.mpr ⟨s, mem_filter.mpr ⟨hs,h⟩, is⟩)
    apply mem_union_right
    let candidates := spans.filter (fun t => i ∈ fat t)
    have start : s ∈ candidates := by
      refine mem_filter.mpr ⟨hs, ?_⟩
      simp only [points, mem_Icc] at is
      simp only [fat, mem_Icc]
      omega
    obtain ⟨t, ht, best⟩ := exists_max_image candidates width ⟨s, start⟩
    obtain ⟨member, it⟩ := mem_filter.mp ht
    have bt : B < width t := lt_of_lt_of_le (Nat.lt_of_not_ge h) (best s start)
    rcases step t member bt with ⟨u, hu, sub⟩ | ⟨u, hu, touch, grow⟩
    · exact mem_biUnion.mpr ⟨u, hu, fat_mono sub it⟩
    · have bad := best u (mem_filter.mpr ⟨hu, fat_jump touch grow it⟩)
      omega
  have left : (small.biUnion points).card ≤ spans.card * B := by
    have h := card_biUnion_le_card_mul small points B (fun t ht => by
      simpa only [points, Nat.card_Icc, width] using (mem_filter.mp ht).2)
    exact h.trans (Nat.mul_le_mul_right B (card_filter_le _ _))
  have right : (exceptions.biUnion fat).card ≤ 3 * ∑ t ∈ exceptions, width t := by
    rw [Finset.mul_sum]
    exact card_biUnion_le.trans (sum_le_sum fun t _ => card_fat t)
  exact (card_le_card cover).trans ((card_union_le _ _).trans (Nat.add_le_add left right))

#print axioms absorption

end SparseLift
