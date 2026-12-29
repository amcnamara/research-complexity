import Mathlib.Tactic

/-! The finite counting argument for repeated roots.  The graph construction,
    parity elimination, monotone thresholds and gate bounds are hand proofs. -/
namespace LiftThree.RootBudget

def bucket (w s c : ℕ) := min (s / w) c

theorem group_cap (w s c a : ℕ) (hw : 0 < w) (hs : w * a ≤ s)
    (hc : a ≤ c) : a ≤ bucket w s c := by
  apply le_min _ hc
  rw [Nat.le_div_iff_mul_le hw, Nat.mul_comm]
  exact hs

theorem raise_one (w s c : ℕ) (hw : 0 < w) (h : w * (c + 1) ≤ s) :
    bucket w s (c + 1) = bucket w s c + 1 := by
  have h' := group_cap w s (c+1) (c+1) hw h le_rfl
  unfold bucket at *
  omega

open Finset

/-- For an arbitrary tuple, test the subset of indices in each common class. -/
theorem pool_bound {I C : Type*} [DecidableEq C]
    (t : Finset I) (f : I → C) (j : I → ℕ) (s cost : C → ℕ) (w : ℕ) (hw : 0 < w)
    (hs : ∀ c ∈ t.image f, w * ∑ i ∈ t with f i = c, j i ≤ s c)
    (hc : ∀ c ∈ t.image f, ∑ i ∈ t with f i = c, j i ≤ cost c) :
    ∑ i ∈ t, j i ≤ ∑ c ∈ t.image f, bucket w (s c) (cost c) := by
  calc
    _ = ∑ c ∈ t.image f, ∑ i ∈ t with f i = c, j i :=
      (sum_fiberwise_of_maps_to (s := t) (t := t.image f) (g := f)
        (fun i hi => mem_image_of_mem f hi) j).symm
    _ ≤ _ := sum_le_sum fun c h => group_cap _ _ _ _ hw (hs c h) (hc c h)

/-- A family of distinct components can pay all its demands together. -/
theorem combine {C : Type*} (u : Finset C) (s cost : C → ℕ) (w : ℕ) :
    w * ∑ c ∈ u, bucket w (s c) (cost c) ≤ ∑ c ∈ u, s c ∧
    ∑ c ∈ u, bucket w (s c) (cost c) ≤ ∑ c ∈ u, cost c := by
  rw [mul_sum]
  constructor
  · exact sum_le_sum fun c _ =>
      (Nat.mul_le_mul_left w (min_le_left _ _)).trans (Nat.mul_div_le (s c) w)
  · exact sum_le_sum fun c _ => min_le_right _ _

theorem odd_at_node {p x y : ZMod 2} (e : x + y = p) (h : x = y) :
    p = 0 := by
  rw [← e,h]
  fin_cases y <;> decide

#print axioms group_cap
#print axioms raise_one
#print axioms pool_bound
#print axioms combine
#print axioms odd_at_node
end LiftThree.RootBudget
