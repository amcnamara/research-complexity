import Std

/- The accepted family, pattern projection, transported selector and one-copy
   replacement rule are explicit parameters. The family need not be a product. -/
namespace OracleSelector

variable {Table Index Pattern Port Message : Type}

private theorem realize (good : Table → Prop) (read : Table → Index → Pattern)
    (a : Pattern)
    (start : ∃ x, good x ∧ ∀ i, read x i = a)
    (move : ∀ x i, good x → read x i = a →
      ∃ y, good y ∧ read y i ≠ a ∧ ∀ j, j ≠ i → read y j = read x j)
    (pick : Index → Bool) (order : List Index) :
    ∃ y, good y ∧ ∀ j, (read y j = a ↔ ¬ (j ∈ order ∧ pick j = true)) := by
  classical
  induction order with
  | nil =>
    obtain ⟨x, hx, h⟩ := start
    exact ⟨x, hx, fun j => by simp [h j]⟩
  | cons i tail ih =>
    obtain ⟨x, hx, h⟩ := ih
    by_cases act : pick i = true ∧ i ∉ tail
    · obtain ⟨y, hy, diff, keep⟩ :=
        move x i hx ((h i).mpr (fun e => act.2 e.1))
      refine ⟨y, hy, ?_⟩
      intro j
      by_cases eq : j = i
      · subst j
        simp [diff, act.1]
      · simp [keep j eq, h j, eq]
    · refine ⟨x, hx, ?_⟩
      intro j
      by_cases eq : j = i
      · subst j
        rw [h i]
        simp only [List.mem_cons, true_or, and_iff_right, eq_self_iff_true]
        exact ⟨fun f e => act ⟨e, fun hi => f ⟨hi, e⟩⟩, fun f e => f e.2⟩
      · simp [h j, eq]

/-- On a repeated pattern, at least one attained setting isolates it.
    Sparsity is given as the impossibility of encoding all binary masks. -/
theorem singleton_of_repeat (good : Table → Prop) (read : Table → Index → Pattern)
    (a : Pattern) (sel : Table → Index → Port) (M : Pattern → Port → Message)
    (order : List Index) (cover : ∀ i, i ∈ order)
    (start : ∃ x, good x ∧ ∀ i, read x i = a)
    (sparse : ∀ F : (Index → Bool) → Table, (∀ p, good (F p)) →
      ∃ p q, p ≠ q ∧ F p = F q)
    (step : ∀ x i b, good x → read x i = a → M b (sel x i) = M a (sel x i) →
      ∃ y, good y ∧ read y i = b ∧ ∀ j, j ≠ i → read y j = read x j) :
    ∃ z, (∃ x i, good x ∧ read x i = a ∧ sel x i = z) ∧
      ∀ b, M b z = M a z → b = a := by
  classical
  apply Classical.byContradiction
  intro bad
  have move : ∀ x i, good x → read x i = a →
      ∃ y, good y ∧ read y i ≠ a ∧ ∀ j, j ≠ i → read y j = read x j := by
    intro x i hx hi
    have alt : ∃ b, M b (sel x i) = M a (sel x i) ∧ b ≠ a := by
      apply Classical.byContradiction
      intro noAlt
      apply bad
      refine ⟨sel x i, ⟨x, i, hx, hi, rfl⟩, ?_⟩
      intro b hb
      exact Classical.byContradiction (fun h => noAlt ⟨b, hb, h⟩)
    obtain ⟨b, hb, hne⟩ := alt
    obtain ⟨y, hy, at_i, keep⟩ := step x i b hx hi hb
    exact ⟨y, hy, fun h => hne (at_i.symm.trans h), keep⟩
  let existsFor := fun p => realize good read a start move p order
  let F := fun p => Classical.choose (existsFor p)
  have spec := fun p => Classical.choose_spec (existsFor p)
  obtain ⟨p, q, hpq, heq⟩ := sparse F (fun p => (spec p).1)
  apply hpq
  funext i
  have eq : (¬ (i ∈ order ∧ p i = true)) ↔ (¬ (i ∈ order ∧ q i = true)) := by
    have h : read (F p) i = read (F q) i := congrArg (fun x => read x i) heq
    exact ((spec p).2 i).symm.trans ((iff_of_eq (congrArg (· = a) h)).trans ((spec q).2 i))
  cases ep : p i <;> cases eq' : q i <;> simp_all only [cover i, true_and,
    Bool.false_eq_true, not_false_eq_true, not_true_eq_false, iff_false, iff_true,
    eq_self_iff_true]

end OracleSelector

#print axioms OracleSelector.singleton_of_repeat
