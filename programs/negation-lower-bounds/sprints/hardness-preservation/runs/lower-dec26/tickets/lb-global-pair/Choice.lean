import Mathlib.Data.Fintype.Card

namespace OrbitChoice

variable {V : Type} (H X : V → V → Prop)

def carries (g : Equiv.Perm V) : Prop :=
  ∀ x y, H x y ↔ X (g x) (g y)

/-- With the earlier images fixed, the extendible next images are
    exactly the translates of the orbit under the pointwise stabilizer. -/
theorem next_image (g : Equiv.Perm V) (ok : carries H X g)
    (P : V → Prop) (i j : V) :
    (∃ a : Equiv.Perm V, carries H H a ∧
      (∀ u, P u → a u = u) ∧ a i = j) ↔
    (∃ f : Equiv.Perm V, carries H X f ∧
      (∀ u, P u → f u = g u) ∧ f i = g j) := by
  constructor
  · rintro ⟨a, ha, fix, hit⟩
    refine ⟨a.trans g, ?_, ?_, congrArg g hit⟩
    · exact fun x y => (ha x y).trans (ok (a x) (a y))
    · exact fun u hu => congrArg g (fix u hu)
  · rintro ⟨f, hf, same, hit⟩
    refine ⟨f.trans g.symm, ?_, ?_, ?_⟩
    · intro x y
      change H x y ↔ H (g.symm (f x)) (g.symm (f y))
      rw [ok (g.symm (f x)) (g.symm (f y))]
      simpa using hf x y
    · intro u hu
      exact g.symm_apply_eq.mpr (same u hu)
    · exact g.symm_apply_eq.mpr hit

/-- A choice that preserves extendibility at each proper prefix
    gives one common permutation carrying all choices. -/
theorem all_images {n : ℕ} (T Y : Fin n → Fin n → Prop)
    (choice : Fin n → Fin n)
    (start : ∃ g, carries T Y g)
    (step : ∀ (i : Fin n) (g : Equiv.Perm (Fin n)), carries T Y g →
      (∀ j, j < i → g j = choice j) →
      ∃ a : Equiv.Perm (Fin n), carries T T a ∧
        (∀ j, j < i → a j = j) ∧ g (a i) = choice i) :
    ∃ g, carries T Y g ∧ ∀ i, g i = choice i := by
  have pref : ∀ k : ℕ, k ≤ n →
      ∃ g, carries T Y g ∧ ∀ j : Fin n, j.val < k → g j = choice j := by
    intro k hk
    induction k with
    | zero =>
      obtain ⟨g, hg⟩ := start
      exact ⟨g, hg, fun _ h => False.elim (Nat.not_lt_zero _ h)⟩
    | succ k ih =>
      let i : Fin n := ⟨k, hk⟩
      obtain ⟨g, hg, hs⟩ := ih (Nat.le_of_succ_le hk)
      obtain ⟨a, ha, hfix, hhit⟩ := step i g hg (fun j hj => hs j hj)
      obtain ⟨f, hf, heq, hfi⟩ :=
        (next_image T Y g hg (fun j => j < i) i (a i)).mp ⟨a, ha, hfix, rfl⟩
      refine ⟨f, hf, ?_⟩
      intro j hj
      rcases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ hj) with hlt | hEq
      · exact (heq j hlt).trans (hs j hlt)
      · have e : j = i := Fin.ext hEq
        rw [e, hfi, hhit]
  obtain ⟨g, hg, h⟩ := pref n le_rfl
  exact ⟨g, hg, fun i => h i i.isLt⟩

#print axioms next_image
#print axioms all_images
end OrbitChoice
