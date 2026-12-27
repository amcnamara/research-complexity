import Std.Tactic

/-!
One length has columns j of width 2^(j+1), processed from small to large.
A row contains at most one marked site per column. The trial for column j
is a proposition (a fast "invariant" reply). A certificate of its actual
truth value may depend on the whole current row. It can probe any column.
-/
namespace InspectionDiagonal

abbrev Row := Nat → Option Nat
abbrev Site := Nat × Nat
abbrev Test := Nat → Row → Prop

def blank : Row := fun _ => none

def Agrees (qs : List Site) (r s : Row) : Prop :=
  ∀ q ∈ qs, (r q.1 = some q.2 ↔ s q.1 = some q.2)

def Local (f : Test) : Prop :=
  ∀ j r, ∃ qs : List Site, qs.length ≤ 2^j ∧
    ∀ s, Agrees qs r s → (f j r ↔ f j s)

def Legal (n : Nat) (r : Row) : Prop :=
  (∀ j, n ≤ j → r j = none) ∧ (∀ j a, r j = some a → a < 2^(j+1))

def Coded (n : Nat) (f : Test) (r : Row) : Prop :=
  Legal n r ∧ ∀ j, j < n → (r j ≠ none ↔ f j r)

theorem unused (j w : Nat) (qs : List Site) (h : qs.length < w) :
    ∃ a, a < w ∧ (j, a) ∉ qs := by
  induction w generalizing qs with
  | zero => omega
  | succ w ih =>
    by_cases hit : (j, w) ∈ qs
    · have hl := List.length_erase_of_mem hit
      have hp : 0 < qs.length := List.length_pos_of_mem hit
      obtain ⟨a, ha, fresh⟩ := ih (qs.erase (j, w)) (by omega)
      have ne : (j, a) ≠ (j, w) := by simp [show a ≠ w by omega]
      exact ⟨a, by omega, fun mem => fresh ((List.mem_erase_of_ne ne).mpr mem)⟩
    · exact ⟨w, Nat.lt_succ_self _, hit⟩

/-- The accumulated list certifies each old trial even against future changes.
Its length is strictly smaller than the next trial's probe budget. -/
theorem protect (n : Nat) (f : Test) (h : Local f) :
    ∃ (r : Row) (qs : List Site), Legal n r ∧ qs.length < 2^n ∧
      ∀ s, Agrees qs r s → ∀ j, j < n → (r j ≠ none ↔ f j s) := by
  classical
  induction n with
  | zero =>
    exact ⟨blank, [], ⟨fun _ _ => rfl, by simp [blank]⟩, by simp,
      fun _ _ _ hj => by omega⟩
  | succ n ih =>
    obtain ⟨r, old, ⟨empty, fit⟩, small, stable⟩ := ih
    obtain ⟨new, limit, cert⟩ := h n r
    have size : (old ++ new).length < 2^(n+1) := by
      rw [List.length_append, Nat.pow_succ]
      omega
    obtain ⟨a, ha, fresh⟩ := unused n _ (old ++ new) size
    let r' : Row := fun j => if j = n then (if f n r then some a else none) else r j
    have fixed : Agrees (old ++ new) r r' := by
      rintro ⟨j,b⟩ mem
      by_cases he : j = n
      · subst j
        have diff : a ≠ b := fun eq => fresh (eq.symm ▸ mem)
        simp only [r', empty n (Nat.le_refl n), if_true]
        split <;> simp [diff]
      · simp [r', he]
    refine ⟨r', old ++ new, ⟨?_, ?_⟩, size, ?_⟩
    · intro j hj
      simp [r', show j ≠ n by omega, empty j (by omega)]
    · intro j b hb
      by_cases he : j = n
      · subst j
        by_cases ok : f n r
        · have eq : a = b := by simpa [r', ok] using hb
          exact eq ▸ ha
        · simp [r', ok] at hb
      · exact fit j b (by simpa [r', he] using hb)
    · intro s hs j hj
      have both : Agrees (old ++ new) r s :=
        fun q mem => (fixed q mem).trans (hs q mem)
      by_cases he : j = n
      · subst j
        have same := cert s (fun q mem => both q (List.mem_append_right _ mem))
        rw [← same]
        by_cases ok : f n r <;> simp [r', ok]
      · have keep := stable s (fun q mem => both q (List.mem_append_left _ mem))
        rw [show r' j = r j by simp [r', he]]
        exact keep j (by omega)

theorem oneLength (n : Nat) (f : Test) (h : Local f) :
    ∃ r, Coded n f r := by
  obtain ⟨r, _, leg, _, stable⟩ := protect n f h
  exact ⟨r, leg, stable r (fun _ _ => Iff.rfl)⟩

abbrev Rows := Nat → Row
abbrev Trials := Nat → Rows → Test

/-- At stage t, only earlier stages have been committed. -/
def past (x : Rows) (t : Nat) : Rows := fun u => if u < t then x u else blank

def assemble (pick : Nat → Rows → Row) (t : Nat) : Row :=
  pick t (fun u => if _h : u < t then assemble pick u else blank)
termination_by t

theorem unfoldStage (pick : Nat → Rows → Row) (t : Nat) :
    assemble pick t = pick t (past (assemble pick) t) := by
  rw [assemble]
  congr 1

/-- A single table, shared across all stages and all tests. -/
theorem allLengths (f : Trials) (h : ∀ t p, Local (f t p)) :
    ∃ x : Rows, ∀ t, Coded (t+1) (f t (past x t)) (x t) := by
  let pick : Nat → Rows → Row := fun t p =>
    Classical.choose (oneLength (t+1) _ (h t p))
  refine ⟨assemble pick, fun t => ?_⟩
  have eq := unfoldStage pick t
  rw [eq]
  exact Classical.choose_spec (oneLength (t+1) _ (h t (past (assemble pick) t)))

/-- At size t+4 the column targeting machine i has index t-i. -/
def Invariant (x : Rows) (i t : Nat) : Prop :=
  ∀ u, i ≤ u → u ≤ t → x u (u-i) = none

def QuickYes (x : Rows) (f : Trials) (i t : Nat) : Prop :=
  f t (past x t) (t-i) (x t)

/-- Even one-sided soundness of each quick yes excludes any such reply
on the target slice. In fact the slice has no disagreement at any bound. -/
theorem diagonal (f : Trials) (h : ∀ t p, Local (f t p)) :
    ∃ x : Rows, (∀ t, Legal (t+1) (x t)) ∧
      ∀ i, (∀ t, i ≤ t → QuickYes x f i t → Invariant x i t) →
        ∀ t, i ≤ t → Invariant x i t ∧ ¬ QuickYes x f i t := by
  obtain ⟨x, code⟩ := allLengths f h
  refine ⟨x, fun t => (code t).1, ?_⟩
  intro i sound
  have empty : ∀ t, i ≤ t → x t (t-i) = none := by
    intro t le
    apply Classical.byContradiction
    intro marked
    have quick : QuickYes x f i t := ((code t).2 (t-i) (by omega)).mp marked
    exact marked (sound t le quick t le (Nat.le_refl _))
  intro t le
  refine ⟨fun u iu _ => empty u iu, fun quick => ?_⟩
  exact ((code t).2 (t-i) (by omega)).mpr quick (empty t le)

/- An adaptive trial may read any site and choose its next question from
the reply. The budget bounds the depth, not the number of possible sites. -/
inductive Tree : Nat → Type where
  | stop {b : Nat} : Bool → Tree b
  | ask {b : Nat} : Site → Tree b → Tree b → Tree (b+1)

def readTree {b : Nat} (a : Tree b) (r : Row) : Bool :=
  match a with
  | .stop ans => ans
  | .ask q yes no =>
    if r q.1 = some q.2 then readTree yes r else readTree no r

theorem transcript {b : Nat} (a : Tree b) (r : Row) :
    ∃ qs : List Site, qs.length ≤ b ∧
      ∀ s, Agrees qs r s → readTree a r = readTree a s := by
  induction a with
  | stop ans => exact ⟨[], Nat.zero_le _, fun _ _ => rfl⟩
  | ask q yes no ihYes ihNo =>
    by_cases reply : r q.1 = some q.2
    · obtain ⟨qs, size, cert⟩ := ihYes
      refine ⟨q :: qs, Nat.succ_le_succ size, fun s hs => ?_⟩
      have next := (hs q (by simp)).mp reply
      have same := cert s (fun p mem => hs p (List.mem_cons_of_mem _ mem))
      simp only [readTree, reply, next, if_true, same]
    · obtain ⟨qs, size, cert⟩ := ihNo
      refine ⟨q :: qs, Nat.succ_le_succ size, fun s hs => ?_⟩
      have next : s q.1 ≠ some q.2 := fun h => reply ((hs q (by simp)).mpr h)
      have same := cert s (fun p mem => hs p (List.mem_cons_of_mem _ mem))
      simp only [readTree, if_neg reply, if_neg next, same]

abbrev Family := Nat → Rows → (j : Nat) → Tree (2^j)

def asTrials (trees : Family) : Trials :=
  fun t p j r => readTree (trees t p j) r = true

theorem adaptive (trees : Family) :
    ∃ x : Rows, (∀ t, Legal (t+1) (x t)) ∧
      ∀ i, (∀ t, i ≤ t → QuickYes x (asTrials trees) i t → Invariant x i t) →
        ∀ t, i ≤ t → Invariant x i t ∧ ¬ QuickYes x (asTrials trees) i t := by
  apply diagonal
  intro t p j r
  obtain ⟨qs, size, cert⟩ := transcript (trees t p j) r
  refine ⟨qs, size, fun s hs => ?_⟩
  simp only [asTrials, cert s hs]

#print axioms transcript
#print axioms oneLength
#print axioms allLengths
#print axioms diagonal
#print axioms adaptive
end InspectionDiagonal
