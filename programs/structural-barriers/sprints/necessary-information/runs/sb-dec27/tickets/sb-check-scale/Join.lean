import Reader

/-! Combine the two deterministic stages of the pinned upper proof.
Only the supplier knows S and H. The last decoder gets just the report and z.
The bounds count slots. A blank is an extra symbol in each name field. -/

noncomputable section
namespace ScaleCheck
open Classical Anchor
variable {E I Y Z : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

def names (xs : List I) (count : ℕ) : List (Option I) :=
  xs.map some ++ List.replicate (count - xs.length) none

lemma nameLength (xs : List I) (count : ℕ) (h : xs.length ≤ count) :
    (names xs count).length = count := by
  simp only [names, List.length_append, List.length_map, List.length_replicate]
  omega

@[simp] lemma readNames (xs : List I) (count : ℕ) :
    (names xs count).filterMap id = xs := by
  have nil (n : ℕ) : (List.replicate n (none : Option I)).filterMap id = [] := by
    induction n with
    | zero => rfl
    | succ n ih => simp [List.replicate_succ, ih]
  have yes : (xs.map some).filterMap id = xs := by
    induction xs with
    | nil => rfl
    | cons a xs ih => simp only [List.map_cons, List.filterMap_cons, id_eq, ih]
  rw [names, List.filterMap_append, nil, yes, List.append_nil]

variable (active : I → Y → Prop) (M : I → Y → Bool)
    (R : I → Z → Prop) (Q : Y → Z → Prop) (vote : I → I → Bool)

lemma padCuts {t : ℕ} {J : Finset I} (h : small active M t J) (pad : List Bool) :
    pad.foldl (removeSide active M t) J = J := by
  have no : ¬ (large active M t J).Nonempty := by
    rintro ⟨y, hy⟩
    obtain ⟨b, hb⟩ := h y
    exact Nat.not_lt.mpr hb (hy b)
  induction pad with
  | nil => rfl
  | cons b rest ih =>
    have same : removeSide active M t J b = J := dif_neg no
    rw [List.foldl_cons, same, ih]

abbrev Output (I : Type*) := Bool × List (Option I)

def decode (p : Output I) (z : Z) :=
  read R p.1 (p.2.filterMap id).toFinset z

def works (J : Finset I) (y : Y) (t : ℕ) (p : Output I) : Prop :=
  p.2.length = t ∧
    ∀ i ∈ J, active i y →
      (∀ j ∈ J, active j y → compared R (Q y) i j →
        vote i j = M i y ∧ vote j i = M i y) →
      ∀ z, Q y z → R i z → decode R p z = M i y

lemma canReport (J : Finset I) (y : Y) (t : ℕ) (h : small active M t J) :
    ∃ p, works active M R Q vote J y t p := by
  obtain ⟨b, L, size, good⟩ := report active M R (Q y) vote J y t h
  refine ⟨(b, names L.toList t), nameLength _ _ (by simpa using size), ?_⟩
  simpa only [decode, readNames, Finset.toList_toFinset] using good

def chooseReport (J : Finset I) (y : Y) (t : ℕ) : Output I :=
  if h : small active M t J then
    Classical.choose (canReport active M R Q vote J y t h)
  else
    (false, List.replicate t none)

lemma bounded (J : Finset I) (y : Y) (t : ℕ) :
    (chooseReport active M R Q vote J y t).2.length = t := by
  unfold chooseReport
  split
  · rename_i h
    exact (Classical.choose_spec (canReport active M R Q vote J y t h)).1
  · exact List.length_replicate

variable [Fintype I] (d : I → Y → E)

def observer (g : E) (y : Y) (t : ℕ) (rows : List (Option I)) (bits : List Bool) : Output I :=
  let v := (rows.filterMap id).foldl (update active d g) 0
  let M' := table d v
  let J := bits.foldl (removeSide active M' t) Finset.univ
  chooseReport active M' R Q vote J y t

/-- Every report has exactly t slots, even for a malformed transcript. -/
theorem reportSize (g : E) (y : Y) (t : ℕ) (rows : List (Option I)) (bits : List Bool) :
    (observer active R Q vote d g y t rows bits).2.length = t := by
  unfold observer
  exact bounded _ _ _ _ _ _ _ _

/-- There is one padded description before g, y or the comparison block is known.
Its correctness needs accurate votes only on pairs incident to the witness i.
The last sign is the supplier prediction, whose accuracy is a separate hypothesis
of the probabilistic argument. -/
theorem fixed {S : Set I} (H : E) (m : margins active d S H) (hh : ‖H‖ ≤ 1)
    (agree : unanimous active (table d H) S) (t : ℕ) :
    ∃ (rows : List (Option I)) (bits : List Bool),
      rows.length = 37 ∧ bits.length = Fintype.card I / (t+1) ∧
      ∀ g : E, ‖H - g‖ ≤ 1/200 → ∀ (y : Y) (votes : I → I → Bool),
      ∀ i ∈ S, active i y →
        (∀ j, active j y → compared R (Q y) i j →
          votes i j = table d H i y ∧ votes j i = table d H i y) →
        ∀ z, Q y z → R i z →
          decode R (observer active R Q votes d g y t rows bits) z = table d H i y := by
  obtain ⟨l, b, rowsOK, bitsOK, follows⟩ :=
    encoded active d H m hh agree t Finset.univ (by intro i _; exact Finset.mem_univ _)
  rw [Finset.card_univ] at bitsOK
  let pad := List.replicate (Fintype.card I / (t+1) - b.length) false
  refine ⟨names l 37, b ++ pad, nameLength _ _ rowsOK, ?_, ?_⟩
  · simp only [List.length_append, pad, List.length_replicate]
    omega
  intro g close y votes i hi ha accurate z hq hz
  let v := l.foldl (update active d g) 0
  let J := b.foldl (removeSide active (table d v) t) Finset.univ
  obtain ⟨_, right, kept, few⟩ := follows g close
  have agreeAt : table d v i y = table d H i y := right i hi y ha
  have wk : works active (table d v) R Q votes J y t
      (chooseReport active (table d v) R Q votes J y t) := by
    unfold chooseReport
    rw [dif_pos few]
    exact Classical.choose_spec _
  unfold observer
  rw [readNames]
  have done : (b ++ pad).foldl (removeSide active (table d v) t) Finset.univ = J := by
    rw [List.foldl_append]
    exact padCuts active _ few _
  change decode R (chooseReport active (table d v) R Q votes
    ((b ++ pad).foldl (removeSide active (table d v) t) Finset.univ) y t) z = _
  rw [done, ← agreeAt]
  refine wk.2 i (kept hi) ha ?_ z hq hz
  intro j _ hj comparedPair
  rw [agreeAt]
  exact accurate j hj comparedPair

#print axioms reportSize
#print axioms fixed
end ScaleCheck
