import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.Max
import Mathlib.Algebra.Order.Ring.Nat

/-! One common data row, then one common exterior. The threshold
hardness hypothesis is instantiated by a positive count of guards. -/
namespace JointCompare
open Finset
open scoped Classical

variable {R C G : Type*} [Fintype G]

/-- Each guard accepts only at a missed column, and the guard, the
first screen, or a residual strict drop accounts for each row point.
The count threshold must miss a row when it rejects all columns. -/
theorem step [Fintype C] [Nonempty C]
    (rows A D : R → Finset G) (cols B : C → Finset G)
    (row : ∀ r, (univ : Finset G) ⊆ A r ∪ D r ∪ rows r)
    (col : ∀ c, cols c ⊆ B c)
    (hard : ∀ q : ℕ, (∀ c, (cols c).card ≤ q) → ∃ r, (rows r).card ≤ q) :
    ∃ r c, Fintype.card G ≤ (D r).card + (A r).card + (B c).card := by
  obtain ⟨c, _, hc⟩ := exists_max_image univ (fun c => (B c).card) univ_nonempty
  obtain ⟨r, hr⟩ := hard (B c).card fun d =>
    (card_le_card (col d)).trans (hc d (mem_univ d))
  refine ⟨r, c, ?_⟩
  have h := card_le_card (row r)
  rw [card_univ] at h
  have := card_union_le (A r ∪ D r) (rows r)
  have := card_union_le (A r) (D r)
  omega

/-- An endpoint is counted only if its actual record falls. -/
theorem changes (v : ℕ → ℕ) (f : ℕ → ℕ) (n : ℕ)
    (desc : ∀ i < n, v (i+1) + f i ≤ v i) :
    v n + ∑ i ∈ range n, f i ≤ v 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    have := ih fun i hi => desc i (Nat.lt_succ_of_lt hi)
    have := desc n (Nat.lt_succ_self _)
    rw [sum_range_succ]
    omega

/-- All steps use the same set of grid points. Integer form of the
averaging argument, with p the number of required drops per step. -/
theorem common [Nonempty G] (n p : ℕ) (D : ℕ → Finset G)
    (perStep : ∀ i < n, p ≤ (D i).card) :
    ∃ g : G, n * p ≤ Fintype.card G * ∑ i ∈ range n, if g ∈ D i then 1 else 0 := by
  let cnt (g : G) := ∑ i ∈ range n, if g ∈ D i then 1 else (0 : ℕ)
  obtain ⟨g, _, hg⟩ := exists_max_image univ cnt univ_nonempty
  refine ⟨g, ?_⟩
  calc
    n * p = ∑ _i ∈ range n, p := by simp
    _ ≤ ∑ i ∈ range n, (D i).card := sum_le_sum fun i hi =>
        perStep i (mem_range.mp hi)
    _ = ∑ x, cnt x := by
      unfold cnt
      rw [sum_comm]
      apply sum_congr rfl
      intro i _
      rw [← sum_filter]
      simp
    _ ≤ ∑ _x : G, cnt g := sum_le_sum hg
    _ = _ := by simp [cnt]

#print axioms step
#print axioms changes
#print axioms common
end JointCompare
