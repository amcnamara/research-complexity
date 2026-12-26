import Mathlib.Data.Fintype.Basic
import Mathlib.Tactic.Push
import Mathlib.Data.Finset.Max

/- A selector on a finite linear order of labels. The beats relation is only
   queried on distinct labels. No assumptions about a fixed tie-breaking order
   among valid answers are needed. -/
namespace TournamentCheck

variable {V : Type} [LinearOrder V] (e : V → V → Prop)

def record (v : V) : Prop := ∀ w, w < v → e v w
def last (v : V) : Prop := record e v ∧ ∀ w, record e w → w ≤ v
def winner (v : V) : Prop := ∀ w, w ≠ v → e v w
def later (v h : V) : Prop := v < h ∧ e h v
def earlier (h k : V) : Prop := k < h ∧ e k h
def first (P : V → Prop) (v : V) : Prop := P v ∧ ∀ w, P w → v ≤ w

inductive Answer (α : Type) where
  | star (v : α)
  | cycle (v h k : α)

open Answer
def flag : Answer V → Prop
  | star v => winner e v
  | cycle v h k => last e v ∧ first (later e v) h ∧ first (earlier e h) k

def valid : Answer V → Prop
  | star v => winner e v
  | cycle v h k => v < h ∧ k < h ∧ v ≠ k ∧ e h v ∧ e v k ∧ e k h

def H (h : V) : Prop := ∃ v, last e v ∧ first (later e v) h
def D (k : V) : Prop := ∃ h, H e h ∧ first (earlier e h) k

variable {e}
theorem last_unique {v w : V} (a : last e v) (b : last e w) : v = w :=
  le_antisymm (b.2 v a.1) (a.2 w b.1)

theorem first_unique {v w : V} {P : V → Prop} (a : first P v) (b : first P w) :
    v = w := le_antisymm (a.2 w b.1) (b.2 v a.1)

variable (orient : ∀ v w, v ≠ w → (e v w ↔ ¬ e w v))
include orient

theorem champ {v : V} (hv : winner e v) : last e v ∧ ∀ h, ¬ later e v h := by
  have no : ∀ h, ¬ later e v h := fun h p =>
    (orient v h p.1.ne).mp (hv h p.1.ne') p.2
  exact ⟨⟨fun w l => hv w l.ne, fun w hw =>
    le_of_not_gt (fun l => no w ⟨l, hw _ l⟩)⟩, no⟩

theorem correct {a : Answer V} (ha : flag e a) : valid e a := by
  cases a with
  | star => exact ha
  | cycle v h k =>
    have ⟨hv, hh, hk⟩ := ha
    have ne : v ≠ k := by
      intro eq
      subst k
      exact (orient v h hh.1.1.ne).mp hk.1.2 hh.1.2
    refine ⟨hh.1.1, hk.1.1, ne, hh.1.2, ?_, hk.1.2⟩
    rcases lt_or_gt_of_ne ne with lt | gt
    · exact (orient v k ne).mpr (fun c => (not_le_of_gt hk.1.1) (hh.2 k ⟨lt,c⟩))
    · exact hv.1 _ gt

theorem unique {a b : Answer V} (ha : flag e a) (hb : flag e b) : a = b := by
  cases a <;> cases b
  · rw [last_unique (champ orient ha).1 (champ orient hb).1]
  · have ⟨h, t, _⟩ := hb
    have := last_unique (champ orient ha).1 h
    subst_vars
    exact ((champ orient ha).2 _ t.1).elim
  · have ⟨h, t, _⟩ := ha
    have := last_unique (champ orient hb).1 h
    subst_vars
    exact ((champ orient hb).2 _ t.1).elim
  · have ⟨i, j, k⟩ := ha
    have ⟨x, y, z⟩ := hb
    cases last_unique i x
    cases first_unique j y
    cases first_unique k z
    rfl

/-- J, H and D are exactly the one-hot fields of the selected answer.
    Both optional fields are all zero for a star. -/
theorem fields {a : Answer V} (ha : flag e a) :
    match a with
    | star v => (∀ w, last e w ↔ w = v) ∧ (∀ h, ¬ H e h) ∧ (∀ k, ¬ D e k)
    | cycle v h k => (∀ w, last e w ↔ w = v) ∧ (∀ w, H e w ↔ w = h) ∧
        (∀ w, D e w ↔ w = k) := by
  cases a with
  | star v =>
    have ⟨lastv, no⟩ := champ orient ha
    have none : ∀ h, ¬ H e h := by
      rintro h ⟨w, hw, hh⟩
      cases last_unique hw lastv
      exact no h hh.1
    exact ⟨fun w => ⟨fun p => last_unique p lastv, fun eq => eq.symm ▸ lastv⟩,
      none, fun _ ⟨h, p, _⟩ => none h p⟩
  | cycle v h k =>
    have ⟨hv, hh, hk⟩ := ha
    have hit : ∀ u, H e u ↔ u = h := by
      intro u
      constructor
      · rintro ⟨w, hw, hu⟩
        cases last_unique hw hv
        exact first_unique hu hh
      · rintro rfl
        exact ⟨_, hv, hh⟩
    refine ⟨fun w => ⟨fun p => last_unique p hv, fun eq => eq.symm ▸ hv⟩, hit, ?_⟩
    intro u
    constructor
    · rintro ⟨t, ht, hu⟩
      rw [(hit t).mp ht] at hu
      exact first_unique hu hk
    · rintro rfl
      exact ⟨_, (hit _).mpr rfl, hk⟩

variable [Fintype V]

omit orient in
theorem first_exists {P : V → Prop} (h : ∃ w, P w) : ∃ v, first P v := by
  classical
  let s := Finset.univ.filter P
  obtain ⟨w, hw⟩ := h
  have hn : s.Nonempty := ⟨w, Finset.mem_filter.mpr ⟨Finset.mem_univ _, hw⟩⟩
  exact ⟨s.min' hn, (Finset.mem_filter.mp (s.min'_mem hn)).2,
    fun v hv => s.min'_le _ (Finset.mem_filter.mpr ⟨Finset.mem_univ _,hv⟩)⟩

theorem select [Nonempty V] : ∃! a : Answer V, flag e a := by
  classical
  let z := Finset.univ.min' (Finset.univ_nonempty (α := V))
  have hz : record e z := fun w hw =>
    ((not_lt_of_ge (Finset.univ.min'_le w (Finset.mem_univ w))) hw).elim
  let s := Finset.univ.filter (record e)
  have hn : s.Nonempty := ⟨z, Finset.mem_filter.mpr ⟨Finset.mem_univ _, hz⟩⟩
  let v := s.max' hn
  have hv : last e v := ⟨(Finset.mem_filter.mp (s.max'_mem hn)).2,
    fun w hw => s.le_max' _ (Finset.mem_filter.mpr ⟨Finset.mem_univ _,hw⟩)⟩
  suffices ∃ a : Answer V, flag e a by
    obtain ⟨a, ha⟩ := this
    exact ⟨a, ha, fun _ hb => unique orient hb ha⟩
  by_cases ex : ∃ h, later e v h
  · obtain ⟨h, hh⟩ := first_exists ex
    have miss : ¬ record e h := fun p => (not_le_of_gt hh.1.1) (hv.2 h p)
    unfold record at miss
    push_neg at miss
    obtain ⟨w, small, loss⟩ := miss
    obtain ⟨k, hk⟩ := first_exists (P := earlier e h)
      ⟨w, small, (orient w h small.ne).mpr loss⟩
    exact ⟨cycle v h k, hv, hh, hk⟩
  · refine ⟨star v, ?_⟩
    change winner e v
    intro w hw
    rcases lt_or_gt_of_ne hw with lt | gt
    · exact hv.1 _ lt
    · exact (orient v w hw.symm).mpr (fun p => ex ⟨w, gt, p⟩)

#print axioms select
#print axioms unique
#print axioms correct
#print axioms fields
end TournamentCheck
