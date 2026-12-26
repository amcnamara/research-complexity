import Std

/- Integer crossing, finite differences, and composition into a single
   slice identifier. No probabilistic hypothesis in these lemmas. -/
namespace RegionalReports

/-- A list of nonnegative orders of sum at least half the budget,
    each at most half, has a prefix in the permitted moment range. -/
theorem orderPrefix (c : Nat) (js : List Nat)
    (small : ∀ j ∈ js, 2*j ≤ c) (hit : c ≤ 2*js.sum) :
    ∃ pre post, js = pre ++ post ∧ c ≤ 2*pre.sum ∧ pre.sum ≤ c := by
  have aux : ∀ (xs : List Nat) (a : Nat), 2*a ≤ c →
      (∀ j ∈ xs, 2*j ≤ c) → c ≤ 2*(a + xs.sum) →
      ∃ pre post, xs = pre ++ post ∧ c ≤ 2*(a+pre.sum) ∧ a+pre.sum ≤ c := by
    intro xs
    induction xs with
    | nil =>
      intro a ha _ hh
      exact ⟨[], [], rfl, hh, by simp; omega⟩
    | cons j xs ih =>
      intro a ha s h
      have hj := s j (by simp)
      by_cases reached : c ≤ 2*(a+j)
      · exact ⟨[j], xs, rfl, by simpa, by simp; omega⟩
      have s' : ∀ i ∈ xs, 2*i ≤ c := fun i hi => s i (by simp [hi])
      simp only [List.sum_cons] at h
      obtain ⟨u,v,rfl,lo,up⟩ := ih (a+j) (by omega) s' (by omega)
      exact ⟨j::u, v, rfl, by simp; omega, by simp; omega⟩
  simpa using aux js 0 (by omega) small (by simpa using hit)

/- Expand one overwrite at a time around the original point. For
    integer-valued functions (including cleared rational denominators)
    each term below is a signed mixed difference at the initial vector. -/
variable {X : Type}
def diff (f : X → Int) (u : X → X) : X → Int := fun x => f (u x) - f x

def terms (f : X → Int) (x : X) : List (X → X) → List Int
  | [] => [f x]
  | u::us => terms f x us ++ terms (diff f u) x us

private theorem cat (a b : List Int) : (a ++ b).sum = a.sum + b.sum := by
  induction a with
  | nil => simp
  | cons x xs ih => simp [ih, Int.add_assoc]

theorem expand (f : X → Int) (x : X) (us : List (X → X)) :
    (terms f x us).sum = f (us.foldr (fun u y => u y) x) := by
  induction us generalizing f with
  | nil => simp [terms]
  | cons u us ih =>
    simp only [terms, cat, ih, List.foldr_cons, diff]
    omega

theorem envelope (f : X → Int) (x : X) (us : List (X → X)) :
    (f (us.foldr (fun u y => u y) x)).natAbs ≤
      ((terms f x us).map Int.natAbs).sum := by
  rw [← expand f x us]
  generalize terms f x us = a
  induction a with
  | nil => simp
  | cons z zs ih =>
    simp only [List.sum_cons, List.map_cons]
    omega

/-- If no group misses the input, a member of the Cartesian product
    works on this input. The implication inside the conclusion quantifies
    over the entire slice. Extra implications are harmless. -/
theorem compose {I J : Type} (slice : X → Prop) (raw pred : I → X → Prop)
    (group : I → J) (Entry : J → Type)
    (choose : ∀ j, Entry j → I → Prop) (x : X)
    (found : ∀ j, ∃ a : Entry j, ∀ i, group i = j →
      (choose j a i → raw i x) ∧ (¬choose j a i → pred i x)) :
    ∃ e : ∀ j, Entry j,
      (∀ i, choose (group i) (e (group i)) i → raw i x) ∧
      ∀ i, ¬(∀ y, slice y →
        (∀ l, choose (group l) (e (group l)) l → raw l y) → raw i y) → pred i x := by
  let e : ∀ j, Entry j := fun j => Classical.choose (found j)
  have ok := fun i => Classical.choose_spec (found (group i)) i rfl
  refine ⟨e, fun i => (ok i).1, ?_⟩
  intro i no
  exact (ok i).2 (fun take => no (fun _ _ all => all i take))

#print axioms orderPrefix
#print axioms expand
#print axioms envelope
#print axioms compose
end RegionalReports
