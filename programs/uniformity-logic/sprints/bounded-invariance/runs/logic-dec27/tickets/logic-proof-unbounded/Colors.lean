import Std

namespace Colors

-- Lists of letters are indexed from zero. Position maps are only used
-- inside the respective lengths. Outside that range they may be arbitrary.
variable {A Q B : Type}

def liftable (w v : List A) (N s : Nat) :=
  ∃ (key : Nat → Nat × A) (site : Nat × A → Nat → Nat),
    (∀ i, i < w.length → (key i).1 < s) ∧
    (∀ i, i < w.length → ∀ r, r < N →
      site (key i) r < v.length ∧ v[site (key i) r]? = w[i]?) ∧
    ∀ i j, i < j → j < w.length → ∀ r t, r < t → t < N →
      site (key i) r < site (key j) t

theorem widen {w v : List A} {N s u : Nat} (h : liftable w v N s)
    (le : s ≤ u) : liftable w v N u := by
  obtain ⟨key, site, h, h', h''⟩ := h
  exact ⟨key, site, fun i hi => Nat.lt_of_lt_of_le (h i hi) le, h', h''⟩

theorem cat {u v w z : List A} {N s t : Nat}
    (l : liftable u v N s) (r : liftable w z N t) :
    liftable (u ++ w) (v ++ z) N (s+t) := by
  obtain ⟨k, p, kl, pl, ol⟩ := l
  obtain ⟨j, q, kr, pr, orr⟩ := r
  let key := fun i => if i < u.length then k i else
    (s+(j (i-u.length)).1, (j (i-u.length)).2)
  let site := fun (c : Nat × A) n => if c.1 < s then p c n else
    v.length + q (c.1-s, c.2) n
  have left (i n) (hi : i < u.length) : site (key i) n = p (k i) n := by
    simp [site, key, hi, kl i hi]
  have right (i n) (hi : u.length ≤ i) :
      site (key i) n = v.length + q (j (i-u.length)) n := by
    simp [site, key, Nat.not_lt.mpr hi, Nat.add_sub_cancel_left,
      Nat.not_lt.mpr (Nat.le_add_right s (j (i-u.length)).1)]
  refine ⟨key, site, ?_, ?_, ?_⟩
  · intro i hi
    rw [List.length_append] at hi
    by_cases h : i < u.length
    · simpa [key, h] using Nat.lt_of_lt_of_le (kl i h) (Nat.le_add_right s t)
    · simpa [key, h] using kr (i-u.length) (by omega)
  · intro i hi n hn
    rw [List.length_append] at hi
    rw [List.length_append]
    by_cases h : i < u.length
    · obtain ⟨a, b⟩ := pl i h n hn
      rw [left i n h, List.getElem?_append_left a, List.getElem?_append_left h]
      exact ⟨by omega, b⟩
    · obtain ⟨a, b⟩ := pr (i-u.length) (by omega) n hn
      rw [right i n (by omega), List.getElem?_append_right (by omega),
        List.getElem?_append_right (Nat.le_of_not_gt h), Nat.add_sub_cancel_left]
      exact ⟨by omega, b⟩
  · intro i a ia ha m n mn hn
    rw [List.length_append] at ha
    by_cases h : a < u.length
    · rw [left i m (by omega), left a n h]
      exact ol i a ia h m n mn hn
    · rw [right a n (by omega)]
      by_cases e : i < u.length
      · rw [left i m e]
        have := (pl i e m (by omega)).1
        omega
      · rw [right i m (by omega)]
        exact Nat.add_lt_add_left (orr _ _ (by omega) (by omega) m n mn hn) _

-- The formal version can repeat the whole gap, including repeated
-- letters. Use one chosen site per letter in any given repetition.
def repeatGap (w : List A) : Nat → List A
  | 0 => []
  | n+1 => w ++ repeatGap w n

theorem gapLength (w : List A) (N : Nat) : (repeatGap w N).length = N*w.length := by
  induction N with
  | zero => simp [repeatGap]
  | succ n ih => simp only [repeatGap, List.length_append, ih, Nat.succ_mul, Nat.add_comm]

theorem gapLetter (w : List A) (N r i : Nat) (hr : r < N) (hi : i < w.length) :
    (repeatGap w N)[r*w.length+i]? = w[i]? := by
  induction N generalizing r with
  | zero => omega
  | succ n ih =>
    rw [repeatGap]
    cases r with
    | zero => simpa using (List.getElem?_append_left (l₂ := repeatGap w n) hi)
    | succ r =>
      rw [Nat.succ_mul, List.getElem?_append_right (by omega),
        show r*w.length+w.length+i-w.length = r*w.length+i by omega]
      exact ih _ (by omega)

theorem gap [Inhabited A] (w : List A) (N : Nat) :
    liftable w (repeatGap w N) N 1 := by
  classical
  have select : ∀ a : A, ∃ j, a ∈ w → j < w.length ∧ w[j]? = some a := by
    intro a
    by_cases ha : a ∈ w
    · obtain ⟨j, h⟩ := List.mem_iff_getElem?.mp ha
      obtain ⟨hj, _⟩ := List.getElem?_eq_some_iff.mp h
      exact ⟨j, fun _ => ⟨hj, h⟩⟩
    · exact ⟨0, fun present => (ha present).elim⟩
  let idx := fun a => (select a).choose
  let k := fun i : Nat => (0, (w[i]?).getD default)
  have lookup (i : Nat) (hi : i < w.length) :
      idx (k i).2 < w.length ∧ w[idx (k i).2]? = w[i]? := by
    simp only [k, List.getElem?_eq_getElem hi, Option.getD_some]
    exact (select w[i]).choose_spec (List.getElem_mem hi)
  refine ⟨k, fun c r => r*w.length+idx c.2, fun _ _ => Nat.zero_lt_succ _, ?_, ?_⟩
  · intro i hi r hr
    obtain ⟨a, b⟩ := lookup i hi
    rw [gapLength, gapLetter _ _ _ _ hr a, b]
    have le := Nat.mul_le_mul_right w.length hr
    rw [Nat.succ_mul] at le
    exact ⟨by dsimp only; omega, rfl⟩
  · intro i j ij hj r t rt _
    have hi := (lookup i (by omega)).1
    have le := Nat.mul_le_mul_right w.length rt
    rw [Nat.succ_mul] at le
    dsimp only
    omega

theorem singleton (a : A) (N : Nat) : liftable [a] [a] N 1 := by
  refine ⟨fun _ => (0, a), fun _ _ => 0, fun _ _ => Nat.zero_lt_succ _, ?_, ?_⟩
  · intro i hi _ _
    simp at hi
    simp [hi]
  · intro i j ij hj
    simp at hj
    omega

section Automaton
variable (step : Q → A → Q)

def loops (q : Q) (w : List A) := ∀ a ∈ w, step q a = q

theorem first (q : Q) (w : List A) : loops step q w ∨
    ∃ g a u, w = g ++ a :: u ∧ loops step q g ∧ step q a ≠ q := by
  classical
  induction w with
  | nil => exact .inl (by simp [loops])
  | cons x xs ih =>
    by_cases keep : step q x = q
    · rcases ih with h | ⟨g, a, u, rfl, silent, change⟩
      · refine .inl ?_
        intro a ha
        rcases List.mem_cons.mp ha with rfl | inside
        · exact keep
        · exact h a inside
      · exact .inr ⟨x::g, a, u, rfl, by
          intro b hb
          rcases List.mem_cons.mp hb with rfl | inside
          · exact keep
          · exact silent b inside, change⟩
    · exact .inr ⟨[], x, xs, rfl, by simp [loops], keep⟩

theorem stay {q : Q} {w : List A} (h : loops step q w) : w.foldl step q = q := by
  induction w with
  | nil => rfl
  | cons x xs ih =>
    rw [List.foldl_cons, h x (by simp)]
    exact ih (fun a ha => h a (by simp [ha]))

theorem repeatStay {q : Q} {w : List A} (h : loops step q w) (N : Nat) :
    (repeatGap w N).foldl step q = q := by
  induction N with
  | zero => rfl
  | succ n ih => rw [repeatGap, List.foldl_append, stay step h, ih]

-- Rank is the sum of the remaining prefix lengths in the forbidden-word
-- automaton. The lemma only needs strict descent on a state change.
theorem pump [Inhabited A] (rank : Q → Nat)
    (drop : ∀ q a, step q a ≠ q → rank (step q a) < rank q)
    (N n : Nat) (q : Q) (le : rank q ≤ n) (w : List A) :
    ∃ v : List A, v.foldl step q = w.foldl step q ∧ liftable w v N (2*n+1) := by
  induction n generalizing q w with
  | zero =>
    rcases first step q w with h | ⟨_, a, _, _, _, change⟩
    · exact ⟨repeatGap w N, (repeatStay step h N).trans (stay step h).symm, gap w N⟩
    · have := drop q a change
      omega
  | succ n ih =>
    rcases first step q w with h | ⟨g, a, u, rfl, silent, change⟩
    · exact ⟨repeatGap w N, (repeatStay step h N).trans (stay step h).symm,
        widen (gap w N) (by omega)⟩
    · have := drop q a change
      obtain ⟨v, run, lift⟩ := ih (step q a) (by omega) u
      refine ⟨repeatGap g N ++ a::v, ?_, widen (cat (gap g N) (cat (singleton a N) lift))
        (by omega)⟩
      rw [List.foldl_append, List.foldl_append, repeatStay step silent N, stay step silent,
        List.foldl_cons, List.foldl_cons, run]

end Automaton

section Restrict
-- Pair values outside the word are immaterial. Marks, if present,
-- are components of letters.
def hereditary (H : List A → (Nat → Nat → B) → Prop) :=
  ∀ (w v : List A) (d : Nat → Nat → B) (pos : Nat → Nat), H v d →
    (∀ i, i < w.length → pos i < v.length ∧ v[pos i]? = w[i]?) →
    (∀ i j, i < j → j < w.length → pos i < pos j) →
    H w (fun i j => d (pos i) (pos j))

-- The usual simultaneous Ramsey conclusion on singletons and increasing
-- pairs. Its two color spaces are finite when C and B are finite.
def selection (C B : Type) (m N : Nat) :=
  ∀ (one : Nat → C → B) (two : Nat → Nat → C → C → B × B),
    ∃ (r : Nat → Nat) (u : C → B) (p : C → C → B × B),
      (∀ i, i < m → r i < N ∧ one (r i) = u) ∧
      (∀ i j, i < j → j < m → r i < r j ∧ two (r i) (r j) = p)

def compressed (H : List A → (Nat → Nat → B) → Prop) (w : List A) (C : Type) :=
  ∃ (d : Nat → Nat → B) (color : Nat → C) (T : C → C → Ordering → B),
    H w d ∧ ∀ i j, i < w.length → j < w.length →
      d i j = T (color i) (color j) (compare i j)

theorem thin [Inhabited A] {H : List A → (Nat → Nat → B) → Prop}
    (closed : hereditary H) {w v : List A} {N s : Nat} (positive : 0 < s)
    (choose : selection (Fin s × A) B w.length N)
    (larger : liftable w v N s) (d : Nat → Nat → B) (hv : H v d) :
    compressed H w (Fin s × A) := by
  obtain ⟨key, site, bound, read, ordered⟩ := larger
  let color : Nat → Fin s × A := fun i =>
    if h : (key i).1 < s then (⟨(key i).1, h⟩, (key i).2) else (⟨0, positive⟩, default)
  let loc := fun (c : Fin s × A) n => site (c.1.val, c.2) n
  have atKey (i : Nat) (hi : i < w.length) (n : Nat) :
      loc (color i) n = site (key i) n := by
    simp [loc, color, bound i hi]
  let one := fun n c => d (loc c n) (loc c n)
  let two := fun m n c f => (d (loc c m) (loc f n), d (loc f n) (loc c m))
  obtain ⟨r, u, p, single, pair⟩ := choose one two
  let pos := fun i => loc (color i) (r i)
  have incl (i : Nat) (hi : i < w.length) :
      pos i < v.length ∧ v[pos i]? = w[i]? := by
    unfold pos
    rw [atKey i hi]
    exact read _ hi _ (single i hi).1
  have mono (i j : Nat) (lt : i < j) (hj : j < w.length) : pos i < pos j := by
    unfold pos
    rw [atKey i (by omega), atKey j hj]
    exact ordered i j lt hj _ _ (pair i j lt hj).1 (single j hj).1
  let T := fun c f z => match z with
      | Ordering.lt => (p c f).1
      | Ordering.eq => u c
      | Ordering.gt => (p f c).2
  refine ⟨_, color, T, closed w v d pos hv incl mono, ?_⟩
  intro i j hi hj
  rcases Nat.lt_trichotomy i j with less | eq | more
  · rw [Nat.compare_eq_lt.mpr less]
    exact congrArg (fun a => (a (color i) (color j)).1) (pair i j less hj).2
  · subst j
    rw [Nat.compare_eq_eq.mpr (rfl : i = i)]
    exact congrFun (single i hi).2 (color i)
  · rw [Nat.compare_eq_gt.mpr more]
    exact congrArg (fun a => (a (color j) (color i)).2) (pair j i more hi).2

theorem compress [Inhabited A] (H : List A → (Nat → Nat → B) → Prop)
    (closed : hereditary H) (step : Q → A → Q) (q : Q) (accept : Q → Prop)
    (shadow : ∀ w, (∃ d, H w d) ↔ accept (w.foldl step q))
    (rank : Q → Nat) (drop : ∀ z a, step z a ≠ z → rank (step z a) < rank z)
    (ramsey : ∀ m, ∃ N, selection (Fin (2*rank q+1) × A) B m N)
    (w : List A) (existsRow : ∃ d, H w d) :
    compressed H w (Fin (2*rank q+1) × A) := by
  obtain ⟨N, large⟩ := ramsey w.length
  obtain ⟨v, run, sites⟩ := pump step rank drop N (rank q) q (Nat.le_refl _) w
  have ok := (shadow w).mp existsRow
  rw [← run] at ok
  obtain ⟨d, hd⟩ := (shadow v).mpr ok
  exact thin closed (Nat.zero_lt_succ _) large sites d hd

end Restrict

section Greedy
variable [DecidableEq A]

def advance (a : A) : List A → List A
  | [] => []
  | x::xs => if x = a then xs else x::xs

def delta (ps : List (List A)) (a : A) := ps.map (advance a)

def weight : List (List A) → Nat
  | [] => 0
  | x::xs => x.length + weight xs

theorem subAdvance (a : A) (b w : List A) :
    (advance a b).Sublist w ↔ b.Sublist (a::w) := by
  cases b with
  | nil => simp [advance]
  | cons x xs =>
    by_cases same : x = a
    · subst x
      simp [advance, List.cons_sublist_cons]
    · rw [List.sublist_cons_iff (l' := w)]
      simp [advance, same]

theorem greedy (ps : List (List A)) (w : List A) :
    [] ∉ w.foldl delta ps ↔ ∀ b ∈ ps, ¬b.Sublist w := by
  induction w generalizing ps with
  | nil =>
    simp only [List.foldl_nil, List.sublist_nil]
    exact ⟨fun h b hb eq => h (eq ▸ hb), fun h hb => h [] hb rfl⟩
  | cons a w ih =>
    rw [List.foldl_cons, ih]
    simp [delta, subAdvance]

theorem progress (ps : List (List A)) (a : A) :
    delta ps a = ps ∨ weight (delta ps a) < weight ps := by
  induction ps with
  | nil => exact .inl rfl
  | cons x xs ih =>
    have atHead : advance a x = x ∨ (advance a x).length < x.length := by
      cases x with
      | nil => exact .inl rfl
      | cons y ys =>
        by_cases h : y = a
        · simp [advance, h]
        · simp [advance, h]
    change advance a x :: delta xs a = x :: xs ∨
      weight (advance a x :: delta xs a) < weight (x :: xs)
    rw [weight, weight]
    rcases ih with same | lt
    · rw [same]
      rcases atHead with h | h
      · rw [h]
        exact .inl rfl
      · exact .inr (by omega)
    · right
      rcases atHead with h | h
      · rw [h]
        omega
      · omega
end Greedy

section Basis
theorem positions {w v : List A} (h : w.Sublist v) :
    ∃ pos : Nat → Nat,
      (∀ i, i < w.length → pos i < v.length ∧ v[pos i]? = w[i]?) ∧
      (∀ i j, i < j → j < w.length → pos i < pos j) := by
  induction h with
  | slnil => exact ⟨id, by simp, by simp⟩
  | cons a _ ih =>
    obtain ⟨p, read, order⟩ := ih
    refine ⟨fun i => p i + 1, ?_, ?_⟩
    · intro i hi
      simpa using read i hi
    · intro i j ij hj
      exact Nat.succ_lt_succ (order i j ij hj)
  | cons₂ a _ ih =>
    obtain ⟨p, read, order⟩ := ih
    refine ⟨fun i => if i = 0 then 0 else p (i-1)+1, ?_, ?_⟩
    · rintro (_|i) hi
      · simp
      · simpa using read i (by simpa using hi)
    · rintro (_|i) (_|j) ij hj
      · omega
      · simp
      · omega
      · simpa using order i j (by omega) (by simpa using hj)

def before {X : Type} (pick : List X → X) : Nat → List X
  | 0 => []
  | n+1 => pick (before pick n) :: before pick n

theorem earlier {X : Type} (pick : List X → X) (i j : Nat) (lt : i < j) :
    pick (before pick i) ∈ before pick j := by
  induction j with
  | zero => omega
  | succ j ih =>
    rw [before, List.mem_cons]
    by_cases eq : i = j
    · exact .inl (by rw [eq])
    · exact .inr (ih (by omega))

def wqo (A : Type) := ∀ seq : Nat → List A, ∃ i j, i < j ∧ (seq i).Sublist (seq j)

theorem basis (higman : wqo A) (P : List A → Prop)
    (down : ∀ w v, w.Sublist v → P v → P w) :
    ∃ ps : List (List A), ∀ w, P w ↔ ∀ b ∈ ps, ¬b.Sublist w := by
  classical
  by_cases full : ∃ ps : List (List A), (∀ b ∈ ps, ¬ P b) ∧
      ∀ w, ¬ P w → ∃ b ∈ ps, b.Sublist w
  · obtain ⟨ps, out, find⟩ := full
    refine ⟨ps, fun w => ⟨fun hw b hb sub => out b hb (down b w sub hw), ?_⟩⟩
    intro absent
    apply Classical.byContradiction
    intro bad
    obtain ⟨b, hb, sub⟩ := find w bad
    exact absent b hb sub
  have choose : ∀ ps : List (List A), ∃ w : List A, (∀ b ∈ ps, ¬ P b) →
      ¬ P w ∧ ∀ b ∈ ps, ¬ b.Sublist w := by
    intro ps
    by_cases good : ∀ b ∈ ps, ¬ P b
    · have incomplete : ¬∀ w, ¬ P w → ∃ b ∈ ps, b.Sublist w :=
        fun h => full ⟨ps, good, h⟩
      obtain ⟨w, hw⟩ := Classical.not_forall.mp incomplete
      have out : ¬ P w := fun h => hw (fun hn => (hn h).elim)
      exact ⟨w, fun _ => ⟨out, fun b hb sub => hw (fun _ => ⟨b, hb, sub⟩)⟩⟩
    · exact ⟨[], fun h => (good h).elim⟩
  let pick := fun ps => (choose ps).choose
  have outside (i : Nat) : ∀ b ∈ before pick i, ¬ P b := by
    induction i with
    | zero => simp [before]
    | succ i ih =>
      intro b hb
      rcases List.mem_cons.mp hb with rfl | old
      · exact ((choose _).choose_spec ih).1
      · exact ih b old
  obtain ⟨i, j, less, sub⟩ := higman (fun n => pick (before pick n))
  exact (((choose _).choose_spec (outside j)).2 _ (earlier pick i j less) sub).elim

end Basis

-- Apply this also to the induced closure of the marked families. Use
-- only the words with all marker names when reading off prescribed rows.
theorem rowBound [Inhabited A] [DecidableEq A]
    (higman : wqo A)
    (ramsey : ∀ s m, ∃ N, selection (Fin s × A) B m N)
    (H : List A → (Nat → Nat → B) → Prop) (closed : hereditary H) :
    ∃ s, 0 < s ∧ ∀ w, (∃ d, H w d) → compressed H w (Fin s × A) := by
  let P := fun w => ∃ d, H w d
  have down (w v : List A) (sub : w.Sublist v) (hv : P v) : P w := by
    obtain ⟨d, h⟩ := hv
    obtain ⟨pos, read, mono⟩ := positions sub
    exact ⟨_, closed w v d pos h read mono⟩
  obtain ⟨ps, spec⟩ := basis higman P down
  let s := 2*weight ps+1
  refine ⟨s, Nat.zero_lt_succ _, ?_⟩
  have eq (w : List A) : (∃ d, H w d) ↔ [] ∉ w.foldl delta ps :=
    (spec w).trans (greedy ps w).symm
  exact compress H closed delta ps (fun state => [] ∉ state) eq weight
    (fun z a h => (progress z a).resolve_left h) (ramsey s)

#print axioms basis
#print axioms greedy
#print axioms progress
#print axioms pump
#print axioms thin
#print axioms rowBound

end Colors
