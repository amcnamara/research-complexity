import Std

/- What a single changed record can do at the zero word and at its red mate.
   Index positions I and vertex coordinates V are arbitrary.
   Changing one input address is allowed. -/
namespace OneBit

structure Row (I V : Type) where
  name : I → V
  unique : ∀ i j, name i = name j → i = j
  table : (I → Bool) → Bool

variable {I V : Type}

def read (r : Row I V) (x : V → Bool) := r.table (fun i => x (r.name i))

def adjacent (r s : Row I V) :=
    (r.name = s.name ∧ ∀ u v, r.table u ≠ s.table u → r.table v ≠ s.table v → u = v) ∨
    (r.table = s.table ∧ ∃ j, ∀ i, i ≠ j → r.name i = s.name i)

def uses (r : Row I V) (q : V) := ∃ i, r.name i = q

def zero : V → Bool := fun _ => false

variable [DecidableEq V]

def red (q : V) : V → Bool := fun v => decide (v = q)

theorem blue_switch (q : V) (r s : Row I V) (step : adjacent r s)
    (change : read r zero ≠ read s zero) (same : read r (red q) = read s (red q)) :
    uses r q ∧ uses s q ∧ ∀ x, x q = true → read r x = read s x := by
  rcases step with ⟨names, one⟩ | ⟨table, _⟩
  · unfold read at same change
    rw [← names] at same change
    have used : uses r q := by
      apply Classical.byContradiction
      intro h
      apply change
      have ez : (fun i => red q (r.name i)) = fun i => zero (r.name i) := by
        funext i
        have bad : r.name i ≠ q := fun e => h ⟨i,e⟩
        simp [red, zero, bad]
      rw [← ez]
      exact same
    obtain ⟨i, hi⟩ := used
    refine ⟨⟨i,hi⟩, ⟨i, by rw [← names, hi]⟩, ?_⟩
    intro x hx
    unfold read
    rw [← names]
    apply Classical.byContradiction
    intro h
    have bad := congrFun (one _ _ change h) i
    simp [zero, hi, hx] at bad
  · exact (change (by simp [read, zero, table])).elim

theorem red_switch (q : V) (r s : Row I V) (step : adjacent r s)
    (change : read r (red q) ≠ read s (red q)) (hr : uses r q) (hs : uses s q) :
    ∀ x, x q = false → read r x = read s x := by
  obtain ⟨i, hi⟩ := hr
  obtain ⟨j, hj⟩ := hs
  rcases step with ⟨names, one⟩ | ⟨table, k, same⟩
  · intro x hx
    unfold read at change ⊢
    rw [← names] at change ⊢
    apply Classical.byContradiction
    intro h
    have bad := congrFun (one _ _ change h) i
    simp [red, hi, hx] at bad
  · have eq : i = j := by
      by_cases h : i = k
      · by_cases h' : j = k
        · exact h.trans h'.symm
        exact r.unique i j (by rw [hi, same j h', hj])
      exact s.unique i j (by rw [← same i h, hi, hj])
    exfalso
    apply change
    unfold read
    rw [table]
    apply congrArg s.table
    funext a
    by_cases h : a = i
    · rw [h, hi, eq, hj]
    have t : r.name a ≠ q := fun e => h (r.unique a i (e.trans hi.symm))
    have u : s.name a ≠ q := fun e => h ((s.unique a j (e.trans hj.symm)).trans eq.symm)
    simp [red, t, u]


-- Calibration in many.md. At x all its 1 positions are named on both
-- sides. A genuine change there must be an entry change.
omit [DecidableEq V] in
theorem supported (r s : Row I V) (x : V → Bool) (step : adjacent r s)
    (change : read r x ≠ read s x)
    (cover : ∀ v, x v = true → uses r v ∧ uses s v) :
    r.name = s.name ∧ ∀ u v, r.table u ≠ s.table u → r.table v ≠ s.table v → u = v := by
  rcases step with ok | ⟨table,k,same⟩
  · exact ok
  exfalso
  apply change
  unfold read
  rw [table]
  apply congrArg s.table
  funext i
  by_cases h : i = k
  · subst i
    by_cases g : r.name k = s.name k
    · rw [g]
    have left : x (r.name k) ≠ true := by
      intro t
      obtain ⟨j,hj⟩ := (cover _ t).2
      by_cases E : j = k
      · exact g (E ▸ hj.symm)
      have d : r.name j = r.name k := (same j E).trans hj
      exact E (r.unique j k d)
    have right : x (s.name k) ≠ true := by
      intro t
      obtain ⟨j,hj⟩ := (cover _ t).1
      by_cases E : j = k
      · exact g (E ▸ hj)
      have d : s.name j = s.name k := (same j E).symm.trans hj
      exact E (s.unique j k d)
    cases l : x (r.name k) <;> cases u : x (s.name k) <;> simp_all
  · rw [same i h]

-- The changed entry at x cannot be read on the other side of q if
-- the word differing just at q is unchanged.
omit [DecidableEq V] in
theorem opposite (r s : Row I V) (q : V) (x y : V → Bool)
    (close : ∀ v, v ≠ q → x v = y v)
    (names : r.name = s.name)
    (one : ∀ u v, r.table u ≠ s.table u → r.table v ≠ s.table v → u = v)
    (change : read r x ≠ read s x) (fixed : read r y = read s y) :
    ∀ z, z q ≠ x q → read r z = read s z := by
  intro z h
  unfold read at change fixed ⊢
  rw [← names] at change fixed ⊢
  apply Classical.byContradiction
  intro hz
  have eq := one _ _ change hz
  apply change
  have same : (fun i => x (r.name i)) = fun i => y (r.name i) := by
    funext i
    apply close
    intro bad
    have ew := congrFun eq i
    simp only [bad] at ew
    exact h ew.symm
  rw [same]
  exact fixed

#print axioms supported
#print axioms opposite

#print axioms blue_switch
#print axioms red_switch
end OneBit
