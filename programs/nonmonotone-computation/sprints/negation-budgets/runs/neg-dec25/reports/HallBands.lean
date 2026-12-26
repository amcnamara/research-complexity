import Std

/- The color test for one shore. Real columns are on the left of Sum.
   The right summand contains the private dummy columns. -/
namespace HallBands

variable {I J C : Type}

def Saturates {U V : Type} (E : U → V → Prop) : Prop :=
  ∃ f : U → V, (∀ u, E u (f u)) ∧ ∀ a b, f a = f b → a = b

def Guard (high : I → Prop) (col : I → C) : Prop :=
  ∀ i j, col i = col j → i = j ∨ high i ∨ high j

def Wire (E : I → J → Prop) (high : I → Prop) (col : I → C)
    (c : C) : Sum J C → Prop
  | .inl j => ∀ i, col i = c → high i ∨ E i j
  | .inr d => c = d ∧ ∀ i, col i = c → high i

theorem colorTest (E : I → J → Prop) (high : I → Prop) (col : I → C)
    (sep : Guard high col) :
    Saturates (Wire E high col) ↔
    Saturates (fun (i : {i : I // ¬high i}) j => E i.val j) := by
  classical
  constructor
  · rintro ⟨f, hf, inj⟩
    have takeReal (i : {i : I // ¬high i}) :
        ∃ j, f (col i.val) = Sum.inl j ∧ E i.val j := by
      have h := hf (col i.val)
      cases he : f (col i.val) with
      | inl j =>
        rw [he] at h
        exact ⟨j, rfl, (h i.val rfl).resolve_left i.property⟩
      | inr d =>
        rw [he] at h
        exact (i.property (h.2 i.val rfl)).elim
    let g := fun i => Classical.choose (takeReal i)
    have hg (i) : f (col i.val) = Sum.inl (g i) ∧ E i.val (g i) :=
      Classical.choose_spec (takeReal i)
    refine ⟨g, fun i => (hg i).2, ?_⟩
    intro a b eq
    have same : col a.val = col b.val := by
      apply inj
      rw [(hg a).1, (hg b).1, eq]
    apply Subtype.ext
    exact (sep _ _ same).resolve_right (fun h => h.elim a.property b.property)
  · rintro ⟨f, hf, inj⟩
    let used := fun c => ∃ i : {i : I // ¬high i}, col i.val = c
    let row := fun c (h : used c) => Classical.choose h
    have key (c) (h : used c) : col (row c h).val = c := Classical.choose_spec h
    let g : C → Sum J C := fun c =>
      if h : used c then .inl (f (row c h)) else .inr c
    refine ⟨g, ?_, ?_⟩
    · intro c
      by_cases h : used c
      · simp only [g, dif_pos h, Wire]
        intro i eq
        rcases sep i (row c h).val (eq.trans (key c h).symm) with e | hi | hr
        · exact Or.inr (e.symm ▸ hf (row c h))
        · exact Or.inl hi
        · exact ((row c h).property hr).elim
      · simp only [g, dif_neg h, Wire]
        refine ⟨True.intro, ?_⟩
        intro i eq
        apply Classical.byContradiction
        intro lo
        exact h ⟨⟨i, lo⟩, eq⟩
    · intro a b eq
      by_cases ha : used a <;> by_cases hb : used b <;>
        simp [g, ha, hb] at eq
      · have hr := inj _ _ eq
        exact (key a ha).symm.trans ((congrArg (fun i => col i.val) hr).trans (key b hb))
      · exact eq

/-- A counted Hall comparison on a set of rows. The hypotheses express
    the equal contributions of its isolated pairs to the two counts. -/
theorem sampledCuts {Rows : Type} (test : Rows → Prop)
    (size neighbors coreSize coreNeighbors pairs : Rows → Nat)
    (left : ∀ s, size s = coreSize s + pairs s)
    (right : ∀ s, neighbors s = coreNeighbors s + pairs s)
    (covers : ∀ s, ∃ t, test t ∧ coreSize s = coreSize t ∧ coreNeighbors s = coreNeighbors t)
    (pass : ∀ t, test t → size t ≤ neighbors t) :
    ∀ s, size s ≤ neighbors s := by
  intro s
  obtain ⟨t, ht, hs, hn⟩ := covers s
  have h := pass t ht
  rw [left t, right t] at h
  rw [left s, right s, hs, hn]
  omega

#print axioms colorTest
#print axioms sampledCuts
end HallBands
