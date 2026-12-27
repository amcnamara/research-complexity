/-! With a public anchor outside the observer set, every anchor coordinate
has normal bit one. The observer can project onto the legal subspace there. -/
namespace AffinePairs

variable {A B : Type}

/-- A vector and the anchor unit suffice. The formula uses XOR only. -/
def project (n : A → Bool) (add : A → A → A) (e z : A) : A :=
  if n z then add z e else z

theorem legal (n : A → Bool) (add : A → A → A) (e z : A)
    (lin : ∀ x y, n (add x y) = (n x ^^ n y)) (out : n e = true) :
    n (project n add e z) = false := by
  unfold project
  split
  · rename_i h
    rw [lin, out, h]
    rfl
  · rename_i h
    exact Bool.eq_false_iff.mpr h

/-- The observer gets every projected evaluation. The supplier sends only
the XOR of the unprojected ones. -/
theorem recover (n : A → Bool) (add : A → A → A) (e z : A)
    (read : A → Bool) (lin : ∀ x y, read (add x y) = (read x ^^ read y)) :
    (read z ^^ read (project n add e z)) = (n z && read e) := by
  unfold project
  cases h : n z <;> simp [h, lin]

/-- Every contributing tag comes from the single common position.
The functions on the list already include the correction for affine offsets. -/
theorem unique (S G tag : B → Bool) (i : B) (xs : List B)
    (only : ∀ j, S j = true → G j = true → j = i)
    (absent : ∀ j, G j = false → tag j = false)
    (miss : i ∉ xs) :
    (xs.map fun j => S j && tag j).foldr Bool.xor false = false := by
  induction xs with
  | nil => rfl
  | cons j js ih =>
    have no : i ∉ js := fun hi => miss (List.mem_cons_of_mem j hi)
    have hz : (S j && tag j) = false := by
      cases hs : S j
      · rfl
      cases hg : G j
      · simp [absent j hg]
      · exact False.elim (miss (List.mem_cons.mpr (Or.inl (only j hs hg).symm)))
    simp only [List.map_cons, List.foldr_cons, hz, ih no]
    rfl

#print axioms legal
#print axioms recover
#print axioms unique
end AffinePairs
