import Std

/- An incidence query at a grid site returns absence or the two neighbors
   on a directed simple path. The missing predecessor denotes the inlet.
   See 'rows' below for the common-output theorem. -/
namespace Neutral

abbrev Site := Nat × Nat
abbrev Area := Site → Prop
abbrev Reply := Option (Option Site × Option Site)
abbrev MapOfPath := Site → Reply

def edge (p q : Site) : Prop :=
  (p.1 = q.1 ∧ (p.2+1 = q.2 ∨ q.2+1 = p.2)) ∨
  (p.2 = q.2 ∧ (p.1+1 = q.1 ∨ q.1+1 = p.1))

def cut (C : Area) (v : Site) : Area := fun i => C i ∧ i ≠ v

inductive Walk (C : Area) : Site → Site → Prop
  | here {x} (hx : C x) : Walk C x x
  | go {x y z} (hx : C x) (e : edge x y) (rest : Walk C y z) : Walk C x z

variable {C D : Area} {x y z : Site}

theorem Walk.ends (h : Walk C x y) : C x ∧ C y := by
  induction h with
  | here hx => exact ⟨hx, hx⟩
  | go hx _ _ ih => exact ⟨hx, ih.2⟩

theorem Walk.mono (h : Walk C x y) (inc : ∀ i, C i → D i) : Walk D x y := by
  induction h with
  | here hx => exact .here (inc _ hx)
  | go hx e _ ih => exact .go (inc _ hx) e ih

theorem Walk.join (h : Walk C x y) (k : Walk C y z) : Walk C x z := by
  induction h with
  | here => exact k
  | go hx e _ ih => exact .go hx e (ih k)

theorem Walk.rev (h : Walk C x y) : Walk C y x := by
  induction h with
  | here hx => exact .here hx
  | go hx e _ ih =>
    apply ih.join
    exact .go ih.ends.2 (by unfold edge at *; omega) (.here hx)

/-- 'Simple' removes the departing site from all subsequent choices. -/
inductive Simple : Area → Site → Site → Prop
  | here {A : Area} {x} (hx : A x) : Simple A x x
  | go {A : Area} {x y z} (hx : A x) (e : edge x y)
      (rest : Simple (cut A x) y z) : Simple A x z

theorem Simple.mono (h : Simple C x y) (inc : ∀ i, C i → D i) : Simple D x y := by
  induction h generalizing D with
  | here hx => exact .here (inc _ hx)
  | go hx e _ ih =>
    exact .go (inc _ hx) e (ih fun i hi => ⟨inc i hi.1, hi.2⟩)

/-- Either the given path avoids v, or its suffix from v suffices. -/
theorem Simple.avoid (h : Simple C x y) (v : Site) :
    Simple (cut C v) x y ∨ Simple C v y := by
  induction h with
  | @here A a ha =>
    by_cases e : a = v
    · subst v; exact .inr (.here ha)
    · exact .inl (.here ⟨ha, e⟩)
  | @go A a b c ha step tail ih =>
    by_cases e : a = v
    · subst v; exact .inr (.go ha step tail)
    rcases ih with rest | suffix
    · exact .inl (.go ⟨ha, e⟩ step
        (rest.mono fun _ hi => ⟨⟨hi.1.1, hi.2⟩, hi.1.2⟩))
    · exact .inr (suffix.mono fun _ hi => hi.1)

theorem Walk.simple (h : Walk C x y) : Simple C x y := by
  induction h with
  | here hx => exact .here hx
  | @go a b c ha step _ ih =>
    rcases ih.avoid a with rest | suffix
    · exact .go ha step rest
    · exact suffix

def write (f : MapOfPath) (v : Site) (p q : Option Site) : MapOfPath :=
  fun i => if i = v then some (p, q) else f i

/-- Finish a path from x with predecessor p, writing the answers in f.
    The start of a complete path uses no predecessor and an empty map. -/
inductive Route : Area → Site → Option Site → MapOfPath → Site → MapOfPath → Prop
  | stop {A : Area} {x p f} (hx : A x) : Route A x p f x (write f x p none)
  | step {A : Area} {x y p f z out} (hx : A x) (e : edge x y)
      (rest : Route (cut A x) y (some x) (write f x p (some y)) z out) :
      Route A x p f z out

variable {p : Option Site} {f out : MapOfPath}

theorem Route.mono (h : Route C x p f z out) (inc : ∀ i, C i → D i) :
    Route D x p f z out := by
  induction h generalizing D with
  | stop hx => exact .stop (inc _ hx)
  | step hx e _ ih => exact .step (inc _ hx) e (ih fun i hi => ⟨inc i hi.1, hi.2⟩)

theorem Route.fixed (h : Route C x p f z out) (q : Site) (hq : ¬C q) :
    out q = f q := by
  induction h with
  | @stop A a _ _ ha =>
    have ne : q ≠ a := fun e => hq (e ▸ ha)
    simp [write, ne]
  | @step A a _ _ _ _ _ ha _ _ ih =>
    have ne : q ≠ a := fun e => hq (e ▸ ha)
    rw [ih (fun h => hq h.1)]
    simp [write, ne]

theorem Simple.realize (h : Simple C x z) (p : Option Site) (f : MapOfPath) :
    ∃ out, Route C x p f z out := by
  induction h generalizing p f with
  | here hx => exact ⟨_, .stop hx⟩
  | @go A a b c ha e _ ih =>
    obtain ⟨o, ho⟩ := ih (some a) (write f a p (some b))
    exact ⟨o, .step ha e ho⟩

/-- Commit to the prefix up to first entry into D. All continuations there
    remain possible and produce the same reply at every site outside D. -/
theorem Simple.enter (h : Simple C x z) (inc : ∀ i, D i → C i) (hz : D z)
    (p : Option Site) (f : MapOfPath) :
    ∃ y prev base, D y ∧ ∀ u o, Route D y prev base u o → Route C x p f u o := by
  induction h generalizing p f with
  | here => exact ⟨_, p, f, hz, fun _ _ h => h.mono inc⟩
  | @go A a b c ha e _ ih =>
    by_cases hit : D a
    · exact ⟨a, p, f, hit, fun _ _ h => h.mono inc⟩
    have sub : ∀ i, D i → cut A a i :=
      fun i hi => ⟨inc i hi, fun eq => hit (eq ▸ hi)⟩
    obtain ⟨y, prev, base, hy, rest⟩ := ih sub hz (some a) (write f a p (some b))
    exact ⟨y, prev, base, hy, fun u o h => .step ha e (rest u o h)⟩

def grid (n : Nat) (p : Site) := p.1 < 2*n ∧ p.2 < n
def free (n : Nat) (qs : List Site) (p : Site) := grid n p ∧ p ∉ qs

/-- Sites joined by unqueried walks to some completely untouched row. -/
def live (n : Nat) (qs : List Site) (p : Site) :=
  ∃ z, z.2 ∉ qs.map Prod.snd ∧ Walk (free n qs) p z

private theorem length_bound {α : Type} [DecidableEq α] {a b : List α} (ha : a.Nodup) (h : a ⊆ b) :
    a.length ≤ b.length := by
  induction a generalizing b with
  | nil => exact Nat.zero_le _
  | cons x xs ih =>
    obtain ⟨hx, ht⟩ := List.nodup_cons.mp ha
    have mem : x ∈ b := h (by simp)
    have tail : xs ⊆ b.erase x := by
      intro q hq
      have ne : q ≠ x := fun e => hx (e ▸ hq)
      exact (List.mem_erase_of_ne ne).mpr (h (List.mem_cons_of_mem _ hq))
    have bound := ih ht tail
    rw [List.length_erase_of_mem mem] at bound
    cases b with
    | nil => contradiction
    | cons => simpa using Nat.succ_le_succ bound

private theorem missing {n : Nat} (q : List Nat) (h : q.length < n) :
    ∃ i, i < n ∧ i ∉ q := by
  apply Classical.byContradiction
  intro none
  have sub : List.range n ⊆ q := by
    intro i hi
    exact Classical.byContradiction (fun hn => none ⟨i, List.mem_range.mp hi, hn⟩)
  have b := length_bound List.nodup_range sub
  rw [List.length_range] at b
  omega

variable {n : Nat} {qs : List Site}

theorem untouched (i j : Nat) (hi : i < 2*n) (hj : j < n)
    (clean : j ∉ qs.map Prod.snd) : live n qs (i, j) :=
  ⟨(i,j), clean, .here ⟨⟨hi, hj⟩, fun h => clean (List.mem_map.mpr ⟨_, h, rfl⟩)⟩⟩

theorem occupied (h : qs.length < n) : ∃ x, live n qs x := by
  obtain ⟨j, hj, clear⟩ := missing (n:=n) (qs.map Prod.snd) (by simpa)
  exact ⟨_, untouched 0 j (by omega) hj clear⟩

private theorem horizontal (i j : Nat) (hi : i < 2*n) (hj : j < n)
    (clean : j ∉ qs.map Prod.snd) : Walk (free n qs) (i,j) (0,j) := by
  have active : free n qs (i,j) :=
    ⟨⟨hi, hj⟩, fun h => clean (List.mem_map.mpr ⟨_, h, rfl⟩)⟩
  induction i with
  | zero => exact .here active
  | succ i ih =>
    have a : free n qs (i,j) :=
      ⟨⟨by omega, hj⟩, fun h => clean (List.mem_map.mpr ⟨_, h, rfl⟩)⟩
    exact Walk.go (y:=(i,j)) active (.inr ⟨rfl, .inr rfl⟩) (ih (by omega) a)

private theorem vertical (i j : Nat) (hi : i < 2*n) (hj : j < n)
    (clean : i ∉ qs.map Prod.fst) : Walk (free n qs) (i,j) (i,0) := by
  have active : free n qs (i,j) :=
    ⟨⟨hi, hj⟩, fun h => clean (List.mem_map.mpr ⟨_, h, rfl⟩)⟩
  induction j with
  | zero => exact .here active
  | succ j ih =>
    have a : free n qs (i,j) :=
      ⟨⟨hi, by omega⟩, fun h => clean (List.mem_map.mpr ⟨_, h, rfl⟩)⟩
    exact Walk.go (y:=(i,j)) active (.inl ⟨rfl, .inr rfl⟩) (ih (by omega) a)

private theorem spine (v : Site) (hv : live n qs v)
    (i : Nat) (hi : i < 2*n) (clean : i ∉ qs.map Prod.fst) :
    Walk (free n qs) v (i,0) := by
  obtain ⟨⟨x,j⟩, emptyRow, path⟩ := hv
  obtain ⟨hx,hj⟩ := path.ends.2.1
  exact ((path.join (horizontal x j hx hj emptyRow)).join
    (horizontal i j hi hj emptyRow).rev).join (vertical i j hi hj clean)

private theorem inside (h : Walk (free n qs) x y) (hy : live n qs y) :
    Walk (live n qs) x y := by
  induction h with
  | here => exact .here hy
  | go hx e rest ih =>
    specialize ih hy
    obtain ⟨u, clear, path⟩ := hy
    exact .go ⟨u, clear, .go hx e (rest.join path)⟩ e ih

theorem connected (small : qs.length < n) (hx : live n qs x) (hy : live n qs y) :
    Walk (live n qs) x y := by
  obtain ⟨i, hi, clear⟩ := missing (n:=n) (qs.map Prod.fst) (by simpa)
  have bound : i < 2*n := by omega
  exact inside ((spine x hx i bound clear).join (spine y hy i bound clear).rev) hy

theorem nested (q v : Site) (h : live n (q :: qs) v) : live n qs v := by
  obtain ⟨u, clear, path⟩ := h
  exact ⟨u, fun a => clear (List.mem_cons_of_mem _ a),
    path.mono fun _ hv => ⟨hv.1, fun a => hv.2 (List.mem_cons_of_mem _ a)⟩⟩

theorem excluded (q : Site) : ¬live n (q :: qs) q := by
  rintro ⟨_, _, path⟩
  exact path.ends.1.2 (by simp)

inductive Tree (B : Type) where
  | leaf (value : B)
  | ask (query : Site) (next : Reply → Tree B)

variable {B : Type}

def run (g : MapOfPath) : Tree B → B
  | .leaf b => b
  | .ask q k => run g (k (g q))

inductive Depth : Nat → Tree B → Prop
  | leaf {d b} : Depth d (.leaf b)
  | ask {d q k} (children : ∀ r, Depth d (k r)) : Depth (d+1) (.ask q k)

/-- There is one output compatible with every terminal in the surviving area.
    In particular, the value type B can be a list of proposed locations. -/
theorem common {d : Nat} {tree : Tree B} (dep : Depth d tree)
    (small : qs.length + d < n) (hx : live n qs x)
    (p : Option Site) (f : MapOfPath) :
    ∃ (seen : List Site) (value : B), seen.length ≤ qs.length + d ∧
      ∀ z, live n seen z → ∃ g, Route (live n qs) x p f z g ∧ run g tree = value := by
  induction dep generalizing qs x p f with
  | @leaf d b =>
    refine ⟨qs, b, by omega, fun z hz => ?_⟩
    obtain ⟨g, hg⟩ := (connected (by omega) hx hz).simple.realize p f
    exact ⟨g, hg, rfl⟩
  | @ask d q k _ ih =>
    have bound : (q :: qs).length + d < n := by simp; omega
    obtain ⟨a, ha⟩ := occupied (qs:=q :: qs) (n:=n) (by omega)
    have step := (connected (by omega) hx (nested q a ha)).simple
    obtain ⟨y, prev, base, hy, extend⟩ := step.enter (nested q) ha p f
    obtain ⟨seen, value, size, complete⟩ := ih (base q) bound hy prev base
    refine ⟨seen, value, by simp at size; omega, fun z hz => ?_⟩
    obtain ⟨g, hg, he⟩ := complete z hz
    refine ⟨g, extend _ _ hg, ?_⟩
    rw [run, hg.fixed q (excluded q)]
    exact he

def start (n : Nat) : Site := (n-1, 0)
def target (n row : Nat) (side : Bool) : Site := (if side then n else n-1, row)

def legal (n : Nat) (p : Site) (g : MapOfPath) : Prop :=
  Route (grid n) (start n) none (fun _ => none) p g

/-- After fewer than n adaptive incidence probes in a 2n by n grid, some
    output remains consistent with both central columns on every row except
    at most d. This includes a query at the path's current endpoint. -/
theorem rows {d : Nat} {tree : Tree B} (dep : Depth d tree) (short : d < n) :
    ∃ (miss : List Nat) (value : B), miss.length ≤ d ∧
      ∀ j, j < n → j ∉ miss → ∀ side : Bool,
        ∃ g, legal n (target n j side) g ∧ run g tree = value := by
  have init : live n [] (start n) := untouched _ _ (by omega) (by omega) (by simp)
  obtain ⟨seen, b, size, finish⟩ := common dep (by simpa) init none (fun _ => none)
  refine ⟨seen.map Prod.snd, b, by simpa using size, ?_⟩
  intro j hj clean side
  have goal : live n seen (target n j side) :=
    untouched _ _ (by split <;> omega) hj clean
  obtain ⟨g, path, value⟩ := finish _ goal
  refine ⟨g, path.mono ?_, value⟩
  rintro i ⟨_, _, reach⟩
  exact reach.ends.1.1

theorem half_lower_bound {d : Nat} {tree : Tree Bool} (dep : Depth d tree)
    (correct : ∀ j, j < n → ∀ side, ∀ g,
      legal n (target n j side) g → run g tree = side) : n ≤ d := by
  by_cases short : d < n
  · obtain ⟨miss, b, size, finish⟩ := rows dep short
    obtain ⟨j, hj, clear⟩ := missing (n:=n) miss (by omega)
    obtain ⟨g, hg, h⟩ := finish j hj clear (!b)
    have bad := h.symm.trans (correct j hj (!b) g hg)
    cases b <;> contradiction
  · omega

/-- Two possible terminal sides for each row. -/
def choices : List Nat → List (Nat × Bool)
  | [] => []
  | j :: rest => (j, false) :: (j, true) :: choices rest

theorem choices_length (l : List Nat) : (choices l).length = 2 * l.length := by
  induction l with
  | nil => rfl
  | cons _ _ ih => simp only [choices, List.length_cons, ih]; omega

theorem in_choices (l : List Nat) (j : Nat) (b : Bool) :
    (j,b) ∈ choices l ↔ j ∈ l := by
  induction l with
  | nil => simp [choices]
  | cons x xs ih => cases b <;> simp_all [choices]

theorem choices_distinct (l : List Nat) (h : l.Nodup) : (choices l).Nodup := by
  induction l with
  | nil => simp [choices]
  | cons j rest ih =>
    obtain ⟨hn, ht⟩ := List.nodup_cons.mp h
    simp [choices, List.nodup_cons, in_choices, hn, ih ht]

theorem total_cap (items : List B) (hits : B → List (Nat × Bool))
    (c : Nat) (cap : ∀ i, (hits i).length ≤ c) :
    (items.flatMap hits).length ≤ c * items.length := by
  induction items with
  | nil => simp
  | cons x xs ih =>
    rw [List.flatMap_cons, List.length_append, List.length_cons, Nat.mul_succ]
    have := cap x
    omega

/-- Each proposed address can cover at most c row-side pairs. The correctness
    premise is required only for legal paths. Empty and duplicate entries are
    allowed, and the list may be selected adaptively. -/
theorem list_bound {d : Nat} {tree : Tree (List B)} (dep : Depth d tree)
    (hits : B → List (Nat × Bool)) (c l : Nat) (cap : ∀ i, (hits i).length ≤ c)
    (ok : ∀ j, j < n → ∀ side g, legal n (target n j side) g →
      (run g tree).length ≤ l ∧ (j,side) ∈ (run g tree).flatMap hits) :
    2*n ≤ 2*d + c*l := by
  by_cases short : d < n
  · obtain ⟨miss, a, size, finish⟩ := rows dep short
    have covered : ∀ j, j < n → j ∉ miss → ∀ b,
        a.length ≤ l ∧ (j,b) ∈ a.flatMap hits := by
      intro j hj hmiss b
      obtain ⟨g, legalPath, value⟩ := finish j hj hmiss b
      rw [← value]
      exact ok j hj b g legalPath
    have sub : choices (List.range n) ⊆ choices miss ++ a.flatMap hits := by
      rintro ⟨j,b⟩ h
      have hj := List.mem_range.mp ((in_choices _ _ _).mp h)
      apply List.mem_append.mpr
      by_cases hm : j ∈ miss
      · exact .inl ((in_choices _ _ _).mpr hm)
      · exact .inr (covered j hj hm b).2
    have bound := length_bound (choices_distinct _ List.nodup_range) sub
    rw [choices_length, List.length_range, List.length_append, choices_length] at bound
    obtain ⟨j, hj, hm⟩ := missing (n:=n) miss (by omega)
    have total := Nat.le_trans (total_cap a hits c cap)
      (Nat.mul_le_mul_left c (covered j hj hm false).1)
    omega
  · omega

#print axioms list_bound
#print axioms rows
#print axioms half_lower_bound

end Neutral
