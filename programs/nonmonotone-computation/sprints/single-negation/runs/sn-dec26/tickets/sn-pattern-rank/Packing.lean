import Std

namespace Packing

variable {A : Type} {C : A → A → Prop} {d : Nat}

def separate (C : A → A → Prop) (u v : A) := u ≠ v ∧ ¬C u v

structure Edge (C : A → A → Prop) (d : Nat) where
  l : A
  i : Fin d
  r : A
  j : Fin d
  valid : (l = r ∧ i = j) ∨ C l r

def reaches (x y : Edge C d) := (x.l = y.r ∧ x.i = y.j) ∨ C x.l y.r

def apart (x y : Edge C d) := ¬reaches x y ∧ ¬reaches y x

noncomputable def label (col : A → Fin d) (x : Edge C d) : Fin d := by
  classical
  exact if x.l = x.r then x.i else col x.l

variable {col : A → Fin d}

theorem project (symm : ∀ u v, C u v → C v u)
    (proper : ∀ u v, C u v → col u ≠ col v)
    {x y : Edge C d} (h : apart x y) (eq : label col x = label col y) :
    separate C x.l y.l := by
  constructor
  · intro same
    rcases x.valid with ⟨xl,xi⟩ | cr
    · rcases y.valid with ⟨yl,yi⟩ | cr
      · have e : x.i = y.i := by simpa [label,xl,yl] using eq
        exact h.1 (.inl ⟨same.trans yl, e.trans yi⟩)
      · exact h.1 (.inr (by rw [same]; exact cr))
    · exact h.2 (.inr (by rw [←same]; exact cr))
  · intro conflict
    by_cases xl : x.l = x.r
    · exact h.2 (.inr (by rw [←xl]; exact symm _ _ conflict))
    by_cases yl : y.l = y.r
    · exact h.1 (.inr (by rw [←yl]; exact conflict))
    exact proper _ _ conflict (by simpa [label,xl,yl] using eq)

private theorem partitionCount {X : Type} (f : X → Nat) (k : Nat) (xs : List X) :
    (xs.filter (fun x => f x == k)).length +
    (xs.filter (fun x => f x != k)).length = xs.length := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    by_cases h : f a = k <;> simp [List.filter_cons,h] <;> omega

private theorem classBound {X : Type} {R : X → X → Prop} (f : X → Nat) (a : Nat)
    (bound : ∀ xs : List X, xs.Pairwise R → ∀ k,
      (xs.filter (fun x => f x == k)).length ≤ a)
    (n : Nat) (xs : List X) (pw : xs.Pairwise R)
    (lim : ∀ x ∈ xs, f x < n) : xs.length ≤ n*a := by
  induction n generalizing xs with
  | zero =>
    cases xs with
    | nil => simp
    | cons x xs => exact False.elim (Nat.not_lt_zero _ (lim x (by simp)))
  | succ k ih =>
    have lo := ih _ (pw.filter (fun x => f x != k)) (by
      intro x hx
      simp at hx
      have := lim x hx.1
      omega)
    have hi := bound xs pw k
    have := partitionCount f k xs
    rw [Nat.succ_mul]
    omega

/-- Each label class injects into an independent set of atoms. -/
theorem upper (symm : ∀ u v, C u v → C v u)
    (proper : ∀ u v, C u v → col u ≠ col v)
    (a : Nat) (cap : ∀ us : List A, us.Pairwise (separate C) → us.length ≤ a)
    (xs : List (Edge C d)) (pw : xs.Pairwise apart) : xs.length ≤ d*a := by
  refine classBound (fun x : Edge C d => (label col x).val) a ?_ d xs pw
    (fun x _ => (label col x).isLt)
  intro es h k
  let keep := fun x : Edge C d => (label col x).val == k
  have p : ((es.filter keep).map Edge.l).Pairwise (separate C) := by
    apply List.pairwise_map.mpr
    refine (h.filter keep).imp_of_mem ?_
    intro x y hx hy hxy
    simp [keep] at hx hy
    exact project symm proper hxy (Fin.ext (hx.2.trans hy.2.symm))
  simpa [keep] using cap _ p

def copies (C : A → A → Prop) (d : Nat) (u : A) : List (Edge C d) :=
  (List.finRange d).map fun i => ⟨u,i,u,i,.inl ⟨rfl,rfl⟩⟩

theorem copiesPack (symm : ∀ u v, C u v → C v u)
    (irrefl : ∀ u, ¬C u u) (us : List A) (pw : us.Pairwise (separate C)) :
    (us.flatMap (copies C d)).Pairwise apart := by
  apply List.pairwise_flatMap.mpr
  constructor
  · intro u _
    apply List.pairwise_map.mpr
    apply List.pairwise_iff_getElem.mpr
    intro i j hi hj lt
    have ne : (List.finRange d)[i] ≠ (List.finRange d)[j] := by
      intro e
      have h := congrArg Fin.val e
      simp at h
      omega
    exact ⟨fun h => h.elim (fun z => ne z.2) (irrefl u),
      fun h => h.elim (fun z => ne z.2.symm) (irrefl u)⟩
  · refine pw.imp ?_
    intro u v h x hx y hy
    obtain ⟨_,_,rfl⟩ := List.mem_map.mp hx
    obtain ⟨_,_,rfl⟩ := List.mem_map.mp hy
    exact ⟨fun e => e.elim (fun z => h.1 z.1) h.2,
      fun e => e.elim (fun z => h.1 z.1.symm) (fun c => h.2 (symm v u c))⟩

theorem copiesLength (us : List A) :
    (us.flatMap (copies C d)).length = d*us.length := by
  induction us with
  | nil => simp
  | cons u us ih =>
    rw [List.flatMap_cons,List.length_append,ih,List.length_cons,Nat.mul_succ]
    simp [copies,Nat.add_comm]

theorem exactMaximum (symm : ∀ u v, C u v → C v u)
    (proper : ∀ u v, C u v → col u ≠ col v)
    (us : List A) (pw : us.Pairwise (separate C))
    (cap : ∀ vs : List A, vs.Pairwise (separate C) → vs.length ≤ us.length) :
    (∃ xs : List (Edge C d), xs.Pairwise apart ∧ xs.length = d*us.length) ∧
    (∀ xs : List (Edge C d), xs.Pairwise apart → xs.length ≤ d*us.length) :=
  ⟨⟨_, copiesPack symm (fun u h => proper u u h rfl) us pw, copiesLength us⟩,
    upper symm proper _ cap⟩

#print axioms exactMaximum
end Packing
