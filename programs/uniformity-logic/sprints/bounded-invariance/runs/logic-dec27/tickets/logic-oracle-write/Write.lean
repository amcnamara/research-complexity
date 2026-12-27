import Std.Tactic

/-!
The semantic arguments for write.md. Each window records the possible
pairs on one timed piece of a source computation. The machine argument
supplies the rectangle, the bounds on exclusions and the trial trees.
The list and adaptive-tree machinery extends Space.lean in logic-oracle-space
at revision 4e7190926f5841639eacff992f2045ea54719a8f.
-/

namespace WriteOnly

structure Box where
  left : Nat → Prop
  right : Nat → Prop

def diag (r : Box) (a : Nat) := r.left a ∧ r.right a
def single (r : Box) (a : Nat) := diag r a ∧ ∀ z, diag r z → z = a

def rawBit (m : Option Nat) (x y : Nat) : Bool :=
  decide (x ≠ y ∨ m = some x)

def seen (r : Box) (m : Option Nat) (v : Bool) : Prop :=
  ∃ x y, r.left x ∧ r.right y ∧ rawBit m x y = v

def allowed (r : Box) (m : Option Nat) : Prop :=
  ∀ x, m = some x → ¬ single r x

theorem other (r : Box) (m : Option Nat) (a : Nat) (hit : m = some a)
    (ok : allowed r m) (mem : diag r a) : ∃ z, diag r z ∧ z ≠ a := by
  apply Classical.byContradiction
  intro bad
  apply ok a hit
  exact ⟨mem, fun z hz => Classical.byContradiction fun ne => bad ⟨z, hz, ne⟩⟩

/-- A changed yes can use the crossed pair. A changed no needs the
other diagonal. Both choices use the same two timed pieces. -/
theorem transfer (r : Box) (m n : Option Nat) (v : Bool)
    (hm : allowed r m) (hn : allowed r n) (input : seen r m v) : seen r n v := by
  obtain ⟨a, b, ha, hb, rfl⟩ := input
  by_cases eq : a = b
  · subst b
    by_cases old : m = some a
    · obtain ⟨z, hz, alt⟩ := other r m a old hm ⟨ha, hb⟩
      exact ⟨a, z, ha, hz.2, by simp [rawBit, old, Ne.symm alt]⟩
    by_cases new : n = some a
    · obtain ⟨z, hz, alt⟩ := other r n a new hn ⟨ha, hb⟩
      exact ⟨z, z, hz.1, hz.2, by simp [rawBit, new, old, Ne.symm alt]⟩
    exact ⟨a, a, ha, hb, by simp [rawBit, old, new]⟩
  · exact ⟨a, b, ha, hb, by simp [rawBit, eq]⟩

theorem rectangle (r : Box) (m n : Option Nat) (v : Bool)
    (hm : allowed r m) (hn : allowed r n) : seen r m v ↔ seen r n v :=
  ⟨transfer r m n v hm hn, transfer r n m v hn hm⟩

/-- The exception is exact at the level of one record. If the only
matching pair is marked, the record loses its possible negative reply. -/
theorem exactException (r : Box) (a : Nat) :
    (∀ v, seen r none v ↔ seen r (some a) v) ↔ ¬ single r a := by
  constructor
  · intro same one
    have old : seen r none false :=
      ⟨a, a, one.1.1, one.1.2, by simp [rawBit]⟩
    obtain ⟨x,y,hx,hy,bit⟩ := (same false).mp old
    by_cases heq : x = y
    · subst y
      have eq := one.2 x ⟨hx, hy⟩
      simp [rawBit, eq] at bit
    · simp [rawBit, heq] at bit
  · intro safe v
    apply rectangle
    · intro x impossible
      contradiction
    · intro x h
      exact Option.some.inj h ▸ safe

/-- With deterministic writing, a fixed entry can also be treated as
a singleton box. -/
theorem singletonTest (x : Nat) :
    single ⟨(· = x), (· = x)⟩ x := ⟨⟨rfl, rfl⟩, fun _ h => h.1⟩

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

/-- Bit count for a restricted header. Here c is the coefficient, a the
per-cell encoding cost, l the clock width, u the rounded square root. -/
theorem recordBits (a c l u k : Nat) (cpos : 1 ≤ c)
    (root : (3*a+4)*c ≤ u*u) (short : u*l < k) :
    3*a*c*(l*l) + 4*l ≤ (k-1)*(k-1) := by
  have lsq : l ≤ l*l := by
    by_cases h : l = 0
    · simp [h]
    · simpa using Nat.mul_le_mul_left l (show 1 ≤ l by omega)
  have le : l ≤ c*(l*l) :=
    Nat.le_trans lsq (by simpa using Nat.mul_le_mul_right (l*l) cpos)
  have sub : u*l ≤ k-1 := by omega
  calc
    _ ≤ 3*a*c*(l*l) + 4*(c*(l*l)) := Nat.add_le_add_left (Nat.mul_le_mul_left 4 le) _
    _ = (3*a+4)*c*(l*l) := by rw [Nat.add_mul, Nat.add_mul, Nat.mul_assoc 4]
    _ ≤ u*u*(l*l) := Nat.mul_le_mul_right _ root
    _ = (u*l)*(u*l) := by rw [Nat.mul_mul_mul_comm]
    _ ≤ _ := Nat.mul_le_mul sub sub

/-- Integer form of the prehistory bound for deterministic writes. -/
theorem choiceBits (r n b k : Nat) (written : r+2*(k*k) ≤ n)
    (short : b*n ≤ (2*b+1)*((k-1)*(k-1))) :
    b*r ≤ (k-1)*(k-1) := by
  have sub := Nat.sub_le k 1
  have sq := Nat.mul_le_mul sub sub
  have pay := Nat.le_trans (Nat.mul_le_mul_left b written) short
  rw [Nat.mul_add, ← Nat.mul_assoc, Nat.mul_comm b 2,
      Nat.add_mul, Nat.one_mul] at pay
  have le := Nat.mul_le_mul_left (2*b) sq
  omega

def histories (b : Nat) : Nat → Nat
  | 0 => 1
  | r+1 => histories b r + 2^(b*(r+1))

theorem historiesBound (b r : Nat) (branch : 1 ≤ b) :
    histories b r < 2^(b*r+1) := by
  induction r with
  | zero => simp [histories]
  | succ r ih =>
    have h : b*r+1 ≤ b*(r+1) := by rw [Nat.mul_add]; omega
    have lt := Nat.lt_of_lt_of_le ih (Nat.pow_le_pow_right (by decide) h)
    rw [histories, Nat.pow_succ]
    omega

theorem batchWidth (k : Nat) (lo : 16 ≤ k) : 4*k*k+1 ≤ 2^k := by
  induction k with
  | zero => omega
  | succ k ih =>
    by_cases small : k < 16
    · have eq : k = 15 := by omega
      subst k
      decide
    have h := ih (by omega)
    have large := Nat.mul_le_mul_right k (show 12 ≤ 4*k by omega)
    rw [Nat.pow_succ, Nat.mul_succ, Nat.mul_succ, Nat.add_mul]
    omega

structure Ban where
  bad : Nat → Nat → List Nat
  bound : ∀ k i, (bad k i).length ≤ 2^k * 2^((k-1)*(k-1)+1)

def legal (b : Ban) (x : Raw) : Prop :=
  ∀ k i a, x k i = some a → a ∉ b.bad k i

theorem crop (b : Ban) (x : Raw) (m : Nat) (ok : legal b x) :
    legal b (before x m) := by
  intro k i a h
  unfold before at h
  split at h
  · exact ok k i a h
  · contradiction

/-- The guard applies only when the enclosing address is short. -/
structure Window (b : Ban) (len : Nat) where
  stage : Nat
  col : Nat
  box : Box
  guard : len < 2^stage → ∀ x, single box x → x ∈ b.bad stage col

theorem permitted {b : Ban} {len : Nat} (w : Window b len)
    (x : Raw) (ok : legal b x) (short : len < 2^w.stage) :
    allowed w.box (x w.stage w.col) := by
  intro a ha one
  exact ok w.stage w.col a ha (w.guard short a one)

/-- A header can use arbitrary functions of shorter summary answers
and attainable bits on its windows. The key encodes the header. -/
structure Rules where
  ban : Ban
  rule : (len key : Nat) → ((s : Nat) → s < len → Nat → Bool) →
    (Window ban len → Bool → Prop) → Bool

def summary (r : Rules) (x : Raw) (len key : Nat) : Bool :=
  r.rule len key (fun s _hs a => summary r x s a)
    (fun w => seen w.box (x w.stage w.col))
termination_by len

theorem stable (r : Rules) (x y : Raw) (m : Nat)
    (hx : legal r.ban x) (hy : legal r.ban y)
    (past : before x m = before y m) (len key : Nat) (short : len < 2^m) :
    summary r x len key = summary r y len key := by
  rw [summary, summary]
  congr 1
  · funext s hs a
    exact stable r x y m hx hy past s a (Nat.lt_trans hs short)
  · funext w v
    by_cases old : w.stage < m
    · have eq := congrFun past w.stage
      simp only [before, if_pos old] at eq
      rw [eq]
    · have h := Nat.lt_of_lt_of_le short
        (Nat.pow_le_pow_right (n := 2) (by decide) (Nat.le_of_not_lt old))
      exact propext (rectangle _ _ _ v (permitted w x hx h) (permitted w y hy h))
termination_by len

inductive Query where
  | raw (a : Site)
  | summary (len key : Nat)

def paidAt (m : Nat) : Query → Prop
  | .raw _ => True
  | .summary len _ => len < 2^m

def answer (r : Rules) (x : Raw) : Query → Bool
  | .raw a => atSite x a
  | .summary len key => summary r x len key

def live (k : Nat) := if 16 ≤ k then k else 0

theorem live_le (k : Nat) : live k ≤ k := by
  unfold live
  split <;> omega

/-- Concatenate the trials of one program on all eligible unary bounds.
A true leaf reports that some trial returned no within its own budget.
Every direct matching query, including those on timeouts, is recorded. -/
inductive Trial (m : Nat) : Nat → Type where
  | stop {d : Nat} (negative : Bool) : Trial m d
  | ask {d : Nat} (q : Query) (paid : paidAt m q)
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
    (hx : legal r.ban x) (hy : legal r.ban y)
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
      | summary len key =>
        exact stable r x y m hx hy past len key paid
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


abbrev Inspectors := (m : Nat) → Nat → Trial m (2^m * 2^m)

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
    (reservations r h x m).length ≤ 2^(4*m) := by
  have pos : m+1 ≤ 2^m := Nat.lt_two_pow_self
  rw [show 4*m = m+(m+(m+m)) by omega, Nat.pow_add, Nat.pow_add, Nat.pow_add]
  apply Nat.le_trans _ (Nat.mul_le_mul_right _ pos)
  apply flatBound
  intro t ht
  have sub : t ≤ m := by omega
  have power := Nat.pow_le_pow_right (n := 2) (by decide) sub
  have lt : live t ≤ 2^m := Nat.le_trans (live_le t) (by omega)
  apply Nat.le_trans _ (Nat.mul_le_mul_right _ lt)
  apply flatBound
  intro i _
  exact Nat.le_trans (traceLength (h t i) r (before x t)) (Nat.mul_le_mul power power)

def avoid (r : Rules) (h : Inspectors) (x : Raw) (m i : Nat) : List Site :=
  reservations r h x m ++ (r.ban.bad m i).map (fun a => (m,i,a))

theorem avoid_iff (r : Rules) (h : Inspectors) (x : Raw) (m i a : Nat) :
    (m,i,a) ∉ avoid r h x m i ↔
      (m,i,a) ∉ reservations r h x m ∧ a ∉ r.ban.bad m i := by
  simp [avoid]

theorem room (r : Rules) (h : Inspectors) (x : Raw) (m i : Nat) (act : i < live m) :
    (avoid r h x m i).length < 2^(m*m) := by
  have big : 16 ≤ m := by unfold live at act; split at act <;> omega
  have sq := Nat.mul_le_mul_right m (show 6 ≤ m by omega)
  have pred : (m-1)*(m-1)+m+m = m*m+1 := by
    have h1 : m-1+1 = m := by omega
    have e := congrArg (fun t => t*t) h1
    simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one] at e
    omega
  have bound₁ := Nat.le_trans (budget r h x m)
    (Nat.pow_le_pow_right (by decide) (show 4*m ≤ m*m-2 by omega))
  have bound₂ := r.ban.bound m i
  rw [← Nat.pow_add] at bound₂
  have small := Nat.le_trans bound₂ (Nat.pow_le_pow_right (by decide)
    (show m+((m-1)*(m-1)+1) ≤ m*m-2 by omega))
  have eq : 2^(m*m) = 2^(m*m-2)*4 := by
    calc
      _ = 2^(m*m-2+2) := by congr 1; omega
      _ = _ := by rw [Nat.pow_add]
  have pos := Nat.two_pow_pos (m*m-2)
  simp only [avoid, List.length_append, List.length_map]
  rw [eq]
  omega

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
    (List.range (2^(m*m))).find? (fun a => decide ((m,i,a) ∉ avoid r h x m i))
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
    i < live m ∧ a < 2^(m*m) ∧
    (tested r h (construct r h) m i).1 = true ∧
    (m,i,a) ∉ reservations r h (before (construct r h) m) m ∧
    a ∉ r.ban.bad m i := by
  rw [stage, pick] at put
  split at put
  · rename_i cond
    have out := List.find?_some put
    exact ⟨cond.1, List.mem_range.mp (List.mem_of_find?_eq_some put),
      by simpa only [tested, earlier _ (Nat.le_refl m)] using cond.2,
      (avoid_iff r h _ m i a).mp (of_decide_eq_true out)⟩
  · contradiction


theorem compliant (r : Rules) (h : Inspectors) :
    legal r.ban (construct r h) := by
  intro m i a put
  exact (placement r h m i a put).2.2.2.2

theorem placeIf (r : Rules) (h : Inspectors) (m i : Nat) (act : i < live m)
    (neg : (tested r h (construct r h) m i).1 = true) :
    construct r h m i ≠ none := by
  have size := room r h (before (construct r h) m) m i act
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
  · exact crop _ _ _ (compliant r h)
  · exact compliant r h
  · exact earlier _ (Nat.le_refl m)
  · rintro ⟨t,j,a⟩ mem
    by_cases old : t < m
    · simp [atSite, before, old]
    · have ne : construct r h t j ≠ some a := by
        intro put
        exact (placement r h t j a put).2.2.2.1
          (recorded r h _ t m i (by omega) act _ mem)
      simp [atSite, before, old, ne]


/-- A mark is present exactly for an active column whose combined
trial on the final table contains a timely negative. -/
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


/-- In a sound column a timely negative excludes a mark at the same
stage, as every tested bound already covers the matching-pair witness.
All such columns are empty, and every active combined trial fails. -/
theorem separation (r : Rules) (h : Inspectors) :
    ∃ x : Raw, legal r.ban x ∧
      (∀ m i a, x m i = some a → i < live m ∧ a < 2^(m*m)) ∧
      ∀ i, (∀ m, (trace (h m i) r x).1 = true → x m i = none) →
        (∀ m, x m i = none) ∧
        ∀ m, 16 ≤ m → i < m → (trace (h m i) r x).1 = false := by
  refine ⟨construct r h, compliant r h, ?_, ?_⟩
  · intro m i a put
    obtain ⟨act, fit, _⟩ := placement r h m i a put
    exact ⟨act, fit⟩
  · intro i sound
    have empty : ∀ m, construct r h m i = none := by
      intro m
      apply Classical.byContradiction
      intro marked
      exact marked (sound m ((mark_iff r h m i).mp marked).2)
    refine ⟨empty, ?_⟩
    intro m lo lt
    have act : i < live m := by rw [live, if_pos lo]; exact lt
    cases out : (trace (h m i) r (construct r h)).1 with
    | false => rfl
    | true => exact False.elim (((mark_iff r h m i).mpr ⟨act, out⟩) (empty m))

#print axioms rectangle
#print axioms exactException
#print axioms recordBits
#print axioms choiceBits
#print axioms historiesBound
#print axioms batchWidth
#print axioms stable
#print axioms preserve
#print axioms budget
#print axioms room
#print axioms replay
#print axioms mark_iff
#print axioms separation
end WriteOnly
