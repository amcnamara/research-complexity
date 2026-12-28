import Small

/-! Pick whole obstructions greedily, removing all rows represented by
each witness from consideration. On stopping, a single default covers
the rest of the column. No injectivity of row on occurrences is needed. -/

noncomputable section
namespace JointReport

variable {Ω I J : Type*} [Fintype Ω]
variable (p : Law Ω) (A : J → Test Ω) (row : J → I)

/-- A single column. The index type J consists of its occurrences. -/
def Block (R : I → Prop) (W : Finset J) : Prop :=
  W.card ≤ 100 ∧ (∀ j ∈ W, R (row j)) ∧
    ¬ ∃ v, Cube v ∧ ∀ j ∈ W, 3/20 ≤ corr p (A j) v

lemma lowInBlock {R : I → Prop} {W : Finset J} (hw : Block p A row R W)
    (v : Ω → ℝ) (hv : Cube v) : ∃ j ∈ W, corr p (A j) v < 3/20 := by
  classical
  by_contra h
  exact hw.2.2 ⟨v, hv, fun j hj => le_of_not_gt (fun low => h ⟨j, hj, low⟩)⟩

def Pack [DecidableEq I] : ℕ → (I → Prop) → Prop
  | 0, _ => True
  | t+1, R => ∃ W, Block p A row R W ∧
      Pack t (fun i => R i ∧ i ∉ W.image row)

theorem packOrDefault [DecidableEq I] (t : ℕ) (R : I → Prop) :
    Pack p A row t R ∨
    ∃ E : Finset I, E.card < 100*t ∧ (∀ i ∈ E, R i) ∧
      ∃ v, Cube v ∧ ∀ j, R (row j) → row j ∉ E → 1/20 ≤ corr p (A j) v := by
  classical
  induction t generalizing R with
  | zero => exact Or.inl trivial
  | succ t ih =>
    by_cases found : ∃ W, Block p A row R W
    · obtain ⟨W, hw⟩ := found
      rcases ih (fun i => R i ∧ i ∉ W.image row) with pack | ⟨E, size, mem, v, hv, fit⟩
      · exact Or.inl ⟨W, hw, pack⟩
      right
      refine ⟨W.image row ∪ E, ?_, ?_, v, hv, ?_⟩
      · have cnt : (W.image row).card ≤ 100 := Finset.card_image_le.trans hw.1
        refine (Finset.card_union_le ..).trans_lt ?_
        rw [Nat.mul_succ, Nat.add_comm (100*t)]
        exact Nat.add_lt_add_of_le_of_lt cnt size
      · intro i hi
        rcases Finset.mem_union.mp hi with h | h
        · obtain ⟨j, hj, eq⟩ := Finset.mem_image.mp h
          exact eq ▸ hw.2.1 j hj
        exact (mem i h).1
      · intro j hj absent
        exact fit j ⟨hj, fun h => absent (Finset.mem_union_left _ h)⟩
          (fun h => absent (Finset.mem_union_right _ h))
    · let B := fun j : {j : J // R (row j)} => A j.val
      have loc : ∀ W : Finset {j : J // R (row j)}, W.card ≤ 100 →
          ∃ v, Cube v ∧ ∀ j ∈ W, 3/20 ≤ corr p (B j) v := by
        intro W size
        by_contra hn
        apply found
        refine ⟨W.image Subtype.val, Finset.card_image_le.trans size, ?_, ?_⟩
        · intro j hj
          obtain ⟨k, _, rfl⟩ := Finset.mem_image.mp hj
          exact k.property
        · rintro ⟨v, hv, fit⟩
          exact hn ⟨v, hv, fun j hj => fit j.val (Finset.mem_image_of_mem _ hj)⟩
      obtain ⟨v, hv, fit⟩ := small p B (3/20) loc
      right
      refine ⟨∅, by simp, by simp, v, hv, ?_⟩
      intro j hj _
      have q : 3/20 - 1/10 ≤ corr p (A j) v := fit ⟨j, hj⟩
      linarith

#print axioms lowInBlock
#print axioms packOrDefault
end JointReport
