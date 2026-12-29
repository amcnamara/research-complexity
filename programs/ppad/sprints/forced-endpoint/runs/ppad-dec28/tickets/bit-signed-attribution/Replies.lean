import Mathlib.Data.Finset.Card

/- A decision tree can see a vertex's whole predecessor and successor in one
probe. There is no time bound on the choice of its next query. -/
namespace PathAnswers

abbrev Table := Nat → Nat × Nat

def extend (f : Table) (u v : Nat) : Table := fun x =>
  if x = u then ((f u).1, v) else if x = v then (u, v) else f x

/-- Generate exactly a simple path from zero, with self defaults elsewhere. -/
inductive Path (vertices : Finset Nat) : Finset Nat → Nat → Table → Prop
  | start (h : 0 ∈ vertices) : Path vertices {0} 0 (fun x => (x, x))
  | step {s u f v} (h : Path vertices s u f)
      (hv : v ∈ vertices) (fresh : v ∉ s) :
      Path vertices (insert v s) v (extend f u v)

inductive Tree : Nat → Type
  | answer (b : Bool) : Tree 0
  | query {n} (x : Nat) (k : Nat × Nat → Tree n) : Tree (n + 1)

def run {n} (tree : Tree n) (f : Table) : Bool := match tree with
  | .answer b => b
  | .query x k => run (k (f x)) f

variable {vertices : Finset Nat} {bit : Nat → Bool}

private theorem fresh {U V : Finset Nat} (h : U.card < V.card) :
    ∃ v ∈ V, v ∉ U := by
  by_contra bad
  have sub : V ⊆ U := by
    intro v hv
    by_contra outside
    exact bad ⟨v, hv, outside⟩
  exact (Nat.not_le.mpr h) (Finset.card_le_card sub)

/-- The only entry of the blocked set that may still change is its current
tip. Each new probe grows that set by at most one. A terminal step reserves
one further vertex of either bit. -/
private theorem avoid (pool : Bool → Finset Nat)
    (ht : ∀ b v, v ∈ pool b → v ∈ vertices ∧ bit v = b)
    {n} (tree : Tree n) {s u f} (path : Path vertices s u f)
    (U : Finset Nat) (seen : s ⊆ U) (tip : u ∈ U) (zero : 0 ∈ U)
    (room : ∀ b, U.card + n < (pool b).card) :
    ∃ s' u' f', Path vertices s' u' f' ∧ u' ≠ 0 ∧
      (∀ x ∈ U, x ≠ u → f' x = f x) ∧ run tree f' ≠ bit u' := by
  induction tree generalizing s u f U with
  | answer b =>
    obtain ⟨v, hv, free⟩ := fresh (room (!b))
    have ok := ht _ _ hv
    refine ⟨_, v, _, path.step ok.1 (fun h => free (seen h)),
      fun h => free (h ▸ zero), ?_, ?_⟩
    · intro x hx ne
      have other : x ≠ v := fun h => free (h ▸ hx)
      simp [extend, ne, other]
    · simp [run, ok.2]
  | @query n x k ih =>
    have space (v : Nat) (b : Bool) : (insert v U).card + n < (pool b).card := by
      have := Finset.card_insert_le v U
      specialize room b
      omega
    by_cases eq : x = u
    · subst x
      obtain ⟨v, hv, free⟩ := fresh (show U.card < (pool true).card by
        specialize room true
        omega)
      let g := extend f u v
      have path' : Path vertices (insert v s) v g :=
        path.step (ht _ _ hv).1 (fun h => free (seen h))
      obtain ⟨s', u', f', p', nz, keep, wrong⟩ :=
        ih (g u) path' (insert v U) (Finset.insert_subset_insert v seen)
          (Finset.mem_insert_self _ _) (Finset.mem_insert_of_mem zero) (space v)
      refine ⟨s', u', f', p', nz, ?_, ?_⟩
      · intro y hy ne
        have other : y ≠ v := fun h => free (h ▸ hy)
        rw [keep y (Finset.mem_insert_of_mem hy) other]
        simp [g, extend, ne, other]
      · have same := keep u (Finset.mem_insert_of_mem tip) (fun h => free (h ▸ tip))
        simp only [run, same]
        exact wrong
    · have inc : U ⊆ insert x U := Finset.subset_insert _ _
      obtain ⟨s', u', f', p', nz, keep, wrong⟩ :=
        ih (f x) path (insert x U) (Finset.Subset.trans seen inc) (inc tip) (inc zero) (space x)
      refine ⟨s', u', f', p', nz, fun y hy => keep y (inc hy), ?_⟩
      have same := keep x (Finset.mem_insert_self _ _) eq
      simp only [run, same]
      exact wrong

theorem failure (hz : 0 ∈ vertices) (pool : Bool → Finset Nat)
    (ht : ∀ b v, v ∈ pool b → v ∈ vertices ∧ bit v = b)
    {n} (tree : Tree n) (room : ∀ b, n + 1 < (pool b).card) :
    ∃ s u f, Path vertices s u f ∧ u ≠ 0 ∧ run tree f ≠ bit u := by
  obtain ⟨s, u, f, p, nz, _, wrong⟩ :=
    avoid pool ht tree (.start hz) {0} (Finset.Subset.refl _) (by simp) (by simp)
      (by intro b; simpa [Nat.add_comm] using room b)
  exact ⟨s, u, f, p, nz, wrong⟩

#print axioms failure
end PathAnswers
