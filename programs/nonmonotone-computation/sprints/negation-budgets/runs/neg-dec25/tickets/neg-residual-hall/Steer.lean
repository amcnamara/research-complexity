import Std.Tactic

/- The board B contains the selected rows and columns, of possibly different
   sizes. A path is only a partial matching. No total bijection is assumed.
   Families are predicates on lists and are upward on legal inclusions. -/
namespace Steer

abbrev Edge := Nat × Nat
abbrev Record := List Edge
abbrev Board := Bool → List Nat
abbrev Family := Record → Prop

def endpoint (b : Bool) (e : Edge) : Nat := if b then e.1 else e.2

def Legal (B : Board) (p : Record) : Prop :=
  ∀ b, (p.map (endpoint b)).Nodup ∧ p.map (endpoint b) ⊆ B b

def Room (B : Board) (m : Nat) : Prop :=
  ∀ b, (B b).Nodup ∧ m ≤ (B b).length

def Up (B : Board) (F : Family) : Prop :=
  ∀ p q, Legal B p → Legal B q → p ⊆ q → F p → F q

def Live (B : Board) (d : Nat) (F : Family) : Prop :=
  ∀ p, Legal B p → p.length ≤ d → ∃ q, Legal B q ∧ p ⊆ q ∧ F q

private theorem nodupLength {xs ys : List Nat} (h : xs.Nodup) (sub : xs ⊆ ys) :
    xs.length ≤ ys.length := by
  induction xs generalizing ys with
  | nil => simp
  | cons x xs ih =>
    obtain ⟨fresh, tail⟩ := List.nodup_cons.mp h
    have hx : x ∈ ys := sub (by simp)
    have pos := List.length_pos_of_mem hx
    have sub' : xs ⊆ ys.erase x := by
      intro a ha
      have ne : a ≠ x := by rintro rfl; contradiction
      exact (List.mem_erase_of_ne ne).mpr (sub (List.mem_cons_of_mem _ ha))
    have bound := ih tail sub'
    rw [List.length_erase_of_mem hx] at bound
    simp only [List.length_cons]
    omega

private theorem unique {p : Record} {b : Bool} (h : (p.map (endpoint b)).Nodup)
    {x y : Edge} (hx : x ∈ p) (hy : y ∈ p) (eq : endpoint b x = endpoint b y) :
    x = y := by
  induction p with
  | nil => simp at hx
  | cons z p ih =>
    obtain ⟨fresh, tail⟩ := List.nodup_cons.mp h
    rcases List.mem_cons.mp hx with rfl | hx1 <;>
      rcases List.mem_cons.mp hy with rfl | hy1
    · rfl
    · exact False.elim (fresh (List.mem_map.mpr ⟨_, hy1, eq.symm⟩))
    · exact False.elim (fresh (List.mem_map.mpr ⟨_, hx1, eq⟩))
    · exact ih tail hx1 hy1

variable {B : Board} {m d : Nat} {F : Family}

theorem answer (room : Room B m) (q : Record) (ok : Legal B q)
    (small : q.length < m) (b : Bool) (i : Nat) (chosen : i ∈ B b) :
    ∃ (e : Edge) (r : Record), Legal B r ∧ q ⊆ r ∧ r.length ≤ q.length + 1 ∧
      e ∈ r ∧ endpoint b e = i := by
  by_cases used : i ∈ q.map (endpoint b)
  · obtain ⟨e, he, eq⟩ := List.mem_map.mp used
    exact ⟨e, q, ok, List.Subset.refl _, by omega, he, eq⟩
  have free : ∃ j ∈ B (!b), j ∉ q.map (endpoint (!b)) := by
    apply Classical.byContradiction
    intro h
    have sub : B (!b) ⊆ q.map (endpoint (!b)) := by
      intro a ha
      exact Classical.byContradiction (fun miss => h ⟨a, ha, miss⟩)
    have bound := nodupLength (room (!b)).1 sub
    rw [List.length_map] at bound
    have := (room (!b)).2
    omega
  obtain ⟨j, hj, fresh⟩ := free
  let e : Edge := if b then (i, j) else (j, i)
  have endpoints (c : Bool) :
      endpoint c e ∈ B c ∧ endpoint c e ∉ q.map (endpoint c) := by
    cases b <;> cases c <;> simp_all [e, endpoint]
  refine ⟨e, e :: q, ?_, List.subset_cons_self _ _, Nat.le_refl _, by simp, ?_⟩
  · intro c
    exact ⟨List.nodup_cons.mpr ⟨(endpoints c).2, (ok c).1⟩,
      List.cons_subset.mpr ⟨(endpoints c).1, (ok c).2⟩⟩
  · cases b <;> rfl

/-- Legal partner choices yield branches. A no leaf has no accepting
    extension at all in the board. Depth counts fresh pairs only. -/
inductive Tree (B : Board) (d : Nat) (F : Family) : Record → Prop where
  | leaf (p : Record) (depth : p.length ≤ d)
      (result : F p ∨ ¬ ∃ q, Legal B q ∧ p ⊆ q ∧ F q) : Tree B d F p
  | ask (p : Record) (b : Bool) (i : Nat) (inside : i ∈ B b)
      (fresh : i ∉ p.map (endpoint b)) (depth : p.length < d)
      (next : ∀ e, endpoint b e = i → Legal B (e :: p) → Tree B d F (e :: p)) :
      Tree B d F p

theorem walk (room : Room B m) (up : Up B F) (live : Live B d F)
    {p : Record} (tree : Tree B d F p) (legal : Legal B p)
    (q : Record) (ok : Legal B q) (inside : p ⊆ q)
    (budget : q.length + d ≤ m + p.length) :
    ∃ r, Legal B r ∧ q ⊆ r ∧ r.length + p.length ≤ q.length + d ∧ F r := by
  induction tree generalizing q with
  | leaf p depth result =>
    have hp := result.resolve_right (fun no => no (live p legal depth))
    exact ⟨q, ok, List.Subset.refl _, by omega, up p q legal ok inside hp⟩
  | ask p b i mem fresh depth _ ih =>
    obtain ⟨e, r, good, ext, count, he, eq⟩ :=
      answer room q ok (by omega) b i mem
    have sub := List.Subset.trans inside ext
    have valid : Legal B (e :: p) := by
      intro c
      have ne : endpoint c e ∉ p.map (endpoint c) := by
        intro coll
        obtain ⟨z, hz, same⟩ := List.mem_map.mp coll
        have ze := unique (good c).1 (sub hz) he same
        exact fresh (List.mem_map.mpr ⟨z, hz, ze.symm ▸ eq⟩)
      exact ⟨List.nodup_cons.mpr ⟨ne, (legal c).1⟩,
        List.cons_subset.mpr ⟨(good c).2 (List.mem_map.mpr ⟨e, he, rfl⟩), (legal c).2⟩⟩
    obtain ⟨s, hs, rs, bound, yes⟩ := ih e eq valid valid r good
      (List.cons_subset.mpr ⟨he, sub⟩) (by simp only [List.length_cons]; omega)
    simp only [List.length_cons] at bound
    exact ⟨s, hs, List.Subset.trans ext rs, by omega, yes⟩

theorem twoChildren {A C : Family} (room : Room B m) (slack : 3*d ≤ m)
    (upA : Up B A) (upC : Up B C) (a : Live B d A) (c : Live B d C)
    (ta : Tree B d A []) (tc : Tree B d C [])
    (join : ∀ r, Legal B r → A r → C r → F r) : Live B d F := by
  intro p hp bound
  have empty : Legal B [] := by intro b; simp
  obtain ⟨q, hq, pq, qlen, yesA⟩ :=
    walk room upA a ta empty p hp (by simp) (by simp; omega)
  simp only [List.length_nil] at qlen
  obtain ⟨r, hr, qr, _, yesC⟩ :=
    walk room upC c tc empty q hq (by simp) (by simp; omega)
  exact ⟨r, hr, List.Subset.trans pq qr, join r hr (upA q r hq hr qr yesA) yesC⟩

/-- Number gates topologically. For OR choose the same true child twice.
    A true atom includes every matching touching a specific row. This
    covers constants one too, since the selected row set is nonempty. -/
theorem dag (room : Room B m) (slack : 3*d < m)
    (accepts : Nat → Prop) (label : Nat → Family) (out : Nat)
    (trees : ∀ i, i ≤ out → Tree B d (label i) [])
    (upper : ∀ i, i ≤ out → Up B (label i))
    (step : ∀ i, i ≤ out → accepts i →
      (∃ x ∈ B true, ∀ p, Legal B p → x ∈ p.map (endpoint true) → label i p) ∨
      (∃ a c, a < i ∧ c < i ∧ accepts a ∧ accepts c ∧
        ∀ p, Legal B p → label a p → label c p → label i p))
    (one : accepts out) : ∃ r, Legal B r ∧ label out r := by
  have all (i : Nat) (bound : i ≤ out) (yes : accepts i) : Live B d (label i) := by
    induction i using Nat.strongRecOn with
    | ind i ih =>
      rcases step i bound yes with ⟨x, hx, leaf⟩ | ⟨a, c, ai, ci, ha, hc, join⟩
      · intro p hp len
        obtain ⟨e, q, ok, sub, _, he, eq⟩ := answer room p hp (by omega) true x hx
        exact ⟨q, ok, sub, leaf q ok (List.mem_map.mpr ⟨e, he, eq⟩)⟩
      · exact twoChildren room (by omega) (upper a (by omega)) (upper c (by omega))
          (ih a ai (by omega) ha) (ih c ci (by omega) hc)
          (trees a (by omega)) (trees c (by omega)) join
  obtain ⟨q, ok, _, cert⟩ := all out (by omega) one [] (by intro b; simp) (by simp)
  exact ⟨q, ok, cert⟩

end Steer

#print axioms Steer.answer
#print axioms Steer.walk
#print axioms Steer.twoChildren
#print axioms Steer.dag
