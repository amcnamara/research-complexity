import Std

/- The tags are independent of the inputs a,b. Each entry e has an
   arbitrary row set and an arbitrary column set. -/
namespace EntryDispatch

/-- A list of k representatives misses at least one of k+1 tags. -/
theorem missing (k : Nat) (f : Fin k → Fin (k + 1)) :
    ∃ j, ∀ e, f e ≠ j := by
  induction k with
  | zero => exact ⟨0, fun e => Fin.elim0 e⟩
  | succ k ih =>
    let p := (f (Fin.last k)).val
    let trim (i : Fin (k+2)) : Fin (k+1) :=
      ⟨if i.val < p then i.val else i.val - 1, by
        have hp : p < k+2 := (f (Fin.last k)).isLt
        split <;> omega⟩
    obtain ⟨j,hj⟩ := ih (fun e => trim (f e.castSucc))
    let v := if j.val < p then j.val else j.val + 1
    have hv : v < k+2 := by unfold v; split <;> omega
    refine ⟨⟨v,hv⟩, fun e he => ?_⟩
    by_cases eq : e.val = k
    · have hl : e = Fin.last k := Fin.ext eq
      have hp : p = v := by rw [hl] at he; exact congrArg Fin.val he
      unfold v at hp
      split at hp <;> omega
    · let e' : Fin k := ⟨e.val,by omega⟩
      apply hj e'
      change trim (f e'.castSucc) = j
      have hc : e'.castSucc = e := Fin.ext rfl
      rw [hc, he]
      apply Fin.ext
      change (if v < p then v else v - 1) = j.val
      unfold v
      split <;> (try split) <;> omega

variable {A B I E : Type}

/-- An unused representative tag gives an off-diagonal row
    witness for every entry in the selected mask. -/
theorem dispatch {k : Nat}
    (L : Fin k → Fin (k+1) → A → Prop) (R : Fin k → Fin (k+1) → B → Prop)
    (diag : ∀ i a b, ∃ e, L e i a ∧ R e i b) (a : A) :
    ∃ j, ∃ S : Fin k → Prop, (∀ e, S e → ∃ i, i ≠ j ∧ L e i a) ∧
      ∀ b, ∃ e, S e ∧ R e j b := by
  classical
  have rep : ∀ e, ∃ i, (∃ u, L e u a) → L e i a := by
    intro e
    by_cases h : ∃ u, L e u a
    · exact ⟨h.choose,fun _ => h.choose_spec⟩
    · exact ⟨0,fun h' => False.elim (h h')⟩
  let f := fun e => (rep e).choose
  obtain ⟨j,hj⟩ := missing k f
  refine ⟨j, fun e => L e j a, ?_, fun b => diag j a b⟩
  exact fun e he => ⟨f e,hj e,(rep e).choose_spec ⟨j,he⟩⟩

/-- The projected node forgets which row tag i different from j was used. -/
def project (j : I) (L : I → A → Prop) (R : I → B → Prop) (a : A) (b : B) : Prop :=
  (∃ i, i ≠ j ∧ L i a) ∧ R j b

theorem children (j : I)
    (L L₀ L₁ : I → A → Prop) (R R₀ R₁ : I → B → Prop)
    (cover : ∀ i a b, L i a → R j b → (L₀ i a ∧ R₀ j b) ∨ (L₁ i a ∧ R₁ j b))
    (a : A) (b : B) (h : project j L R a b) :
    project j L₀ R₀ a b ∨ project j L₁ R₁ a b := by
  obtain ⟨⟨i,hi,ha⟩,hb⟩ := h
  rcases cover i a b ha hb with h₀ | h₁
  · exact .inl ⟨⟨i,hi,h₀.1⟩,h₀.2⟩
  · exact .inr ⟨⟨i,hi,h₁.1⟩,h₁.2⟩

theorem answer (j : I) (L : I → A → Prop) (R : I → B → Prop)
    (valid : A → B → Prop)
    (fixed : ∀ i a b, i ≠ j → L i a → R j b → valid a b)
    (a : A) (b : B) (h : project j L R a b) : valid a b := by
  obtain ⟨⟨i,hi,ha⟩,hb⟩ := h
  exact fixed i a b hi ha hb

/-- If two entries cover three diagonal products, they cover one
    complete off-diagonal product even before routing. -/
theorem three (L : Bool → Fin 3 → A → Prop) (R : Bool → Fin 3 → B → Prop)
    (diag : ∀ i a b, ∃ e, L e i a ∧ R e i b) :
    ∃ i j, i ≠ j ∧ ∀ a b, ∃ e, L e i a ∧ R e j b := by
  classical
  apply Classical.byContradiction
  intro bad
  have seen : ∀ i, ∃ e, (∀ a, L e i a) ∧ ∀ b, R e i b := by
    intro i
    obtain ⟨j,hj⟩ : ∃ j, i ≠ j := by
      by_cases h : i = 0
      · exact ⟨1,by rw [h]; decide⟩
      · exact ⟨0,h⟩
    have choice : ∀ e, (∀ a, L e i a) ∨ ∀ b, R (!e) i b := by
      intro e
      by_cases h : ∀ a, L e i a
      · exact .inl h
      right
      have counter : ∃ a, ¬ L e i a := by
        apply Classical.byContradiction
        exact fun hn => h (fun a => Classical.byContradiction (fun ha => hn ⟨a,ha⟩))
      obtain ⟨a,ha⟩ := counter
      intro b
      obtain ⟨u,hu,hb⟩ := diag i a b
      have ne : u ≠ e := fun eq => ha (eq ▸ hu)
      have eq : u = !e := by cases u <;> cases e <;> simp at ne ⊢ <;> contradiction
      exact eq ▸ hb
    rcases choice false with lf | rt <;> rcases choice true with lt | rf
    · exfalso
      apply bad
      refine ⟨i,j,hj,fun a b => ?_⟩
      obtain ⟨e,_,hb⟩ := diag j a b
      exact ⟨e,by cases e; exact lf a; exact lt a,hb⟩
    · exact ⟨false,lf,rf⟩
    · exact ⟨true,lt,rt⟩
    · exfalso
      apply bad
      refine ⟨j,i,Ne.symm hj,fun a b => ?_⟩
      obtain ⟨e,ha,_⟩ := diag j a b
      exact ⟨e,ha,by cases e; exact rf b; exact rt b⟩
  let f := fun i => (seen i).choose
  have collision (a b c : Bool) : a = b ∨ a = c ∨ b = c := by
    revert a b c
    decide
  have pair : ∃ i j, i ≠ j ∧ f i = f j := by
    rcases collision (f 0) (f 1) (f 2) with h | h | h
    · exact ⟨0,1,by decide,h⟩
    · exact ⟨0,2,by decide,h⟩
    · exact ⟨1,2,by decide,h⟩
  obtain ⟨i,j,ne,eq⟩ := pair
  apply bad
  refine ⟨i,j,ne,fun a b => ⟨f i,(seen i).choose_spec.1 a,?_⟩⟩
  rw [eq]
  exact (seen j).choose_spec.2 b

#print axioms missing
#print axioms dispatch
#print axioms children
#print axioms answer
#print axioms three

end EntryDispatch
