import Joint
import Mathlib.Data.Finset.Max

/-! Walks need no acyclicity for the cancellation argument. "Visit" permits
a mark at the final vertex, so reverse visits are precisely the queried bits. -/
namespace PathPrice
open Finset
variable {V : Type*}

inductive Visit (E : V → V → Prop) (s : V) (M : Finset V) : V → Prop
  | start : Visit E s M s
  | step {x y} : Visit E s M x → x ∉ M → E x y → Visit E s M y

def rev (E : V → V → Prop) (x y : V) : Prop := E y x
def Opened (E : V → V → Prop) (s t : V) (M : Finset V) : Prop :=
  Visit E s M t ∧ t ∉ M

-- Other may be an arbitrary source predicate excluding the distinguished one.
def Alone (E : V → V → Prop) (other : V → Prop) (s t : V) (M : Finset V) : Prop :=
  Opened E s t M ∧ ∀ j, other j → ¬Opened E j t M

variable {E : V → V → Prop} {s t v i : V} {A B M : Finset V}
  {other : V → Prop}

theorem relax (sub : A ⊆ B) (h : Visit E s B v) : Visit E s A v := by
  induction h with
  | start => exact .start
  | step _ hn edge ih => exact .step ih (fun a => hn (sub a)) edge

theorem join (f : Visit E s M v) (g : Visit (rev E) t M v)
    (ok : v ∉ M) : Opened E s t M := by
  induction g with
  | start => exact ⟨f, ok⟩
  | step _ hn edge ih => exact ih (.step f ok edge) hn

theorem reverse (h : Opened E s t M) : Opened (rev E) t s M :=
  join (.start : Visit (rev E) t M t) h.1 h.2

noncomputable def front (E : V → V → Prop) (other : V → Prop) (B : Finset V) :=
  by
    classical
    exact B.filter (fun v => ∃ j, other j ∧ Visit E j B v)

theorem atFront :
    v ∈ front E other B ↔ v ∈ B ∧ ∃ j, other j ∧ Visit E j B v := by
  classical
  exact mem_filter

theorem block (hj : other i) (f : Visit E i (front E other B) v) :
    Visit E i B v := by
  induction f with
  | start => exact .start
  | step _ hn edge ih =>
    exact .step ih (fun hit => hn (atFront.mpr ⟨hit, i, hj, ih⟩)) edge

theorem divert (sub : M ⊆ B) (f : Visit E s M v) :
    Visit E s (front E other B) v ∨ ∃ j, other j ∧ Visit E j M v := by
  induction f with
  | start => exact .inl .start
  | @step x y _ hn edge ih =>
    rcases ih with stay|⟨j, hj, reach⟩
    · by_cases h : x ∈ front E other B
      · obtain ⟨j, hj, reach⟩ := (atFront.mp h).2
        exact .inr ⟨j, hj, .step (relax sub reach) hn edge⟩
      · exact .inl (.step stay h edge)
    · exact .inr ⟨j, hj, .step reach hn edge⟩

theorem frontAlone (sub : M ⊆ B) (h : Alone E other s t M) :
    Alone E other s t (front E other B) := by
  refine ⟨⟨?_, ?_⟩, ?_⟩
  · rcases divert (other := other) sub h.1.1 with ok | ⟨j, hj, f⟩
    · exact ok
    · exact False.elim (h.2 j hj ⟨f, h.1.2⟩)
  · intro ht
    obtain ⟨j, hj, reach⟩ := (atFront.mp ht).2
    exact h.2 j hj ⟨relax sub reach, h.1.2⟩
  · rintro j hj ⟨f, hn⟩
    have b := block hj f
    exact h.2 j hj ⟨relax sub b, fun a => hn (atFront.mpr ⟨sub a, j, hj, b⟩)⟩

theorem queried (sub : M ⊆ B) (h : Alone E other s t M)
    (hf : v ∈ front E other B) (seen : Visit (rev E) t M v) : v ∈ M := by
  obtain ⟨j, hj, reach⟩ := (atFront.mp hf).2
  by_contra absent
  exact h.2 j hj (join (relax sub reach) seen absent)

-- Distinct mask bits agree away from a single unread vertex i.
theorem hidden (unread : ¬ Visit E s A i)
    (same : ∀ z, z ≠ i → (z ∈ A ↔ z ∈ B)) :
    Visit E s B v ↔ Visit E s A v := by
  constructor
  · intro h
    induction h with
    | start => exact .start
    | @step x y _ hn eg ih =>
      have ne : x ≠ i := fun e => unread (e ▸ ih)
      exact .step ih (fun a => hn ((same x ne).mp a)) eg
  · intro h
    induction h with
    | start => exact .start
    | @step x y hx hn eg ih =>
      have ne : x ≠ i := fun e => unread (e ▸ hx)
      exact .step ih (fun b => hn ((same x ne).mpr b)) eg

theorem unchanged (unread : ¬ Visit (rev E) t A i)
    (same : ∀ z, z ≠ i → (z ∈ A ↔ z ∈ B)) :
    Alone E other s t B ↔ Alone E other s t A := by
  have hp (j : V) : Opened E j t B ↔ Opened E j t A := by
    have step : Opened (rev E) t j B ↔ Opened (rev E) t j A := by
      unfold Opened
      rw [hidden unread same]
      by_cases e : j = i
      · subst j
        simp [unread]
      · rw [same j e]
    exact ⟨fun p => reverse (step.mp (reverse p)), fun p => reverse (step.mpr (reverse p))⟩
  unfold Alone
  simp_rw [hp]

variable [DecidableEq V]
variable {U T : Finset V}

def toggle (M : Finset V) (x : V) : Finset V :=
  if x ∈ M then M.erase x else insert x M

theorem toggleSame (x : V) (z : V) (hne : z ≠ x) :
    z ∈ T ∪ M ↔ z ∈ T ∪ toggle M x := by
  unfold toggle
  split <;> simp [hne]

theorem toggleTwice (x : V) : toggle (toggle M x) x = M := by
  by_cases e : x ∈ M
  · simp [toggle, e, insert_erase e]
  · simp [toggle, e]

theorem toggleSign (x : V) :
    (-1:ℝ)^(toggle M x).card = -(-1:ℝ)^M.card := by
  by_cases e : x ∈ M
  · have eq : M.card = (M.erase x).card + 1 := (card_erase_add_one e).symm
    rw [toggle, if_pos e, eq, pow_succ]
    ring
  · rw [toggle, if_neg e, card_insert_of_not_mem e, pow_succ]
    ring

noncomputable def unread (E : V → V → Prop) (t : V) (U T M : Finset V) :=
  by
    classical
    exact U.filter fun v => ¬ Visit (rev E) t (T ∪ M) v

theorem memUnread :
    v ∈ unread E t U T M ↔ v ∈ U ∧ ¬ Visit (rev E) t (T ∪ M) v := by
  classical
  exact mem_filter

theorem sameUnread (h : i ∈ unread E t U T M) :
    unread E t U T (toggle M i) = unread E t U T M := by
  ext z
  rw [memUnread, memUnread, hidden (memUnread.mp h).2 (toggleSame i)]

-- The vertex chosen from an unread set depends only on that set.
noncomputable def swapMask (E : V → V → Prop) (t : V) (U T M : Finset V) :=
  if h : (unread E t U T M).Nonempty then toggle M h.choose else M

theorem stays (h : M ⊆ U) : swapMask E t U T M ⊆ U := by
  unfold swapMask
  split
  next e =>
    have u := (memUnread.mp e.choose_spec).1
    unfold toggle
    split
    · exact (erase_subset _ _).trans h
    · exact insert_subset u h
  · exact h

theorem swapTwice : swapMask E t U T (swapMask E t U T M) = M := by
  by_cases h : (unread E t U T M).Nonempty
  · have a : swapMask E t U T M = toggle M h.choose := dif_pos h
    rw [a, swapMask]
    simp only [sameUnread h.choose_spec, dif_pos h, toggleTwice]
  · simp [swapMask, h]

noncomputable def term (E : V → V → Prop) (other : V → Prop) (s t : V)
    (T M : Finset V) : ℝ := by
  classical
  exact if Alone E other s t (T ∪ M) then (-1:ℝ)^M.card else 0

theorem cancellation (dis : Disjoint T U) (h : M ⊆ U) (missing : ¬front E other (T ∪ U) ∩ U ⊆ M) :
    term E other s t T (swapMask E t U T M) = -term E other s t T M := by
  classical
  by_cases e : (unread E t U T M).Nonempty
  · rw [swapMask, dif_pos e]
    have same := unchanged (other := other) (s := s) (memUnread.mp e.choose_spec).2
      (toggleSame (T := T) (M := M) e.choose)
    simp only [term, same, toggleSign]
    split <;> simp
  · rw [swapMask, dif_neg e]
    have no : ¬Alone E other s t (T ∪ M) := by
      intro yes
      apply missing
      intro v hv
      obtain ⟨hf, hu⟩ := mem_inter.mp hv
      have visible : Visit (rev E) t (T ∪ M) v := by
        by_contra unseen
        exact e ⟨v, memUnread.mpr ⟨hu, unseen⟩⟩
      have marked := queried (union_subset_union (Subset.refl T) h) yes hf visible
      exact (mem_union.mp marked).resolve_left (fun inT => disjoint_left.mp dis inT hu)
    simp [term, no]

-- Raw source price, for every refinement, from the least isolating set size.
theorem sourceBound (dis : Disjoint T U) (d : ℕ)
    (rank : ∀ D : Finset V, Alone E other s t D → d ≤ 1 + D.card) :
    |∑ M ∈ U.powerset, term E other s t T M| ≤ (2:ℝ)^(1 + T.card + U.card - d) := by
  classical
  by_cases ex : ∃ M ⊆ U, Alone E other s t (T ∪ M)
  · obtain ⟨M, h, a⟩ := ex
    let D := front E other (T ∪ U)
    have f : Alone E other s t D :=
      frontAlone (union_subset_union (Subset.refl T) h) a
    have sub : D ⊆ T ∪ (D ∩ U) := by
      intro v hv
      rcases mem_union.mp (atFront.mp hv).1 with left | right
      · exact mem_union.mpr (.inl left)
      · exact mem_union.mpr (.inr (mem_inter.mpr ⟨hv, right⟩))
    have card := (card_le_card sub).trans (card_union_le T (D ∩ U))
    have m := rank D f
    have exp : U.card - (D ∩ U).card ≤ 1 + T.card + U.card - d := by omega
    refine le_trans (RealJoint.compulsory U (D ∩ U) (term E other s t T) (swapMask E t U T)
      inter_subset_right ?_ ?_ ?_ ?_) (pow_le_pow_right₀ (by norm_num) exp)
    · intro M _
      unfold term
      split <;> simp
    · exact fun _ h => stays h
    · exact fun _ _ => swapTwice
    · exact fun _ h => cancellation dis h
  · have z : ∀ M ∈ U.powerset, term E other s t T M = 0 := by
      intro M h
      have no : ¬Alone E other s t (T ∪ M) := fun a => ex ⟨M, mem_powerset.mp h, a⟩
      simp [term, no]
    rw [sum_eq_zero z, abs_zero]
    positivity

-- Include the full parity discount, with the zero case below the rank.
theorem liftedPrice (dis : Disjoint T U) (d : ℕ)
    (rank : ∀ D : Finset V, Alone E other s t D → d ≤ 1 + D.card) :
    |∑ M ∈ U.powerset, term E other s t T M| / (2:ℝ)^(1 + T.card + U.card)
      ≤ 1 / (2:ℝ)^d := by
  classical
  by_cases h : d ≤ 1 + T.card + U.card
  · have h2 := sourceBound dis d rank
    rw [div_le_div_iff₀ (by positivity) (by positivity), one_mul]
    refine le_trans (mul_le_mul_of_nonneg_right h2 (by positivity)) ?_
    rw [← pow_add, Nat.sub_add_cancel h]
  · have z : ∀ M ∈ U.powerset, term E other s t T M = 0 := by
      intro M hm
      have no : ¬ Alone E other s t (T ∪ M) := by
        intro a
        have lo := rank _ a
        have hi := card_union_le T M
        have sub := card_le_card (mem_powerset.mp hm)
        omega
      simp [term, no]
    rw [sum_eq_zero z, abs_zero, zero_div]
    positivity

#print axioms frontAlone
#print axioms hidden
#print axioms cancellation
#print axioms sourceBound
#print axioms liftedPrice
end PathPrice
