import Std

/- A local path of overlapping two-head windows has a single input word.
   Indices 0 and n+1 are markers. Values of data outside the closed
   window do not participate in the test. -/
namespace TwoHeadWindow

inductive Glyph where
  | start
  | bit (x : Bool)
  | stop

abbrev Tape := Nat → Glyph

def legal (n p : Nat) (g : Glyph) : Prop :=
  if p = 0 then g = .start
  else if p = n + 1 then g = .stop
  else ∃ b, g = .bit b

def blank (n p : Nat) : Glyph :=
  if p = 0 then .start else if p = n + 1 then .stop else .bit false

theorem blankLegal (n p : Nat) : legal n p (blank n p) := by
  unfold legal blank
  split
  · rfl
  · split
    · rfl
    · exact ⟨false, rfl⟩

structure View (Q : Type) where
  state : Q
  i : Nat
  j : Nat
  data : Tape

variable {Q : Type}

def sees (v : View Q) (p : Nat) : Prop :=
  min v.i v.j ≤ p ∧ p ≤ max v.i v.j

def valid (n cap : Nat) (v : View Q) : Prop :=
  max v.i v.j ≤ n + 1 ∧ max v.i v.j ≤ min v.i v.j + cap ∧
  ∀ p, sees v p → legal n p (v.data p)

def progress (v w : View Q) : Prop :=
  v.i ≤ w.i ∧ v.j ≤ w.j ∧ w.i ≤ v.i + 1 ∧ w.j ≤ v.j + 1

def overlap (v w : View Q) : Prop :=
  ∀ p, sees v p → sees w p → v.data p = w.data p

def fits (a : Tape) (v : View Q) : Prop :=
  ∀ p, sees v p → v.data p = a p

-- Nondecreasing head positions imply that an old visit and a later
-- visit cannot be separated by a view in which the position is absent.
theorem interval_property {v : Nat → View Q} {T : Nat}
    (h : ∀ j, j < T → progress (v j) (v (j+1)))
    {r s t p : Nat} (hrs : r ≤ s) (hst : s ≤ t) (ht : t ≤ T)
    (a : sees (v r) p) (b : sees (v t) p) : sees (v s) p := by
  have mono : ∀ i j, i ≤ j → j ≤ T →
      (v i).i ≤ (v j).i ∧ (v i).j ≤ (v j).j := by
    intro i j hij hj
    induction j with
    | zero =>
      have : i = 0 := by omega
      subst i
      exact ⟨(Nat.le_refl _), (Nat.le_refl _)⟩
    | succ j ih =>
      by_cases e : i = j + 1
      · subst i
        exact ⟨(Nat.le_refl _), (Nat.le_refl _)⟩
      · obtain ⟨hi,hj'⟩ := ih (by omega) (by omega)
        obtain ⟨u,w,_⟩ := h j (by omega)
        exact ⟨Nat.le_trans hi u, Nat.le_trans hj' w⟩
  obtain ⟨a₁,a₂⟩ := mono r s hrs (by omega)
  obtain ⟨b₁,b₂⟩ := mono s t hst ht
  unfold sees at *
  omega

theorem oneWord {n cap T : Nat} {v : Nat → View Q}
    (good : ∀ t, t ≤ T → valid n cap (v t))
    (moves : ∀ t, t < T → progress (v t) (v (t+1)))
    (matchUp : ∀ t, t < T → overlap (v t) (v (t+1))) :
    ∃ a : Tape, (∀ p, legal n p (a p)) ∧ ∀ t, t ≤ T → fits a (v t) := by
  induction T with
  | zero =>
    let a : Tape := fun p =>
      if min (v 0).i (v 0).j ≤ p ∧ p ≤ max (v 0).i (v 0).j
      then (v 0).data p else blank n p
    refine ⟨a, ?_, ?_⟩
    · intro p
      unfold a
      split
      · exact (good 0 (Nat.le_refl _)).2.2 p (by assumption)
      · exact blankLegal _ _
    · intro t ht p hp
      have : t = 0 := by omega
      subst t
      exact (if_pos hp).symm
  | succ T ih =>
    obtain ⟨a, ha, old⟩ := ih (fun t ht => good t (by omega))
      (fun t ht => moves t (by omega)) (fun t ht => matchUp t (by omega))
    let b : Tape := fun p =>
      if min (v (T+1)).i (v (T+1)).j ≤ p ∧ p ≤ max (v (T+1)).i (v (T+1)).j
      then (v (T+1)).data p else a p
    refine ⟨b, ?_, ?_⟩
    · intro p
      unfold b
      split
      · exact (good (T+1) (Nat.le_refl _)).2.2 p (by assumption)
      · exact ha _
    · intro t ht p hp
      by_cases last : t = T + 1
      · subst t
        exact (if_pos hp).symm
      have before : t ≤ T := by omega
      unfold b
      split
      · rename_i latest
        have prev : sees (v T) p :=
          interval_property moves before (Nat.le_succ T) (Nat.le_refl _) hp latest
        exact (old t before p hp).trans ((old T (Nat.le_refl _) p prev).symm.trans
          (matchUp T (Nat.lt_succ_self T) p prev latest))
      · exact old t before p hp

-- The user of the lemma supplies the control rule, for instance equality
-- to a deterministic table entry with positions clipped at the endmarker.
abbrev Rule (Q : Type) :=
  Q → Nat → Nat → Glyph → Glyph → Q → Nat → Nat → Prop

def step (d : Rule Q) (a : Tape) (v w : View Q) : Prop :=
  d v.state v.i v.j (a v.i) (a v.j) w.state w.i w.j

theorem path_iff {n cap T : Nat} {v : Nat → View Q} (d : Rule Q)
    (good : ∀ t, t ≤ T → valid n cap (v t))
    (moves : ∀ t, t < T → progress (v t) (v (t+1))) :
    (∀ t, t < T → overlap (v t) (v (t+1)) ∧
      step d (v t).data (v t) (v (t+1))) ↔
    (∃ a : Tape, (∀ p, legal n p (a p)) ∧ (∀ t, t ≤ T → fits a (v t)) ∧
      ∀ t, t < T → step d a (v t) (v (t+1))) := by
  have sameStep (a : Tape) (t : Nat) (f : fits a (v t)) :
      step d (v t).data (v t) (v (t+1)) ↔ step d a (v t) (v (t+1)) := by
    unfold step
    rw [f (v t).i (by unfold sees; omega), f (v t).j (by unfold sees; omega)]
  constructor
  · intro h
    obtain ⟨a, ha, f⟩ := oneWord good moves (fun t ht => (h t ht).1)
    exact ⟨a, ha, f, fun t ht => (sameStep a t (f t (by omega))).mp (h t ht).2⟩
  · rintro ⟨a, _, f, h⟩ t ht
    exact ⟨fun p u w => (f t (by omega) p u).trans (f (t+1) ht p w).symm,
      (sameStep a t (f t (by omega))).mpr (h t ht)⟩

#print axioms interval_property
#print axioms oneWord
#print axioms path_iff

end TwoHeadWindow
