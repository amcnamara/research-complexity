import Mathlib.Data.Finset.Card

/-! A descent is indexed by its zero-based slot. Each block of m slots
represents one label. A literal tests a threshold of the slot. -/
namespace UnaryDiagonal

def allows (ones zeros : Finset ℕ) (t : ℕ) : Prop :=
  (∀ i ∈ ones, i < t) ∧ (∀ i ∈ zeros, t ≤ i)

def sensitive (m lo hi v : ℕ) : Prop :=
  ∃ x y : ℕ, v*m ≤ x ∧ x < (v+1)*m ∧ v*m ≤ y ∧ y < (v+1)*m ∧
    (lo ≤ x ∧ x ≤ hi) ∧ ¬ (lo ≤ y ∧ y ≤ hi)

theorem cylinder (ones zeros : Finset ℕ) (bound : ℕ) :
    ∃ lo hi, ∀ t ≤ bound, allows ones zeros t ↔ lo ≤ t ∧ t ≤ hi := by
  induction ones using Finset.induction_on with
  | empty =>
    induction zeros using Finset.induction_on with
    | empty =>
      exact ⟨0, bound, fun t ht => by simp [allows, ht]⟩
    | @insert i s _ ih =>
      obtain ⟨lo, hi, h⟩ := ih
      refine ⟨lo, min hi i, ?_⟩
      intro t ht
      have h' : (∀ j ∈ s, t ≤ j) ↔ lo ≤ t ∧ t ≤ hi := by simpa [allows] using h t ht
      simp [allows, h', le_min, and_comm, and_left_comm, and_assoc]
  | @insert i s _ ih =>
    obtain ⟨lo, hi, h⟩ := ih
    refine ⟨max lo (i+1), hi, ?_⟩
    intro t ht
    rw [show allows (insert i s) zeros t ↔ i < t ∧ allows s zeros t by
      simp [allows, and_assoc], h t ht, max_le_iff]
    omega

theorem boundary (m lo hi v : ℕ) (h : sensitive m lo hi v) :
    v = lo/m ∨ v = hi/m := by
  obtain ⟨x, y, hx, hx', hy, hy', inside, outside⟩ := h
  by_cases hleft : y < lo
  · left
    exact (Nat.div_eq_of_lt_le (by omega) (by omega)).symm
  · right
    exact (Nat.div_eq_of_lt_le (by omega) (by omega)).symm

theorem atMostTwo (m lo hi : ℕ) (S : Finset ℕ)
    (h : ∀ v ∈ S, sensitive m lo hi v) : S.card ≤ 2 := by
  have sub : S ⊆ {lo/m, hi/m} := by
    intro v hv
    simpa using boundary m lo hi v (h v hv)
  apply (Finset.card_le_card sub).trans
  simpa using Finset.card_insert_le (lo/m) {hi/m}

#print axioms cylinder
#print axioms boundary
#print axioms atMostTwo
end UnaryDiagonal
