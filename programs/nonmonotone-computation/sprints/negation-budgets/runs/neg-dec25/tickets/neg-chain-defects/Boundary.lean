import Std

/-!
Exact local extension check for marked endpoints with two permission bits.
The type I indexes the t internal pairs and also the colors. Outside this
lemma the groups of boundary edges supply the permission predicates.
-/

namespace Boundary

variable {I V W : Type}

def Distinct (x : I → V) : Prop := ∀ i j, x i = x j → i = j

def Perm (u : I → I) : Prop := Distinct u ∧ ∀ c, ∃ i, u i = c

/-- Each selected label can take an internal edge. All other labels
    must be able to take an external edge. -/
def Feasible (A B : V → Prop) (x : I → V) : Prop :=
  Distinct x ∧ (∀ i, B (x i)) ∧ ∀ v, (∀ i, v ≠ x i) → A v

def Choice (A B : V → Prop) (f : V → I) (c : I) (v : V) : Prop :=
  f v = c ∧ B v ∧ ∀ w, f w = c → w ≠ v → A w

theorem sound {A B : V → Prop} {x : I → V} {f : V → I} {u : I → I}
    (pu : Perm u) (ok : ∀ i, Choice A B f (u i) (x i)) :
    Feasible A B x := by
  refine ⟨?_, fun i => (ok i).2.1, ?_⟩
  · intro i j eq
    apply pu.1
    rw [← (ok i).1, ← (ok j).1, eq]
  · intro w outside
    obtain ⟨i,hi⟩ := pu.2 (f w)
    exact (ok i).2.2 w hi.symm (outside i)

theorem complete {A B : V → Prop} {x : I → V} {f : V → I}
    (ok : Feasible A B x) (pu : Perm (f ∘ x)) :
    ∀ i, Choice A B f (f (x i)) (x i) := by
  intro i
  refine ⟨rfl, ok.2.1 i, ?_⟩
  intro w same ne
  apply ok.2.2
  intro j eq
  have ij : i = j := pu.1 i j (same.symm.trans (congrArg f eq))
  exact ne (ij.symm ▸ eq)

def Ext (I : Type) (A B : V → Prop) (C D : W → Prop) (X : V → W → Prop) :=
  ∃ (x : I → V) (y : I → W),
    Feasible A B x ∧ Feasible C D y ∧ ∀ i, X (x i) (y i)

def Entry (A B : V → Prop) (C D : W → Prop) (X : V → W → Prop)
    (f : V → I) (g : W → I) (a b : I) :=
  ∃ x y, Choice A B f a x ∧ X x y ∧ Choice C D g b y

def Perfect (M : I → I → Prop) :=
  ∃ (u v : I → I), Perm u ∧ Perm v ∧ ∀ i, M (u i) (v i)

def Covers (list : (V → I) → (W → I) → Prop) :=
  ∀ (x : I → V) (y : I → W), Distinct x → Distinct y →
    ∃ f g, list f g ∧ Perm (f ∘ x) ∧ Perm (g ∘ y)

/-- No supplied set of internal vertices. A single pair of colorings
    must work for the entire matching. -/
theorem colored (A B : V → Prop) (C D : W → Prop) (X : V → W → Prop)
    (list : (V → I) → (W → I) → Prop) (covers : Covers list) :
    Ext I A B C D X ↔ ∃ f g, list f g ∧ Perfect (Entry A B C D X f g) := by
  constructor
  · rintro ⟨x,y,hx,hy,edges⟩
    obtain ⟨f,g,hl,pf,pg⟩ := covers x y hx.1 hy.1
    exact ⟨f,g,hl,f ∘ x,g ∘ y,pf,pg, fun i =>
      ⟨x i,y i,complete hx pf i,edges i,complete hy pg i⟩⟩
  · rintro ⟨f,g,_,u,v,pu,pv,ok⟩
    have pairs (i : I) := Classical.choose_spec (ok i)
    let x (i : I) := Classical.choose (ok i)
    let y (i : I) := Classical.choose (pairs i)
    have h (i : I) : Choice A B f (u i) (x i) ∧
        X (x i) (y i) ∧ Choice C D g (v i) (y i) :=
      Classical.choose_spec (pairs i)
    exact ⟨x,y,sound pu (fun i => (h i).1),sound pv (fun i => (h i).2.2),
      fun i => (h i).2.1⟩

/-! An independent exchange proof at and above the threshold 2b.
    The list of slots enumerates the matching positions once. -/

def Few (b : Nat) (P : V → Prop) : Prop :=
  ∃ holes : List V, holes.length ≤ b ∧ ∀ v, P v → v ∈ holes

def Dense (b : Nat) (X : V → W → Prop) : Prop :=
  (∀ v, Few b (fun w => ¬ X v w)) ∧ (∀ w, Few b (fun v => ¬ X v w))

theorem coverLength {x : I → V} {y : I → W} (dx : Distinct x) (dy : Distinct y)
    (slots : List I) (nd : slots.Nodup) (left : List V) (right : List W)
    (hit : ∀ i ∈ slots, x i ∈ left ∨ y i ∈ right) :
    slots.length ≤ left.length + right.length := by
  classical
  induction slots generalizing left right with
  | nil => simp
  | cons a rest ih =>
    obtain ⟨out, restNd⟩ := List.nodup_cons.mp nd
    have next (i) (hi : i ∈ rest) : i ≠ a := by
      intro eq
      subst i
      contradiction
    rcases hit a (by simp) with h|h
    · have short := List.length_erase_of_mem h
      have pos := List.length_pos_of_mem h
      have bound := ih restNd (left.erase (x a)) right (by
        intro i hi
        have diff : x i ≠ x a := fun eq => next i hi (dx i a eq)
        exact (hit i (by simp [hi])).imp (List.mem_erase_of_ne diff).mpr id)
      simp only [List.length_cons]; omega
    · have short := List.length_erase_of_mem h
      have pos := List.length_pos_of_mem h
      have bound := ih restNd left (right.erase (y a)) (by
        intro i hi
        have diff : y i ≠ y a := fun eq => next i hi (dy i a eq)
        exact (hit i (by simp [hi])).imp id (List.mem_erase_of_ne diff).mpr)
      simp only [List.length_cons]; omega

theorem cross {x : I → V} {y : I → W} (dx : Distinct x) (dy : Distinct y)
    (slots : List I) (nd : slots.Nodup)
    {b : Nat} (large : 2*b ≤ slots.length)
    {X : V → W → Prop} (dense : Dense b X)
    (i : I) (here : i ∈ slots) (bad : ¬ X (x i) (y i)) :
    ∃ j, X (x i) (y j) ∧ X (x j) (y i) := by
  classical
  obtain ⟨left, hl, ml⟩ := dense.2 (y i)
  obtain ⟨right, hr, mr⟩ := dense.1 (x i)
  have li := ml (x i) bad
  have ri := mr (y i) bad
  apply Classical.byContradiction
  intro none
  have bound := coverLength dx dy (slots.erase i) (nd.erase i)
      (left.erase (x i)) (right.erase (y i)) (by
    intro j hj
    have diff : j ≠ i := by
      intro eq
      subst j
      exact nd.not_mem_erase hj
    by_cases good : X (x j) (y i)
    · have other : ¬ X (x i) (y j) := fun yes => none ⟨j, yes, good⟩
      have ne : y j ≠ y i := fun eq => diff (dy j i eq)
      exact .inr ((List.mem_erase_of_ne ne).mpr (mr (y j) other))
    · have ne : x j ≠ x i := fun eq => diff (dx j i eq)
      exact .inl ((List.mem_erase_of_ne ne).mpr (ml (x j) good)))
  rw [List.length_erase_of_mem here, List.length_erase_of_mem li,
      List.length_erase_of_mem ri] at bound
  have pos := List.length_pos_of_mem li
  omega

def exchange [DecidableEq I] (i j a : I) :=
  if a = i then j else if a = j then i else a

theorem twice [DecidableEq I] (i j a : I) :
    exchange i j (exchange i j a) = a := by
  unfold exchange
  by_cases hi : a = i <;> by_cases hj : a = j <;> by_cases both : i = j <;> simp_all

theorem reindex [DecidableEq I] {A B : V → Prop} {x : I → V}
    (ok : Feasible A B x) (i j : I) :
    Feasible A B (x ∘ exchange i j) := by
  refine ⟨?_, fun a => ok.2.1 _, ?_⟩
  · intro u v eq
    have h := ok.1 (exchange i j u) (exchange i j v) eq
    have h' := congrArg (exchange i j) h
    simpa only [twice] using h'
  · intro v avoid
    apply ok.2.2
    intro a eq
    apply avoid (exchange i j a)
    simpa only [Function.comp_apply, twice] using eq

theorem largeExt {A B : V → Prop} {C D : W → Prop} {X : V → W → Prop}
    (slots : List I) (nd : slots.Nodup) (all : ∀ i, i ∈ slots)
    {b : Nat} (large : 2*b ≤ slots.length) (dense : Dense b X)
    (x : I → V) (y : I → W)
    (hx : Feasible A B x) (hy : Feasible C D y) : Ext I A B C D X := by
  classical
  suffices fixable : ∀ todo : List I, ∀ z : I → W, Feasible C D z →
      (∀ a, a ∉ todo → X (x a) (z a)) → Ext I A B C D X by
    exact fixable slots y hy (fun a out => False.elim (out (all a)))
  intro todo
  induction todo with
  | nil =>
    intro z hz ok
    exact ⟨x, z, hx, hz, fun i => ok i (by simp)⟩
  | cons i tail ih =>
    intro z hz ok
    by_cases good : X (x i) (z i)
    · apply ih z hz
      intro a done
      by_cases same : a = i
      · subst a; exact good
      · exact ok a (by simp [same, done])
    · obtain ⟨j, ij, ji⟩ := cross hx.1 hz.1 slots nd large dense i (all i) good
      apply ih (z ∘ exchange i j) (reindex hz i j)
      intro a done
      change X (x a) (z (exchange i j a))
      by_cases first : a = i
      · subst a; simpa [exchange] using ij
      by_cases second : a = j
      · subst a; simpa [exchange, first] using ji
      simpa [exchange, first, second] using ok a (by simp [first, done])

end Boundary

#print axioms Boundary.colored
#print axioms Boundary.largeExt
