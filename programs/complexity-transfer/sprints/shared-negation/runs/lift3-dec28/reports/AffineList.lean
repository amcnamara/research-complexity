import Mathlib.Tactic

/-! Two pieces of the fixed-list argument.  The real entropy estimate and the
    sparse realization are separate hand proofs. -/
namespace LiftThree.AffineList

/-- A third word inside the coordinatewise union would miss a common change. -/
theorem pair_only {Y I : Type*} (c : Y → I → Bool)
    (meet : ∀ x y z, x ≠ y → x ≠ z → ∃ i, c x i ≠ c y i ∧ c x i ≠ c z i)
    {a b w : Y} (ok : ∀ i, c w i = c a i ∨ c w i = c b i) :
    w = a ∨ w = b := by
  by_contra! h
  obtain ⟨i, ha, hb⟩ := meet w a b h.1 h.2
  exact (ok i).elim ha hb

/-- A slice with the same number of completions for both members cannot isolate. -/
theorem distinct_profiles {Y I : Type*} (hits : Y → I → ℕ)
    (isolates : ∀ y z, y ≠ z → ∃ i, hits y i + hits z i = 1) :
    Function.Injective (fun y i => hits y i = 1) := by
  intro y z heq
  by_contra h
  obtain ⟨i, hi⟩ := isolates y z h
  have he : hits y i = 1 ↔ hits z i = 1 := Iff.of_eq (congrFun heq i)
  omega

def cost (h : ℕ) : ℚ := ((h : ℚ) + 2) / 2^h
def reserve (h : ℕ) : ℚ := ((h : ℚ) + 3) * 2 / 2^h

theorem step (h : ℕ) : reserve h = cost h + reserve (h+1) := by
  unfold reserve cost
  rw [pow_succ]
  push_cast
  ring

theorem telescope (m : ℕ) :
    ∑ j ∈ Finset.range m, cost (j+1) ≤ 4 := by
  have eq (n : ℕ) : (∑ j ∈ Finset.range n, cost (j+1)) + reserve (n+1) = 4 := by
    induction n with
    | zero => norm_num [reserve]
    | succ n ih =>
      rw [Finset.sum_range_succ, add_assoc, ← step]
      exact ih
  have h : 0 ≤ reserve (m+1) := by unfold reserve; positivity
  linarith [eq m]

def charge (m d : ℕ) : ℚ := if d < m then cost (m-d) else 0

theorem one_flat (m n : ℕ) :
    ∑ d ∈ Finset.range n, charge m d ≤ 4 := by
  have le : ∑ d ∈ Finset.range n, charge m d ≤
      ∑ d ∈ Finset.range (max n m), charge m d := by
    apply Finset.sum_le_sum_of_subset_of_nonneg (Finset.range_mono (le_max_left _ _))
    intro d _ _
    unfold charge cost
    split <;> positivity
  apply le.trans
  rw [← Finset.sum_subset (Finset.range_mono (le_max_right n m))
      (by intro d _ hn; simp only [Finset.mem_range] at hn
          exact if_neg hn : ∀ d ∈ Finset.range (max n m), d ∉ Finset.range m → charge m d = 0)]
  rw [← Finset.sum_range_reflect]
  apply le_trans _ (telescope m)
  apply Finset.sum_le_sum
  intro d hd
  simp only [Finset.mem_range] at hd
  rw [charge, if_pos (by omega), show m - (m - 1 - d) = d + 1 by omega]

theorem list_lower {k t : ℕ} (rank : ℕ → ℕ)
    (levels : ∀ d ∈ Finset.range (k+1), (k : ℚ) ≤
      ∑ i ∈ Finset.range t, charge (rank i) d) :
    (k : ℚ) * (k + 1) ≤ 4 * t := by
  have h := Finset.sum_le_sum levels
  rw [Finset.sum_comm] at h
  have h' := h.trans (Finset.sum_le_sum (fun i _ => one_flat (rank i) (k+1)))
  simpa [mul_comm] using h'

#print axioms pair_only
#print axioms distinct_profiles
#print axioms step
#print axioms telescope
#print axioms one_flat
#print axioms list_lower
end LiftThree.AffineList
