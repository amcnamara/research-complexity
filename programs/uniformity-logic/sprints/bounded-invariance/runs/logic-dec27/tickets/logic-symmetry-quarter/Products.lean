import Std

namespace Products

variable {A B : Type}

def rectangle (xs : List A) (ys : List B) :=
  xs.flatMap (fun x => ys.map (fun y => (x,y)))

theorem size (xs : List A) (ys : List B) :
    (rectangle xs ys).length = xs.length * ys.length := by
  induction xs with
  | nil => simp [rectangle]
  | cons x xs ih =>
    unfold rectangle at *
    rw [List.flatMap_cons, List.length_append, List.length_map, ih,
        List.length_cons, Nat.add_mul, Nat.one_mul, Nat.add_comm]

theorem coords (xs : List A) (ys : List B) (i : A) (j : B) :
    (i,j) ∈ rectangle xs ys ↔ i ∈ xs ∧ j ∈ ys := by
  simp [rectangle]

theorem disjoint {xs : List A} {ys : List B}
    (nx : xs.Nodup) (ny : ys.Nodup) : (rectangle xs ys).Nodup := by
  apply List.pairwise_flatMap.mpr
  constructor
  · intro x _
    apply List.pairwise_map.mpr
    exact List.Pairwise.imp (fun {a b} h e => h (congrArg Prod.snd e)) ny
  · apply List.Pairwise.imp _ nx
    intro a b ne u hu v hv
    obtain ⟨i, _, rfl⟩ := List.mem_map.mp hu
    obtain ⟨j, _, rfl⟩ := List.mem_map.mp hv
    intro eq
    exact ne (congrArg Prod.fst eq)

-- Distinct demands have disjoint, nonempty sets of witnesses.
def Runs (need : List A) (pool : List B) (w : A → B → Prop) :=
  ∀ i ∈ need, ∃ v ∈ pool, w i v

def Separate (need : List A) (w : A → B → Prop) :=
  ∀ i ∈ need, ∀ j ∈ need, ∀ v, w i v → w j v → i = j

theorem reserve {need : List A} {pool : List B} {w : A → B → Prop}
    (distinct : need.Nodup) (ok : Runs need pool w) (sep : Separate need w) :
    need.length ≤ pool.length := by
  classical
  induction need generalizing pool with
  | nil => exact Nat.zero_le _
  | cons i rest ih =>
    obtain ⟨p, hp, ip⟩ := ok i (by simp)
    obtain ⟨fresh, nd⟩ := List.nodup_cons.mp distinct
    have small : Runs rest (pool.erase p) w := by
      intro j hj
      obtain ⟨q, hq, jq⟩ := ok j (by simp [hj])
      have ne : q ≠ p := by
        rintro rfl
        exact fresh ((sep i (by simp) j (by simp [hj]) _ ip jq).symm ▸ hj)
      exact ⟨q, (List.mem_erase_of_ne ne).mpr hq, jq⟩
    have cut : Separate rest w :=
      fun x hx y hy => sep x (by simp [hx]) y (by simp [hy])
    have h := ih nd small cut
    rw [List.length_erase_of_mem hp] at h
    obtain ⟨s, t, eq⟩ := List.mem_iff_append.mp hp
    rw [eq] at h ⊢
    simp only [List.length_append, List.length_cons] at h ⊢
    omega

theorem unique {need : List A} {pool : List B} {w : A → B → Prop}
    (distinct : need.Nodup) (ok : Runs need pool w) (sep : Separate need w)
    (tight : need.length = pool.length)
    {i : A} (hi : i ∈ need) {p q : B}
    (hp : p ∈ pool) (hq : q ∈ pool) (ip : w i p) (iq : w i q) :
    p = q := by
  classical
  apply Classical.byContradiction
  intro ne
  have rest : Runs need (pool.erase q) w := by
    intro j hj
    obtain ⟨r, hr, jr⟩ := ok j hj
    by_cases e : r = q
    · subst r
      rw [sep j hj i hi q jr iq]
      exact ⟨p, (List.mem_erase_of_ne ne).mpr hp, ip⟩
    · exact ⟨r, (List.mem_erase_of_ne e).mpr hr, jr⟩
  have h := reserve distinct rest sep
  rw [List.length_erase_of_mem hq] at h
  obtain ⟨s, t, eq⟩ := List.mem_iff_append.mp hq
  rw [eq, List.length_append, List.length_cons] at tight h
  omega

-- Only the selected roots have to satisfy these implications.
def Own (xs : List A) (adj : A → B → Prop) :=
  ∀ i ∈ xs, ∀ v, adj i v → ∀ j, adj j v → i = j

def Links (l r : A → B → Prop) (pair : A × A) (v : B) :=
  l pair.1 v ∧ r pair.2 v

theorem square {xs : List A} {ps : List B} {l r : A → B → Prop}
    (nd : xs.Nodup)
    (cover : ∀ i ∈ xs, ∀ j ∈ xs, ∃ v ∈ ps, l i v ∧ r j v)
    (left : Own xs l) (right : Own xs r) :
    xs.length * xs.length ≤ ps.length ∧
    (xs.length * xs.length = ps.length →
      ∀ i ∈ xs, ∀ j ∈ xs, ∀ p ∈ ps, ∀ q ∈ ps,
        l i p → r j p → l i q → r j q → p = q) := by
  have ok : Runs (rectangle xs xs) ps (Links l r) := by
    rintro ⟨i,j⟩ h
    obtain ⟨hi,hj⟩ := (coords _ _ _ _).mp h
    exact cover i hi j hj
  have sep : Separate (rectangle xs xs) (Links l r) := by
    rintro ⟨i,j⟩ hi ⟨k,m⟩ _ v ⟨il,jr⟩ ⟨kl,mr⟩
    obtain ⟨a,b⟩ := (coords _ _ _ _).mp hi
    exact Prod.ext (left i a v il k kl) (right j b v jr m mr)
  rw [← size]
  refine ⟨reserve (disjoint nd nd) ok sep, ?_⟩
  intro eq i hi j hj p hp q hq il jr il' jr'
  exact unique (disjoint nd nd) ok sep eq
    ((coords _ _ i j).mpr ⟨hi,hj⟩) hp hq ⟨il,jr⟩ ⟨il',jr'⟩

theorem cross {Z : Type} {zs : List Z} {xs : List A} {ys : List B}
    {pair : Z → A × B → Prop} (nd : zs.Nodup)
    (endpoints : ∀ z ∈ zs, ∃ i ∈ xs, ∃ j ∈ ys, pair z (i,j))
    (only : Separate zs pair) :
    zs.length ≤ xs.length * ys.length := by
  rw [← size]
  apply reserve nd _ only
  intro z hz
  obtain ⟨i, hi, j, hj, ok⟩ := endpoints z hz
  exact ⟨(i,j), (coords _ _ _ _).mpr ⟨hi,hj⟩, ok⟩

#print axioms square
#print axioms cross
end Products
