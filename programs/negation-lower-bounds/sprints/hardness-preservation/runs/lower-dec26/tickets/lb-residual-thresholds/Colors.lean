import Std.Tactic

/- Pigeonhole the *winning* witnesses. Each observer charges its
   own row of the same color, all against one simultaneous deletion. -/
namespace WitnessColor

variable {I J C X B : Type}

private theorem split (xs : List I) (p : I → Bool) :
    (xs.filter p).length + (xs.filter fun i => !(p i)).length = xs.length := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    cases h : p x <;> simp [h] <;> omega

theorem plenty (color : I → C) (cs : List C) (xs : List I) (n : Nat)
    (distinct : xs.Nodup) (cover : ∀ i ∈ xs, color i ∈ cs)
    (many : cs.length * n < xs.length) :
    ∃ (ys : List I) (c : C), ys.Nodup ∧ n < ys.length ∧
      ∀ i ∈ ys, i ∈ xs ∧ color i = c := by
  classical
  induction cs generalizing xs with
  | nil =>
    cases xs with
    | nil => simp at many
    | cons x xs => simpa using cover x (by simp)
  | cons c cs ih =>
    let p := fun i => decide (color i = c)
    by_cases yes : n < (xs.filter p).length
    · refine ⟨xs.filter p, c, List.Pairwise.filter p distinct, yes, ?_⟩
      intro i hi
      simpa [p] using (List.mem_filter.mp hi)
    let zs := xs.filter fun i => !(p i)
    have rest : ∀ i ∈ zs, color i ∈ cs := by
      intro i hi
      obtain ⟨mem,ne⟩ := List.mem_filter.mp hi
      exact (List.mem_cons.mp (cover i mem)).resolve_left (by simpa [p] using ne)
    have size : cs.length * n < zs.length := by
      have h : (xs.filter p).length + zs.length = xs.length := split xs p
      rw [List.length_cons,Nat.succ_mul] at many
      omega
    obtain ⟨ys,d,dy,ly,fy⟩ := ih zs (List.Pairwise.filter _ distinct) rest size
    exact ⟨ys,d,dy,ly,fun i hi => ⟨(List.mem_filter.mp (fy i hi).1).1,(fy i hi).2⟩⟩

theorem assign (first : J) (ys : List I) (js : List J)
    (distinct : ys.Nodup) (fit : js.length ≤ ys.length) :
    ∃ f : I → J, ∀ j ∈ js, ∃ i ∈ ys, f i = j := by
  classical
  induction js generalizing ys with
  | nil => exact ⟨fun _ => first,by simp⟩
  | cons j js ih =>
    cases ys with
    | nil => simp at fit
    | cons y ys =>
      obtain ⟨absent,dy⟩ := List.nodup_cons.mp distinct
      obtain ⟨f,hf⟩ := ih ys dy (by simpa using fit)
      refine ⟨fun i => if i = y then j else f i, ?_⟩
      intro l hl
      rcases List.mem_cons.mp hl with h | h
      · exact ⟨y,by simp,by simp [h]⟩
      obtain ⟨i,mem,eq⟩ := hf l h
      have ne : i ≠ y := by rintro rfl; exact absent mem
      exact ⟨i,List.mem_cons.mpr (.inr mem),by simp [ne,eq]⟩

/-- The control g need only be constant across the selected sample.
    The local comparison concerns the actual j-th answer on witness i
    versus the losing word omitting the j-th private point in that row. -/
theorem simultaneous (first : J) (js : List J) (allJ : ∀ j, j ∈ js)
    (cs : List (J → Bool)) (xs : List I) (distinct : xs.Nodup)
    (many : cs.length * (js.length - 1) < xs.length)
    (h : X → Prop) (g : X → B) (F : X → J → Bool)
    (W : I → X) (N : (I → J) → X)
    (cover : ∀ i ∈ xs, F (W i) ∈ cs)
    (win : ∀ i ∈ xs, h (W i)) (lose : ∀ f, ¬h (N f))
    (fixed : ∀ i ∈ xs, ∀ f, g (W i) = g (N f))
    (localStep : ∀ i ∈ xs, ∀ f, F (W i) (f i) = true → F (N f) (f i) = true) :
    ∃ p n, h p ∧ ¬h n ∧ g p = g n ∧ ∀ j, F p j = true → F n j = true := by
  obtain ⟨ys,c,dy,ny,hy⟩ := plenty (fun i => F (W i)) cs xs _ distinct cover many
  obtain ⟨f,hf⟩ := assign first ys js dy (by omega)
  obtain ⟨i,hi,_⟩ := hf first (allJ first)
  obtain ⟨mem,ci⟩ := hy i hi
  refine ⟨W i,N f,win i mem,lose f,fixed i mem f,?_⟩
  intro j
  obtain ⟨l,hl,eq⟩ := hf j (allJ j)
  obtain ⟨ml,cl⟩ := hy l hl
  have same : F (W i) = F (W l) := ci.trans cl.symm
  rw [same,← eq]
  exact localStep l ml f

#print axioms plenty
#print axioms assign
#print axioms simultaneous
end WitnessColor
