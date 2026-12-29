import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Data.Nat.Basic
import Mathlib.Algebra.Order.Ring.Nat

namespace LiveMixing

/-- An increasing chain cannot use a positive function twice for a rise. -/
theorem differentClamp {X U : Type} [Preorder X] (f : U → X → Bool)
    (pos : ∀ u, Monotone (f u)) {u v : U} {a b c d : X}
    (first : f u a < f u b) (chain : b ≤ c) (second : f v c < f v d) :
    u ≠ v := by
  rintro rfl
  have more := lt_of_le_of_lt (pos u chain) second
  cases e : f u b
  · rw [e] at first
    exact (not_lt_of_ge (Bool.false_le _)) first
  · rw [e] at more
    exact (not_lt_of_ge (Bool.le_true _)) more

/-- The alternatives in (19) are tagged by physical index. Every tag
defines one monotone function on raw inputs, across the whole chain. -/
theorem totalFreedom {X U : Type} [Preorder X] (f : U → X → Bool)
    (pos : ∀ u, Monotone (f u)) (a b : ℕ → X) (steps : Finset ℕ)
    (chain : ∀ i ∈ steps, ∀ j ∈ steps, i < j → b i ≤ a j)
    (tags : Finset U) (sees : ℕ → Finset U)
    (sub : ∀ i ∈ steps, sees i ⊆ tags)
    (rise : ∀ i ∈ steps, ∀ u ∈ sees i, f u (a i) < f u (b i)) :
    ∑ i ∈ steps, (sees i).card ≤ tags.card := by
  classical
  have sep : steps.toSet.PairwiseDisjoint sees := by
    intro i hi j hj neq
    apply Finset.disjoint_left.mpr
    intro u left right
    rcases lt_or_gt_of_ne neq with h | h
    · exact differentClamp f pos (rise i hi u left) (chain i hi j hj h)
        (rise j hj u right) rfl
    · exact differentClamp f pos (rise j hj u right) (chain j hj i hi h)
        (rise i hi u left) rfl
  rw [← Finset.card_biUnion sep]
  apply Finset.card_le_card
  intro u hu
  obtain ⟨i, hi, mem⟩ := Finset.mem_biUnion.mp hu
  exact sub i hi mem

variable {I : Type} [DecidableEq I]

/-- Legal orders are built by adjoining the last element. The cost counts
settings already deduplicated at that step of the order. -/
inductive Schedule (legal : Finset I → I → Prop) (cost : Finset I → I → ℕ) :
    Finset I → ℕ → Prop where
  | empty : Schedule legal cost ∅ 0
  | last {S : Finset I} {i : I} {r : ℕ} (prev : Schedule legal cost S r)
      (fresh : i ∉ S) (allowed : legal S i) :
      Schedule legal cost (insert i S) (r + cost S i)

def Fits (legal : Finset I → I → Prop) (cost : Finset I → I → ℕ)
    (S : Finset I) (q : ℕ) := ∃ r ≤ q, Schedule legal cost S r

/-- Formula (16). Only upper threshold queries on the costs are used. -/
theorem fits_iff (legal : Finset I → I → Prop) (cost : Finset I → I → ℕ)
    (T : Finset I) (q : ℕ) :
    Fits legal cost T q ↔ T = ∅ ∨
      ∃ i ∈ T, legal (T.erase i) i ∧
        ∃ h ≤ q, Fits legal cost (T.erase i) (q-h) ∧ cost (T.erase i) i ≤ h := by
  constructor
  · rintro ⟨r, hr, hist⟩
    cases hist with
    | empty => exact Or.inl rfl
    | @last S i r prev fresh allowed =>
      refine Or.inr ⟨i, Finset.mem_insert_self _ _, ?_⟩
      rw [Finset.erase_insert fresh]
      exact ⟨allowed, cost S i, by omega, ⟨r, by omega, prev⟩, le_rfl⟩
  · rintro (rfl | ⟨i, hi, ok, h, hq, ⟨r, hr, prev⟩, lim⟩)
    · exact ⟨0, Nat.zero_le _, .empty⟩
    · have step := Schedule.last prev (show i ∉ T.erase i by simp) ok
      rw [Finset.insert_erase hi] at step
      exact ⟨_, by omega, step⟩

/-- Summed task quotients bracket the raw count. The inputs low and high
are consequences of the separate Euclidean divisions. -/
theorem interval (h b width tasks flags total : ℕ)
    (hpos : 0 < h)
    (low : h * flags ≤ total) (high : total ≤ h * (flags + tasks))
    (left : b * width ≤ flags) (right : flags < b * width + width) :
    h * (b * width) ≤ total ∧
      total < h * (b * width) + h * (width + tasks) := by
  constructor
  · exact (Nat.mul_le_mul_left _ left).trans low
  · rw [← Nat.mul_add, ← Nat.add_assoc]
    exact lt_of_le_of_lt high (Nat.mul_lt_mul_of_pos_left (Nat.add_lt_add_right right _) hpos)

#print axioms differentClamp
#print axioms totalFreedom
#print axioms fits_iff
#print axioms interval

end LiveMixing
