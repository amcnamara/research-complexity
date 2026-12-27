import Std

namespace Simultaneous

abbrev Word (n : Nat) := Fin n → Bool

def put {n : Nat} (b : Bool) (x : Word n) : Word (n+1) :=
  Fin.cases (motive := fun _ => Bool) b x

theorem tailEq {n : Nat} {x y : Word n} {b : Bool} (h : put b x = put b y) : x = y := by
  funext i
  simpa [put] using congrFun h i.succ

def words : (n : Nat) → List (Word n)
  | 0 => [fun _ => false]
  | n+1 => (words n).map (put false) ++ (words n).map (put true)

theorem size (n : Nat) : (words n).length = 2^n := by
  induction n with
  | zero => rfl
  | succ k ih => simp [words, ih, Nat.pow_succ, Nat.mul_two]

theorem enumerated {n : Nat} (x : Word n) : x ∈ words n := by
  induction n with
  | zero =>
    simp only [words, List.mem_singleton]
    funext i
    exact Fin.elim0 i
  | succ k ih =>
    let y : Word k := fun i => x i.succ
    have e : put (x 0) y = x := by
      funext i
      cases i using Fin.cases <;> simp [put, y]
    rw [words, List.mem_append]
    cases h : x 0
    · exact Or.inl (List.mem_map.mpr ⟨y, ih y, h ▸ e⟩)
    · exact Or.inr (List.mem_map.mpr ⟨y, ih y, h ▸ e⟩)

private theorem splitLength {A : Type} (xs : List A) (p : A → Bool) :
    (xs.filter p).length + (xs.filter fun x => !(p x)).length = xs.length := by
  induction xs with
  | nil => rfl
  | cons a s ih =>
    cases h : p a <;> simp [List.filter_cons, h] <;> omega

theorem need {A : Type} {n : Nat} (f : Word n → A) (cover : List A)
    (ok : ∀ x, f x ∈ cover) (inj : ∀ x y, f x = f y → x = y) :
    2^n ≤ cover.length := by
  classical
  induction n generalizing cover with
  | zero =>
    exact List.length_pos_of_mem (ok (fun _ => false))
  | succ k ih =>
    let p : A → Bool := fun a => decide (∃ x : Word k, f (put false x) = a)
    have l : 2^k ≤ (cover.filter p).length := by
      apply ih (fun x => f (put false x))
      · intro x
        exact List.mem_filter.mpr ⟨ok _, decide_eq_true ⟨x, rfl⟩⟩
      · exact fun _ _ h => tailEq (inj _ _ h)
    have r : 2^k ≤ (cover.filter fun a => !(p a)).length := by
      apply ih (fun x => f (put true x))
      · intro y
        have no : ¬ ∃ x : Word k, f (put false x) = f (put true y) := by
          rintro ⟨x, e⟩
          have := congrFun (inj _ _ e) 0
          simp [put] at this
        exact List.mem_filter.mpr ⟨ok _, by simp [p, no]⟩
      · exact fun _ _ h => tailEq (inj _ _ h)
    rw [Nat.pow_succ]
    have := splitLength cover p
    omega

theorem excess {d v : Nat} (gap : v < d) (f : Word d → Word v) :
    ∃ x y, x ≠ y ∧ f x = f y := by
  classical
  apply Classical.byContradiction
  intro bad
  have inj : ∀ x y, f x = f y → x = y := by
    intro x y h
    exact Classical.byContradiction fun ne => bad ⟨x,y,ne,h⟩
  have bound := need f (words v) (fun x => enumerated (f x)) inj
  rw [size] at bound
  exact Nat.not_le_of_lt (Nat.pow_lt_pow_of_lt (by decide : 1 < 2) gap) bound

#print axioms excess
end Simultaneous

namespace Simultaneous

variable {A R : Type} {d v : Nat}

/-- The selected positions are site i. Their singleton erasure witnesses are P i.
    A raw table is the predicate specifying where its ones occur. -/
def piece (site : Fin d → A) (P : Fin d → A → Prop) (i : Fin d) (b : Bool) (a : A) :=
  P i a ∨ (a = site i ∧ b = true)

def fill (site : Fin d → A) (P : Fin d → A → Prop) (x : Word d) (a : A) :=
  ∃ i, piece site P i (x i) a

/-- The red reader for one edge can see only that edge and its own witness.
    No disjointness at the blue readers is assumed. -/
structure Patch (A R : Type) (d v : Nat) where
  site : Fin d → A
  P : Fin d → A → Prop
  red : Fin d → R
  blue : Fin v → R
  reads : R → A → Prop
  answer : R → (A → Prop) → Bool
  depends : ∀ r X Y, (∀ a, reads r a → (X a ↔ Y a)) → answer r X = answer r Y
  own : ∀ i, reads (red i) (site i)
  fresh : ∀ i, ¬ P i (site i)
  cover : ∀ r i, reads r (site i) → r = red i ∨ ∃ j, r = blue j
  isolated : ∀ i j a, reads (red i) a → (P j a ∨ a = site j) → j = i
  erase : ∀ i, answer (red i) (piece site P i false) =
                 answer (red i) (piece site P i true)

namespace Patch
variable (H : Patch A R d v)

theorem restrictRed (i : Fin d) (x : Word d) (a : A) (ha : H.reads (H.red i) a) :
    fill H.site H.P x a ↔ piece H.site H.P i (x i) a := by
  constructor
  · rintro ⟨j, hj⟩
    have e : j = i := H.isolated i j a ha (hj.imp_right And.left)
    subst j
    exact hj
  · exact fun h => ⟨i,h⟩

theorem value (i : Fin d) (x : Word d) :
    fill H.site H.P x (H.site i) ↔ x i = true := by
  rw [H.restrictRed i x _ (H.own i)]
  simp [piece, H.fresh i]

theorem redFixed (i : Fin d) (x y : Word d) :
    H.answer (H.red i) (fill H.site H.P x) = H.answer (H.red i) (fill H.site H.P y) := by
  rw [H.depends _ _ _ (H.restrictRed i x), H.depends _ _ _ (H.restrictRed i y)]
  cases x i <;> cases y i
  · rfl
  · exact H.erase i
  · exact (H.erase i).symm
  · rfl

theorem collide (gap : v < d) :
    ∃ x y, fill H.site H.P x ≠ fill H.site H.P y ∧
    ∀ r, H.answer r (fill H.site H.P x) = H.answer r (fill H.site H.P y) := by
  obtain ⟨x,y,ne,blueEq⟩ := excess gap (fun z j =>
    H.answer (H.blue j) (fill H.site H.P z))
  refine ⟨x,y,?_,?_⟩
  · intro same
    apply ne
    funext i
    have h : x i = true ↔ y i = true := by
      rw [← H.value i x, ← H.value i y, same]
    cases hx : x i <;> cases hy : y i <;> simp_all
  · intro r
    by_cases touches : ∃ i, H.reads r (H.site i)
    · obtain ⟨i,h⟩ := touches
      rcases H.cover r i h with e | ⟨j,e⟩
      · subst r
        exact H.redFixed i x y
      · subst r
        exact congrFun blueEq j
    · apply H.depends
      intro a ha
      have off : ∀ i, a ≠ H.site i := by
        intro i h
        exact touches ⟨i, h ▸ ha⟩
      simp [fill, piece, off]

#print axioms restrictRed
#print axioms redFixed
#print axioms collide
end Patch

/-- The two hypotheses of the selection step imply Patch.isolated. -/
theorem colorSeparation (site : Fin d → A) (P : Fin d → A → Prop)
    (red : Fin d → R) (reads : R → A → Prop) (marked : R → Prop)
    (isRed : ∀ i, marked (red i))
    (distinct : ∀ i j, red i = red j → i = j)
    (kept : ∀ j r a, reads r a → (P j a ∨ a = site j) → marked r → r = red j) :
    ∀ i j a, reads (red i) a → (P j a ∨ a = site j) → j = i := by
  intro i j a h u
  exact distinct j i (kept j (red i) a h u (isRed i)).symm

/-- The list theorem is only required for one root depending on the lists.
    Every eligible cycle must avoid all of that root's forbidden colors. -/
theorem twoCycles {V C : Type} (Cycles : V → List C → Prop) (m : Nat)
    (short : ∀ i l, Cycles i l → l.length ≤ m)
    (avoid : ∀ F : V → List C, (∀ i, (F i).length ≤ m) →
      ∃ i l, Cycles i l ∧ ∀ c ∈ l, c ∉ F i) :
    ∃ i l k, Cycles i l ∧ Cycles i k ∧ ∀ c ∈ k, c ∉ l := by
  classical
  let F : V → List C := fun i =>
    if h : ∃ l, Cycles i l then Classical.choose h else []
  have cap : ∀ i, (F i).length ≤ m := by
    intro i
    unfold F
    split
    · rename_i e
      exact short i _ (Classical.choose_spec e)
    · simp
  obtain ⟨i,k,hk,free⟩ := avoid F cap
  have someCycle : ∃ l, Cycles i l := ⟨k,hk⟩
  have chosen : Cycles i (F i) := by
    simpa [F, someCycle] using Classical.choose_spec someCycle
  exact ⟨i, F i, k, chosen, hk, free⟩

#print axioms colorSeparation
#print axioms twoCycles
end Simultaneous
