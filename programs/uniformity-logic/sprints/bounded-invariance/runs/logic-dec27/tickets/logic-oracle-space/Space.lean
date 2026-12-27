import Std.Tactic

/-!
A structural oracle separation. The machine model supplies finite decision
trees for trials cut off after (2^ceilSqrt(m))-1 steps. A summary may be
any function of answers at lengths through its radius, subject to padding.
All list budgets include probes made by other trials at earlier lengths.
-/
namespace SpaceDiagonal

def K : Nat → Nat
  | 0 => 0
  | n+1 => if n+1 ≤ K n * K n then K n else K n + 1

theorem sqrt_spec (n : Nat) :
    n ≤ K n * K n ∧ ∀ a, n ≤ a*a → K n ≤ a := by
  induction n with
  | zero => simp [K]
  | succ n ih =>
    rw [K]
    split
    · exact ⟨by assumption, fun a h => ih.2 a (by omega)⟩
    · refine ⟨?_, fun a h => ?_⟩
      · have := ih.1
        simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]
        omega
      · have le := ih.2 a (by omega)
        have ne : K n ≠ a := by rintro rfl; omega
        omega

theorem mono {n m : Nat} (h : n ≤ m) : K n ≤ K m :=
  (sqrt_spec n).2 _ (Nat.le_trans h (sqrt_spec m).1)

theorem square_lt {i n : Nat} : i < K n ↔ i*i < n := by
  constructor
  · intro h
    apply Nat.lt_of_not_ge
    intro le
    exact Nat.not_lt_of_ge ((sqrt_spec n).2 i le) h
  · intro h
    apply Nat.lt_of_not_ge
    intro le
    exact Nat.not_lt_of_ge (Nat.le_trans (sqrt_spec n).1 (Nat.mul_le_mul le le)) h

def live (m : Nat) := if 37 ≤ m then K m else 0

theorem live_le (m : Nat) : live m ≤ K m := by
  unfold live
  split <;> omega

theorem width {i m : Nat} (act : i < live m) : 4*K m ≤ m-i-2 := by
  unfold live at act
  split at act
  · have lo : 6 < K m := square_lt.mpr (by omega)
    have sq : (K m - 1)*(K m - 1) < m := square_lt.mp (by omega)
    have lower := Nat.mul_le_mul_right (K m - 1) (show 6 ≤ K m - 1 by omega)
    omega
  · omega

abbrev Row := Nat → Option Nat
abbrev Raw := Nat → Row
abbrev Site := Nat × Nat × Nat

def before (x : Raw) (m : Nat) : Raw :=
  fun a => if a < m then x a else fun _ => none

theorem earlier {m n : Nat} (x : Raw) (h : n ≤ m) :
    before (before x m) n = before x n := by
  funext a
  by_cases ha : a < n
  · simp [before, ha, show a < m by omega]
  · simp [before, ha]

def atSite (x : Raw) (q : Site) : Bool :=
  decide (x q.1 q.2.1 = some q.2.2)

/-- Summary id indexes an arbitrary test. Its two guards are checked
when an address is decoded. Invalid addresses can be treated as constants. -/
inductive Query where
  | raw (a : Site)
  | summary (id len radius : Nat) (small : radius < len) (pad : 2^K radius ≤ len)

def size : Query → Nat
  | .raw a => a.1
  | .summary _ len _ _ _ => len

abbrev Rules := Nat → (Query → Bool) → Bool

def answer (rules : Rules) (x : Raw) (q : Query) : Bool :=
  match q with
  | .raw a => atSite x a
  | .summary id _ b _ _ => rules id
      (fun p => if _h : size p ≤ b then answer rules x p else false)
termination_by size q
decreasing_by exact Nat.lt_of_le_of_lt _h (by assumption)

theorem sameBelow (rules : Rules) (x y : Raw) (m : Nat)
    (past : before x m = before y m) (q : Query) (h : size q < m) :
    answer rules x q = answer rules y q := by
  cases q with
  | raw a =>
    have eq := congrFun past a.1
    simp only [size] at h
    simp only [before, if_pos h] at eq
    simp [answer, atSite, eq]
  | summary id len b small pad =>
    rw [answer, answer]
    congr 1
    funext p
    by_cases hp : size p ≤ b
    · simp only [dif_pos hp]
      exact sameBelow rules x y m past p (by simp only [size] at h; omega)
    · simp only [dif_neg hp]
termination_by size q
decreasing_by subst q; exact Nat.lt_of_le_of_lt hp small

theorem summaryStable (rules : Rules) (x y : Raw) (m : Nat)
    (past : before x m = before y m)
    (id len b : Nat) (small : b < len) (pad : 2^K b ≤ len) (h : len < 2^K m) :
    answer rules x (.summary id len b small pad) =
      answer rules y (.summary id len b small pad) := by
  have sm : b < m := by
    apply Nat.lt_of_not_ge
    intro le
    have bad := Nat.pow_le_pow_right (n := 2) (by decide) (mono le)
    omega
  rw [answer, answer]
  congr 1
  funext p
  by_cases hp : size p ≤ b
  · simp only [dif_pos hp]
    exact sameBelow rules x y m past p (by omega)
  · simp only [dif_neg hp]

/-- At stage m, only the prefix of an inspector computation within the
charged time budget is unfolded. A true leaf reports a negative reply.
A timeout, a non-answer, and a positive reply all report false. -/
inductive Trial (m : Nat) : Nat → Type where
  | stop {d : Nat} (negative : Bool) : Trial m d
  | ask {d : Nat} (q : Query) (paid : size q < 2^K m)
      (yes no : Trial m d) : Trial m (d+1)

def note : Query → List Site
  | .raw a => [a]
  | .summary .. => []

def trace {m d : Nat} (t : Trial m d) (r : Rules) (x : Raw) : Bool × List Site :=
  match t with
  | .stop v => (v, [])
  | .ask q _ yes no =>
    let out := if answer r x q then trace yes r x else trace no r x
    (out.1, note q ++ out.2)

theorem traceLength {m d : Nat} (t : Trial m d) (r : Rules) (x : Raw) :
    (trace t r x).2.length ≤ d := by
  induction t with
  | stop => simp [trace]
  | ask q _ _ _ ih1 ih2 =>
    have short : (note q).length ≤ 1 := by cases q <;> simp [note]
    simp only [trace, List.length_append]
    split <;> omega

/-- Agreement on shorter raw rows fixes every accessible summary.
Agreement on the transcript is still required for direct raw calls,
including addresses longer than the current marker length. -/
theorem preserve {m d : Nat} (t : Trial m d) (r : Rules) (x y : Raw)
    (past : before x m = before y m)
    (safe : ∀ a ∈ (trace t r x).2, atSite x a = atSite y a) :
    (trace t r x).1 = (trace t r y).1 := by
  induction t with
  | stop => rfl
  | ask q paid yes no ih1 ih2 =>
    have eq : answer r x q = answer r y q := by
      cases q with
      | raw a =>
        rw [answer, answer]
        exact safe a (by simp [trace, note])
      | summary id len b sm pad =>
        exact summaryStable r x y m past id len b sm pad paid
    simp only [trace, ← eq] at safe ⊢
    split
    · rename_i a
      apply ih1
      intro p hp
      exact safe p (List.mem_append_right _ (by simpa [a] using hp))
    · rename_i a
      apply ih2
      intro p hp
      exact safe p (List.mem_append_right _ (by simpa [a] using hp))

abbrev Inspectors := (m : Nat) → Nat → Trial m (2^K m - 1)

def tested (r : Rules) (h : Inspectors) (x : Raw) (m i : Nat) :=
  trace (h m i) r (before x m)

/-- Recompute the lists from the committed prefix to avoid storing them
in the formal state. The range includes stage m itself. -/
def reservations (r : Rules) (h : Inspectors) (x : Raw) (m : Nat) : List Site :=
  (List.range (m+1)).flatMap fun t =>
    (List.range (live t)).flatMap fun i => (tested r h x t i).2

theorem flatBound (n b : Nat) (f : Nat → List Site)
    (bound : ∀ i, i < n → (f i).length ≤ b) :
    ((List.range n).flatMap f).length ≤ n*b := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [List.range_succ, List.flatMap_append, List.flatMap_singleton,
      List.length_append, Nat.succ_mul]
    exact Nat.add_le_add (ih (fun i hi => bound i (by omega))) (bound n (by omega))

theorem budget (r : Rules) (h : Inspectors) (x : Raw) (m : Nat) :
    (reservations r h x m).length < 2^(4*K m) := by
  let k := K m
  have klt : k < 2^k := Nat.lt_two_pow_self
  have pos := Nat.two_pow_pos k
  have sq : m+1 ≤ 2^k * 2^k :=
    Nat.lt_of_le_of_lt (sqrt_spec m).1
      (Nat.mul_lt_mul_of_lt_of_le klt (Nat.le_of_lt klt) pos)
  have cost : k * 2^k < 2^k * 2^k := Nat.mul_lt_mul_of_pos_right klt pos
  have cap : (reservations r h x m).length ≤ (m+1)*(k * 2^k) := by
    apply flatBound
    intro t ht
    have sub : K t ≤ k := mono (by omega)
    apply Nat.le_trans _ (Nat.mul_le_mul_right (2^k) (Nat.le_trans (live_le t) sub))
    apply flatBound
    intro i _
    apply Nat.le_trans (traceLength (h t i) r (before x t))
    exact Nat.le_trans (Nat.sub_le _ _) (Nat.pow_le_pow_right (by decide) sub)
  apply Nat.lt_of_le_of_lt cap
  rw [show 4*K m = (k+k)+(k+k) by unfold k; omega, Nat.pow_add, Nat.pow_add]
  exact Nat.mul_lt_mul_of_le_of_lt sq cost (Nat.mul_pos pos pos)

/-- A vacant address exists even if all earlier probes concentrated on
this particular length and column. -/
theorem vacant (m i w : Nat) (qs : List Site) (h : qs.length < w) :
    ∃ a, a < w ∧ (m,i,a) ∉ qs := by
  induction w generalizing qs with
  | zero => omega
  | succ w ih =>
    by_cases hit : (m,i,w) ∈ qs
    · have hl := List.length_erase_of_mem hit
      have hp : 0 < qs.length := List.length_pos_of_mem hit
      obtain ⟨a, ha, fresh⟩ := ih (qs.erase (m,i,w)) (by omega)
      have ne : (m,i,a) ≠ (m,i,w) := by simp [show a ≠ w by omega]
      exact ⟨a, by omega, fun mem => fresh ((List.mem_erase_of_ne ne).mpr mem)⟩
    · exact ⟨w, Nat.lt_succ_self _, hit⟩

def pick (r : Rules) (h : Inspectors) (x : Raw) (m i : Nat) : Option Nat :=
  if i < live m ∧ (tested r h x m i).1 = true then
    (List.range (2^(m-i-2))).find? (fun a => decide ((m,i,a) ∉ reservations r h x m))
  else none

def construct (r : Rules) (h : Inspectors) (m : Nat) : Row :=
  pick r h (fun t => if _ht : t < m then construct r h t else fun _ => none) m
termination_by m

theorem stage (r : Rules) (h : Inspectors) (m : Nat) :
    construct r h m = pick r h (before (construct r h) m) m := by
  rw [construct]
  congr 2

theorem placement (r : Rules) (h : Inspectors) (m i a : Nat)
    (put : construct r h m i = some a) :
    i < live m ∧ a < 2^(m-i-2) ∧
    (tested r h (construct r h) m i).1 = true ∧
    (m,i,a) ∉ reservations r h (before (construct r h) m) m := by
  rw [stage, pick] at put
  split at put
  · rename_i cond
    have out := List.find?_some put
    exact ⟨cond.1, List.mem_range.mp (List.mem_of_find?_eq_some put),
      by simpa only [tested, earlier _ (Nat.le_refl m)] using cond.2,
      of_decide_eq_true out⟩
  · contradiction

theorem placeIf (r : Rules) (h : Inspectors) (m i : Nat) (act : i < live m)
    (neg : (tested r h (construct r h) m i).1 = true) :
    construct r h m i ≠ none := by
  have size := Nat.lt_of_lt_of_le (budget r h (before (construct r h) m) m)
    (Nat.pow_le_pow_right (by decide) (width act))
  obtain ⟨a, ha, fresh⟩ := vacant m i _ _ size
  rw [stage, pick, if_pos ⟨act, by simpa only [tested, earlier _ (Nat.le_refl m)] using neg⟩]
  intro empty
  exact (List.find?_eq_none.mp empty) a (List.mem_range.mpr ha)
    (decide_eq_true fresh)

theorem recorded (r : Rules) (h : Inspectors) (x : Raw) (m t i : Nat)
    (le : t ≤ m) (act : i < live t) (a : Site) (mem : a ∈ (tested r h x t i).2) :
    a ∈ reservations r h (before x m) m := by
  apply List.mem_flatMap.mpr
  refine ⟨t, List.mem_range.mpr (by omega), ?_⟩
  apply List.mem_flatMap.mpr
  refine ⟨i, List.mem_range.mpr act, ?_⟩
  simpa only [tested, earlier x le] using mem

theorem replay (r : Rules) (h : Inspectors) (m i : Nat) (act : i < live m) :
    (tested r h (construct r h) m i).1 =
      (trace (h m i) r (construct r h)).1 := by
  apply preserve
  · exact earlier _ (Nat.le_refl m)
  · rintro ⟨t,j,a⟩ mem
    by_cases old : t < m
    · simp [atSite, before, old]
    · have ne : construct r h t j ≠ some a := by
        intro put
        exact (placement r h t j a put).2.2.2
          (recorded r h _ t m i (by omega) act _ mem)
      simp [atSite, before, old, ne]

/-- A column is marked at query length m exactly on a negative reply
within budget at unary bound m+1 of the final, untruncated oracle. -/
theorem mark_iff (r : Rules) (h : Inspectors) (m i : Nat) :
    construct r h m i ≠ none ↔
      i < live m ∧ (trace (h m i) r (construct r h)).1 = true := by
  constructor
  · intro ne
    obtain ⟨a, put⟩ := Option.ne_none_iff_exists.mp ne
    obtain ⟨act, _, neg, _⟩ := placement r h m i a put.symm
    exact ⟨act, (replay r h m i act).symm.trans neg⟩
  · rintro ⟨act, neg⟩
    exact placeIf r h m i act ((replay r h m i act).trans neg)

/-- Inclusive acceptance by the fixed column machine. Legal placements
ensure that every marked address is a valid nonempty payload. -/
def accepts (x : Raw) (i n : Nat) : Prop :=
  ∃ m, m+1 ≤ n ∧ x m i ≠ none

theorem separation (r : Rules) (h : Inspectors) :
    ∃ x : Raw,
      (∀ m i a, x m i = some a → i < live m ∧ i+3 ≤ m ∧ a < 2^(m-i-2)) ∧
      ∀ i, (∀ m, (trace (h m i) r x).1 = true → ¬ accepts x i (m+1)) →
        (∀ n, ¬ accepts x i n) ∧
        ∀ m, 37 ≤ m → i*i < m → (trace (h m i) r x).1 = false := by
  refine ⟨construct r h, ?_, ?_⟩
  · intro m i a put
    obtain ⟨act, fit, _⟩ := placement r h m i a put
    have ki := Nat.lt_of_lt_of_le act (live_le m)
    have big := width act
    exact ⟨act, by omega, fit⟩
  · intro i sound
    have no : ∀ n, ¬ accepts (construct r h) i n := by
      rintro n ⟨m, _, mark⟩
      have neg := ((mark_iff r h m i).mp mark).2
      exact sound m neg ⟨m, Nat.le_refl _, mark⟩
    refine ⟨no, fun m lo lg => ?_⟩
    have act : i < live m := by rw [live, if_pos lo]; exact square_lt.mpr lg
    cases eq : (trace (h m i) r (construct r h)).1 with
    | false => rfl
    | true => exact False.elim (no (m+1)
        ⟨m, Nat.le_refl _, (mark_iff r h m i).mpr ⟨act, eq⟩⟩)

#print axioms sqrt_spec
#print axioms summaryStable
#print axioms preserve
#print axioms budget
#print axioms replay
#print axioms mark_iff
#print axioms separation
end SpaceDiagonal
