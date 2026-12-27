import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Ring

/- A defective tile pays its width to an endpoint of a component.
   The two orientations and the continuation label are part of that endpoint. -/
namespace Prefix
open Finset

/-- The first and last low edges give two outer pieces. For one low edge
    the two pieces already partition the tile. Here d is a lower bound on
    the tile price and h is an upper bound on the low crossing count. -/
theorem flank {w i j d h : ℕ} (ij : i ≤ j) (jw : j ≤ w) (dw : d ≤ w)
    (low : 4 * h ≤ d) (pay : i < j → d ≤ i + (w - j) + h + h) :
    d ≤ 4 * i ∨ d ≤ 4 * (w - j) := by
  by_cases h' : i < j
  · specialize pay h'
    omega
  · omega

private theorem geometric (r m : ℕ) :
    (∑ s ∈ range m, r * 2 ^ s) + r = r * 2 ^ m := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [sum_range_succ, pow_succ, ← Nat.mul_assoc, ← ih]
    ring

/-- At most one charge per width below a cap. No restriction on missing widths. -/
theorem endpoint (S : Finset ℕ) (r cap : ℕ)
    (bound : ∀ s ∈ S, r * 2 ^ s ≤ cap) :
    ∑ s ∈ S, r * 2 ^ s ≤ 2 * cap := by
  by_cases empty : S.Nonempty
  · let k := S.max' empty
    have top : r * 2 ^ k ≤ cap := bound k (S.max'_mem empty)
    have sub : S ⊆ range (k+1) := by
      intro i h
      exact mem_range.mpr (Nat.lt_succ_of_le (le_max' _ _ h))
    have inc : (∑ s ∈ S, r * 2 ^ s) ≤ ∑ s ∈ range (k+1), r * 2 ^ s :=
      sum_le_sum_of_subset sub
    have g := geometric r (k+1)
    rw [pow_succ, ← Nat.mul_assoc] at g
    omega
  · simp [not_nonempty_iff_eq_empty.mp empty]

/-- Given the expensive tiles at every scale, select a scale with large
    total width free of defects for all choices together. Labels identify
    endpoint charges across scales. Each bit can have its own components. -/
theorem commonScale {Tile Label : Type} (r m target : ℕ)
    (tiles : ℕ → Finset Tile) (defect : ℕ → Tile → Prop)
    [∀ s, DecidablePred (defect s)]
    (labels : Finset Label) (cap : Label → ℕ) (pay : ℕ → Tile → Label)
    (mass : ∀ s < m, 2 * target ≤ ∑ _i ∈ tiles s, r * 2 ^ s)
    (charge : ∀ s < m, ∀ i ∈ tiles s, defect s i →
      pay s i ∈ labels ∧ r * 2 ^ s ≤ cap (pay s i))
    (once : ∀ s < m, ∀ i ∈ tiles s, ∀ j ∈ tiles s, defect s i →
      defect s j → pay s i = pay s j → i = j)
    (enough : (∑ p ∈ labels, 2 * cap p) < m * target) :
    ∃ s < m, target ≤ ∑ _i ∈ (tiles s).filter (fun i => ¬defect s i), r * 2 ^ s := by
  classical
  let bad := fun s => (tiles s).filter (defect s)
  let used := fun s => (bad s).image (pay s)
  let width := fun s : ℕ => r * 2 ^ s
  have eqn (s : ℕ) (hs : s < m) :
      (∑ _i ∈ bad s, width s) =
        ∑ p ∈ labels, if p ∈ used s then width s else 0 := by
    have sub : used s ⊆ labels := by
      intro p hp
      obtain ⟨i, hi, rfl⟩ := mem_image.mp hp
      obtain ⟨hit, hid⟩ := mem_filter.mp hi
      exact (charge s hs i hit hid).1
    have fresh : ∀ i ∈ bad s, ∀ j ∈ bad s, pay s i = pay s j → i = j := by
      intro i hi j hj
      obtain ⟨hit, hid⟩ := mem_filter.mp hi
      obtain ⟨hjt, hjd⟩ := mem_filter.mp hj
      exact once s hs i hit j hjt hid hjd
    have exactSet : labels.filter (fun p => p ∈ used s) = used s := by
      ext p
      simp only [mem_filter]
      exact and_iff_right_of_imp (fun h => sub h)
    rw [← sum_filter, exactSet, sum_image fresh]
  have upper : (∑ s ∈ range m, ∑ _i ∈ bad s, width s) ≤ ∑ p ∈ labels, 2 * cap p := by
    calc
      _ = ∑ s ∈ range m, ∑ p ∈ labels, if p ∈ used s then width s else 0 :=
        sum_congr rfl (fun s hs => eqn s (mem_range.mp hs))
      _ ≤ _ := by
        rw [sum_comm]
        apply sum_le_sum
        intro p _
        rw [← sum_filter]
        apply endpoint
        intro s hs
        obtain ⟨hsm, hsp⟩ := mem_filter.mp hs
        obtain ⟨i, hi, rfl⟩ := mem_image.mp hsp
        obtain ⟨hit, hid⟩ := mem_filter.mp hi
        exact (charge s (mem_range.mp hsm) i hit hid).2
  by_contra none
  have lower : (∑ _s ∈ range m, target) ≤ ∑ s ∈ range m, ∑ _i ∈ bad s, width s := by
    apply sum_le_sum
    intro s hs
    have lt := mem_range.mp hs
    have miss : ¬ target ≤ ∑ _i ∈ (tiles s).filter (fun i => ¬defect s i), r * 2 ^ s :=
      fun big => none ⟨s, lt, big⟩
    have partition := sum_filter_add_sum_filter_not (tiles s) (defect s) (fun _ => r * 2 ^ s)
    have total := mass s lt
    rw [← partition] at total
    have arithmetic (a b : ℕ) (en : 2 * target ≤ a + b) (no : ¬ target ≤ b) :
        target ≤ a := by omega
    exact arithmetic _ _ total miss
  rw [sum_const, card_range, nsmul_eq_mul, Nat.cast_id] at lower
  exact (not_lt_of_ge (lower.trans upper)) enough

#print axioms flank
#print axioms endpoint
#print axioms commonScale
end Prefix
