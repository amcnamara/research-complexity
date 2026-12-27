import Std

namespace RequestWord

variable {V A : Type}
abbrev Edges (V A : Type) := V → A → V → Nat → Prop

/-- Each macro step has one label and contributes a nonnegative
    number of executed tests. -/
inductive Walk (E : Edges V A) : V → List A → V → Nat → Prop
  | nil (p : V) : Walk E p [] p 0
  | cons {p q r : V} {a : A} {k l : Nat} {v : List A} :
      E p a q k → Walk E q v r l → Walk E p (a :: v) r (k+l)

variable {E : Edges V A} {p q r : V} {x y w : List A} {k l : Nat}

theorem join (s : Walk E p x q k) (t : Walk E q y r l) :
    Walk E p (x ++ y) r (k+l) := by
  induction s with
  | nil => simpa using t
  | cons e _ ih => simpa [Nat.add_assoc] using Walk.cons e (ih t)

theorem split (s : Walk E p (x ++ y) r k) :
    ∃ q i j, Walk E p x q i ∧ Walk E q y r j ∧ k = i+j := by
  induction x generalizing p k with
  | nil => exact ⟨p, 0, k, Walk.nil p, s, by omega⟩
  | cons a x ih =>
    cases s with
    | cons e t =>
      obtain ⟨q, i, j, u, v, eq⟩ := ih t
      exact ⟨q, _, j, Walk.cons e u, v, by omega⟩

def domain (E : Edges V A) (w : List A) (p : V) :=
  ∃ q n, Walk E p w q n

/-- Inclusion in the other direction follows by splitting a walk.
    This direction is the hypothesis from a minimal nonempty domain. -/
def stable (E : Edges V A) (w : List A) :=
  ∀ (z : List A) (p : V), domain E w p → domain E (w ++ z) p

theorem extend (h : stable E w) (hp : domain E w p) (z : List A) :
    ∃ q n, Walk E p (w ++ z) q n ∧ domain E w q := by
  obtain ⟨r, k, t⟩ := h (z ++ w) p hp
  rw [← List.append_assoc] at t
  obtain ⟨q, i, j, u, v, _⟩ := split t
  exact ⟨q, i, u, r, j, v⟩

def markedRoutes (E : Edges V A) :=
  ∀ p q, ∃ x n, Walk E p x q n ∧ 0 < n

def visit (E : Edges V A) (w f : List A) (p : V) :=
  ∃ q n, Walk E p f q n ∧ domain E w q ∧ 0 < n

theorem common (h : stable E w) (marks : markedRoutes E) (ps : List V)
    (inside : ∀ p ∈ ps, domain E w p) :
    ∃ z, ∀ p ∈ ps, visit E w (w ++ z) p := by
  induction ps with
  | nil => exact ⟨[], by simp⟩
  | cons p ps ih =>
    obtain ⟨z, old⟩ := ih (fun q mem => inside q (List.mem_cons_of_mem _ mem))
    have hp := inside p List.mem_cons_self
    obtain ⟨q, i, u, hq⟩ := extend h hp z
    obtain ⟨r, j, v⟩ := hq
    obtain ⟨a, k, t, mark⟩ := marks r p
    refine ⟨z ++ (w ++ a), ?_⟩
    intro b hb
    rw [← List.append_assoc]
    rcases List.mem_cons.mp hb with hit | later
    · subst b
      exact ⟨p, _, join u (join v t), hp, by omega⟩
    obtain ⟨s, m, path, hs, pos⟩ := old b later
    obtain ⟨e, n, back, he⟩ := extend h hs a
    exact ⟨e, _, join path back, he, by omega⟩

/-- A list of arbitrary gaps between blocks. Each gap begins
    with the reset prefix, then the marked word follows. -/
def itinerary (w f : List A) : List (List A) → List A
  | [] => []
  | z :: zs => (w ++ z) ++ (f ++ itinerary w f zs)

theorem many (h : stable E w) (hp : domain E w p)
    (f : List A) (each : ∀ q, domain E w q → visit E w f q)
    (zs : List (List A)) :
    ∃ q n, Walk E p (itinerary w f zs) q n ∧ domain E w q ∧ zs.length ≤ n := by
  induction zs generalizing p with
  | nil => exact ⟨p, 0, Walk.nil p, hp, Nat.le_refl 0⟩
  | cons z zs ih =>
    obtain ⟨q, i, u, hq⟩ := extend h hp z
    obtain ⟨r, j, v, hr, mark⟩ := each q hq
    obtain ⟨s, k, path, hs, count⟩ := ih hr
    exact ⟨s, _, join u (join v path), hs, by simp only [List.length_cons]; omega⟩

#print axioms common
#print axioms many
end RequestWord
