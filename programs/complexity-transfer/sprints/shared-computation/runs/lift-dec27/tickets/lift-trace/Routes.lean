import Five

/-! The routing construction for an arbitrary nonempty finite block set.
Internal occurrences are unshared binary nodes. Terminal references with
the same name refer to one common rectangle. -/

namespace Five

open Forced.Cover

variable {A B K : Type}

/-- A routing tree with n terminal references, hence n-1 internal nodes.
The two children can extend beyond the parent. -/
inductive Route (term : K → A → B → Prop) : (A → Prop) → (B → Prop) → Nat → Prop
  | leaf {X Y} (k : K) (valid : ∀ a b, X a → Y b → term k a b) : Route term X Y 1
  | rows {X L R Y m n} (left : Route term L Y m) (right : Route term R Y n)
      (split : ∀ a, X a → L a ∨ R a) : Route term X Y (m+n)
  | cols {X Y L R m n} (left : Route term X L m) (right : Route term X R n)
      (split : ∀ b, Y b → L b ∨ R b) : Route term X Y (m+n)

variable {I : Type}

abbrev Name (I : Type) (odd : Bool) := I × ↥(keys odd)

def name (odd : Bool) (i : I) (r : Row) (c : Clause) : Name I odd :=
  (i,⟨(c,rep odd c r),Finset.mem_filter.mpr
    ⟨Finset.mem_univ _,(by decide : ∀ o d u, rep o d (rep o d u) = rep o d u) odd c r⟩⟩)

def term (odd : Bool) (k : Name I odd) (a : I × Row) (b : Tables I) : Prop :=
  (a.1 = k.1 ∧ rep odd k.2.val.1 a.2 = k.2.val.2) ∧
    fails k.2.val.1 (read odd k.2.val.2 (b k.1))

lemma repRead (odd : Bool) (c : Clause) (r : Row) (b : R → R → Bool) :
    fails c (read odd (rep odd c r) b) = fails c (read odd r b) := by
  cases odd <;> fin_cases c <;> fin_cases r <;> rfl

theorem sound (odd : Bool) (k : Name I odd) :
    (∀ a b d e, term odd k a b → term odd k d e → term odd k a e) ∧
    (∀ a b, term odd k a b → fails k.2.val.1 (read odd a.2 (b a.1))) := by
  refine ⟨fun _ _ _ _ h g => ⟨h.1,g.2⟩,?_⟩
  rintro a b ⟨⟨i,h⟩,valid⟩
  rw [← h,repRead] at valid
  rw [i]
  exact valid

lemma named {odd : Bool} {i : I} {r c} {b : Tables I}
    (h : fails c (read odd r (b i))) : term odd (name odd i r c) (i,r) b :=
  ⟨⟨rfl,rfl⟩,(repRead _ _ _ _).trans h⟩

lemma answer : ∀ z : Bits, ∃ c, fails c z := by decide

variable {odd : Bool} {i : I} {r : Row} {Y : Tables I → Prop}

/-- Classify at a single row by a nonempty list of possible labels. -/
lemma classify (C : Finset Clause) (ne : C.Nonempty)
    (covers : ∀ b, Y b → ∃ c ∈ C, fails c (read odd r (b i))) :
    Route (term odd) (fun a => a = (i,r)) Y C.card := by
  induction C using Finset.strongInductionOn generalizing Y with
  | _ C ih =>
    obtain ⟨c,hc⟩ := ne
    let yes := fun b : Tables I => fails c (read odd r (b i)) = true
    have left : Route (term odd) (fun a => a = (i,r)) yes 1 := by
      apply Route.leaf (name odd i r c)
      rintro a b rfl h
      exact named h
    rw [← Finset.card_erase_add_one hc, Nat.add_comm]
    by_cases more : (C.erase c).Nonempty
    · have tail := ih (C.erase c) (Finset.erase_ssubset hc)
          (Y := fun b => Y b ∧ ¬ yes b) more (by
        rintro b ⟨hb,no⟩
        obtain ⟨d,hd,ans⟩ := covers b hb
        exact ⟨d,Finset.mem_erase.mpr ⟨fun eq => no (show fails c (read odd r (b i)) from eq ▸ ans),hd⟩,ans⟩)
      exact .cols left tail (fun b hb => or_iff_not_imp_left.mpr (fun h => ⟨hb,h⟩))
    · rw [Finset.not_nonempty_iff_eq_empty.mp more,Finset.card_empty]
      apply Route.leaf (name odd i r c)
      rintro a b rfl hb
      obtain ⟨d,hd,ans⟩ := covers b hb
      have eq : d = c := by
        apply not_not.mp
        intro nd
        exact more ⟨d,Finset.mem_erase.mpr ⟨nd,hd⟩⟩
      subst d
      exact named ans


def allB (_ : Tables I) := True

def group (odd : Bool) (i : I) (rs : List Row) (n : Nat) :=
  Route (term odd) (fun a => a.1 = i ∧ a.2 ∈ rs) allB n

lemma group.join {rs ds : List Row} {m n}
    (g : group odd i rs m) (h : group odd i ds n) : group odd i (rs ++ ds) (m+n) := by
  apply Route.rows g h
  rintro a ⟨hi,h⟩
  exact (List.mem_append.mp h).imp (fun v => ⟨hi,v⟩) (fun v => ⟨hi,v⟩)

lemma single (odd : Bool) (i : I) (r : Row) : group odd i [r] 5 := by
  have h : (fun a : I × Row => a.1 = i ∧ a.2 ∈ [r]) = (fun a => a = (i,r)) := by
    funext a
    simp [Prod.ext_iff]
  unfold group
  rw [h]
  exact classify Finset.univ Finset.univ_nonempty (by
    intro b _
    obtain ⟨c,hc⟩ := answer (read odd r (b i))
    exact ⟨c,Finset.mem_univ _,hc⟩)

lemma four (c : Clause) (no : ∀ b, Y b → ¬ fails c (read odd r (b i))) :
    Route (term odd) (fun a => a = (i,r)) Y 4 := by
  have size : (Finset.univ.erase c).card = 4 := (by decide :
    ∀ d : Clause, (Finset.univ.erase d).card = 4) c
  rw [← size]
  apply classify _ (Finset.card_pos.mp (by omega))
  intro b hb
  obtain ⟨d,hd⟩ := answer (read odd r (b i))
  refine ⟨d,Finset.mem_erase.mpr ⟨?_,Finset.mem_univ _⟩,hd⟩
  intro eq
  subst d
  exact no b hb hd

lemma line (odd : Bool) (i : I) (r s : Row) (c : Clause)
    (eq : rep odd c r = rep odd c s) : group odd i [r,s] 9 := by
  let yes := fun b : Tables I => fails c (read odd r (b i)) = true
  have left : Route (term odd) (fun a => a.1 = i ∧ a.2 ∈ [r,s]) yes 1 := by
    apply Route.leaf (name odd i r c)
    rintro a b ⟨ha,h⟩ hb
    refine ⟨⟨ha,?_⟩,(repRead odd c r (b i)).trans hb⟩
    simp at h
    rcases h with h|h
    · rw [h]; rfl
    · rw [h]; exact eq.symm
  have one := four (odd := odd) (i := i) (r := r) (Y := fun b => ¬ yes b) c
    (fun _ hb => hb)
  have two := four (odd := odd) (i := i) (r := s) (Y := fun b => ¬ yes b) c (by
    intro b no h
    exact no ((repRead odd c r (b i)).symm.trans
      (by rw [eq,repRead]; exact h)))
  refine Route.cols left (Route.rows one two ?_) (fun b _ => Classical.em (yes b))
  intro a h
  simp [Prod.ext_iff] at h ⊢
  exact and_or_left.mp h

def refs (odd : Bool) : Nat := if odd then 32 else 33

lemma block (odd : Bool) (i : I) :
    Route (term odd) (fun a : I × Row => a.1 = i) allB (refs odd) := by
  have use (rs : List Row) (full : ∀ r : Row, r ∈ rs) (h : group odd i rs (refs odd)) :
      Route (term odd) (fun a : I × Row => a.1 = i) allB (refs odd) := by
    unfold group at h
    simpa [full] using h
  cases odd
  · exact use [0,1,2,5,6,3,4] (by decide) <|
      (line false i 0 1 1 rfl).join ((single false i 2).join
        ((line false i 5 6 3 rfl).join ((single false i 3).join (single false i 4))))
  · exact use [0,1,2,3,5,6,4] (by decide) <|
      (line true i 0 1 1 rfl).join ((line true i 2 3 2 rfl).join
        ((line true i 5 6 3 rfl).join (single true i 4)))


lemma blocks (odd : Bool) (U : Finset I) (nonempty : U.Nonempty) :
    Route (term odd) (fun a : I × Row => a.1 ∈ U) allB (refs odd * U.card) := by
  classical
  induction U using Finset.strongInductionOn with
  | _ U ih =>
    obtain ⟨i,hi⟩ := nonempty
    rw [← Finset.card_erase_add_one hi,Nat.mul_add,Nat.mul_one]
    by_cases more : (U.erase i).Nonempty
    · apply Route.rows (ih _ (Finset.erase_ssubset hi) more) (block odd i)
      intro a ha
      by_cases eq : a.1 = i
      · exact .inr eq
      · exact .inl (Finset.mem_erase.mpr ⟨eq,ha⟩)
    · have eq : U = {i} := by
        ext j
        rw [Finset.mem_singleton]
        exact ⟨fun hj => not_not.mp (fun ne => more ⟨j,Finset.mem_erase.mpr ⟨ne,hj⟩⟩),
               fun e => e.symm ▸ hi⟩
      rw [Finset.not_nonempty_iff_eq_empty.mp more,eq]
      simpa using block odd i

/-- At most refs * t - 1 internal vertices and 32 * t distinct named
terminal rectangles. -/
theorem routes [Fintype I] [Nonempty I] (odd : Bool) :
    Route (term (I := I) odd) (fun _ => True) (fun _ => True) (refs odd * Fintype.card I) ∧
    Fintype.card (Name I odd) = 32 * Fintype.card I := by
  constructor
  · simpa [allB] using blocks (I := I) odd Finset.univ Finset.univ_nonempty
  · simp [Name,Fintype.card_prod,count,Nat.mul_comm]

#print axioms Five.sound
#print axioms Five.routes
end Five
