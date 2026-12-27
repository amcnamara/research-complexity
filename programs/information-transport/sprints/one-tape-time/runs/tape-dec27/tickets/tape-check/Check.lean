import Std

/- Fixed header stripped. A row is a predicate on all suffix lists, hence
   gives false on any suffix of the wrong length. Cuts count data bits. -/
namespace Alternating

abbrev Word := List Bool

def blocks : Nat → Word → Word
  | 0, _ => []
  | k+1, x => x ++ blocks k x.reverse

theorem size (k : Nat) (x : Word) : (blocks k x).length = k * x.length := by
  induction k generalizing x with
  | zero => simp [blocks]
  | succ k ih => simp [blocks, ih, Nat.succ_mul, Nat.add_comm]

def row (m k j : Nat) (p s : Word) : Prop :=
  p.length = j ∧ ∃ x : Word, x.length = m ∧ p ++ s = blocks k x

theorem split {m k j : Nat} {x : Word} (hx : x.length = m) (hj : j ≤ k*m) :
    row m k j ((blocks k x).take j) ((blocks k x).drop j) :=
  ⟨by simp [size, hx, Nat.min_eq_left hj], x, hx, List.take_append_drop _ _⟩

theorem front_block {m k j : Nat} (hk : 0 < k) (hj : m ≤ j) {x : Word} (hx : x.length = m) :
    ((blocks k x).take j).take m = x := by
  cases k with
  | zero => omega
  | succ t => rw [List.take_take, Nat.min_eq_left hj, blocks, List.take_left' hx]

-- Peel one full block from the left on each side of an equality of final blocks.
theorem final_inj (t : Nat) {m : Nat} {x y : Word} (hx : x.length = m) (hy : y.length = m)
    (eq : (blocks (t+1) x).drop (t*m) = (blocks (t+1) y).drop (t*m)) : x = y := by
  induction t generalizing x y with
  | zero => simpa [blocks] using eq
  | succ t ih =>
    conv at eq => lhs; rw [blocks]
    conv at eq => rhs; rw [blocks]
    rw [Nat.succ_mul, Nat.add_comm,
        ← List.drop_drop, ← List.drop_drop (l := y ++ _),
        List.drop_left' hx, List.drop_left' hy] at eq
    exact List.reverse_inj.mp (ih (by simpa using hx) (by simpa using hy) eq)

theorem tail_inj {m k j : Nat} (hk : 0 < k) (hj : j ≤ (k-1)*m)
    {x y : Word} (hx : x.length = m) (hy : y.length = m)
    (eq : (blocks k x).drop j = (blocks k y).drop j) : x = y := by
  have h := congrArg (List.drop ((k-1)*m - j)) eq
  rw [List.drop_drop, List.drop_drop, Nat.add_sub_of_le hj] at h
  apply final_inj (k-1) hx hy
  rwa [Nat.sub_add_cancel hk]

theorem identity {m k j : Nat} (hk : 3 ≤ k) (lo : m ≤ j) (hi : j ≤ (k-1)*m)
    {x y : Word} (hx : x.length = m) (hy : y.length = m) :
    row m k j ((blocks k x).take j) ((blocks k y).drop j) ↔ x = y := by
  have hj : j ≤ k*m := Nat.le_trans hi (Nat.mul_le_mul_right m (Nat.sub_le _ _))
  constructor
  · rintro ⟨hp, z, hz, hz'⟩
    have parts := List.append_inj (hz'.trans (List.take_append_drop j (blocks k z)).symm)
      (hp.trans (by simp [size, hz, Nat.min_eq_left hj]))
    have front := congrArg (List.take m) parts.1
    rw [front_block (by omega) lo hx, front_block (by omega) lo hz] at front
    exact front.trans (tail_inj (by omega) hi hy hz parts.2).symm
  · rintro rfl
    exact split hx hj

def bits : Nat → List Word
  | 0 => [[]]
  | m+1 => (bits m).map (false :: ·) ++ (bits m).map (true :: ·)

theorem count_bits (m : Nat) : (bits m).length = 2^m := by
  induction m with
  | zero => rfl
  | succ m ih => simp [bits, ih, Nat.pow_succ, Nat.mul_two]

theorem mem_bits {m : Nat} {x : Word} : x ∈ bits m ↔ x.length = m := by
  induction m generalizing x with
  | zero => simp [bits]
  | succ m ih =>
    cases x with
    | nil => simp [bits]
    | cons b xs => cases b <;> simp [bits, ih]

theorem distinct (m : Nat) : (bits m).Nodup := by
  induction m with
  | zero => simp [bits]
  | succ m ih =>
    unfold List.Nodup at *
    rw [bits, List.pairwise_append, List.pairwise_map, List.pairwise_map]
    refine ⟨?_, ?_, ?_⟩
    · exact ih.imp fun h e => h (List.cons.inj e).2
    · exact ih.imp fun h e => h (List.cons.inj e).2
    · intro a ha b hb
      obtain ⟨x, _, rfl⟩ := List.mem_map.mp ha
      obtain ⟨y, _, rfl⟩ := List.mem_map.mp hb
      simp

def rows (m k j : Nat) := (bits m).map fun x => row m k j ((blocks k x).take j)

theorem exact_rows {m k j : Nat} (hk : 3 ≤ k) (lo : m ≤ j) (hi : j ≤ (k-1)*m) :
    (rows m k j).length = 2^m ∧ (rows m k j).Nodup ∧
    ∀ f, f ∈ rows m k j ↔ (∃ p, f = row m k j p) ∧ (∃ s, f s) := by
  refine ⟨by simp [rows, count_bits], ?_, ?_⟩
  · apply List.pairwise_map.mpr
    apply List.Pairwise.imp_of_mem _ (distinct m)
    intro x y hx hy hne heq
    have lx := mem_bits.mp hx
    have ly := mem_bits.mp hy
    have hit := (identity hk lo hi ly ly).mpr rfl
    rw [← heq] at hit
    exact hne ((identity hk lo hi lx ly).mp hit)
  · intro f
    rw [rows, List.mem_map]
    constructor
    · rintro ⟨x, hx, rfl⟩
      have lx := mem_bits.mp hx
      exact ⟨⟨_, rfl⟩, _, (identity hk lo hi lx lx).mpr rfl⟩
    · rintro ⟨⟨p, rfl⟩, s, hp, x, hx, eq⟩
      exact ⟨x, mem_bits.mpr hx, by rw [← eq, List.take_left' hp]⟩

#print axioms identity
#print axioms exact_rows
end Alternating

namespace Alternating

/- Oriented description of the single nonblank interval. In a sweep, todo
   starts at the head and runs in the sweep direction. Seen is nearest first
   behind the head. The empty todo case scans an exterior blank. On a turn
   we move one cell inward and now face the other way. Input [] is EOF. -/
inductive Phase where
  | load | second | odd | even
  deriving DecidableEq

def turn : Phase → Phase
  | .load => .second
  | .second | .even => .odd
  | .odd => .even

inductive Config where
  | init | first | header (seen : Word)
  | sweep (q : Phase) (todo seen : Word)
  | bad

inductive Action where
  | halt (answer : Bool)
  | go (c : Config) (remaining : Word)

open Config Action

def step : Config → Word → Action
  | init, w => go first w
  | first, true :: w => go (header [false]) w
  | first, false :: w => go bad w
  | header a, true :: w => go (header (false :: a)) w
  | header a, false :: w => go (sweep .load a []) w
  | sweep q [] _, [] => halt (decide (q = .odd ∨ q = .even))
  | sweep q [] a, b :: w => go (sweep (turn q) a []) (b :: w)
  | sweep q (x :: xs) a, b :: w =>
      if q = .load ∨ x = b then go (sweep q xs (b :: a)) w else go bad w
  | bad, _ :: w => go bad w
  | _, [] => halt false

def run : Nat → Config → Word → Option Bool
  | 0, _, _ => none
  | t+1, c, w => match step c w with
    | halt b => some b
    | go d v => run t d v

-- Specifications below do not participate in step.
def language (w : Word) : Prop :=
  ∃ (m k : Nat) (x : Word), 1 ≤ m ∧ 3 ≤ k ∧ x.length = m ∧
    w = List.replicate m true ++ (false :: blocks k x)

def waiting (m : Nat) (w : Word) : Prop :=
  ∃ (r k : Nat) (x : Word), 3 ≤ k ∧ x.length = m+r ∧
    w = List.replicate r true ++ (false :: blocks k x)

def need : Phase → Nat
  | .load => 2
  | .second => 1
  | .odd | .even => 0

-- u is the remainder of this block, k counts blocks strictly after it.
def responds (q : Phase) (todo seen w : Word) : Prop :=
  ∃ (u : Word) (k : Nat), u.length = todo.length ∧ (q = .load ∨ todo = u) ∧
    need q ≤ k ∧ w = u ++ blocks k (u.reverse ++ seen)

def good : Config → Word → Prop
  | init | first => language
  | header a => waiting a.length
  | sweep q xs a => responds q xs a
  | bad => fun _ => False

theorem begin_header (b : Bool) (w : Word) :
    language (b :: w) ↔ b = true ∧ waiting 1 w := by
  constructor
  · rintro ⟨_|r, k, x, hm, hk, hx, he⟩
    · omega
    · simp only [List.replicate_succ, List.cons_append, List.cons.injEq] at he
      exact ⟨he.1, r, k, x, hk, by omega, he.2⟩
  · rintro ⟨rfl, r, k, x, hk, hx, he⟩
    exact ⟨r+1, k, x, by omega, hk, by omega, by simp [List.replicate_succ, he]⟩

theorem header_more (m : Nat) (w : Word) : waiting m (true :: w) ↔ waiting (m+1) w := by
  constructor
  · rintro ⟨_|r, k, x, hk, hx, he⟩
    · simp at he
    · exact ⟨r, k, x, hk, by omega, by simpa [List.replicate_succ] using he⟩
  · rintro ⟨r, k, x, hk, hx, he⟩
    exact ⟨r+1, k, x, hk, by omega, by simp [List.replicate_succ, he]⟩

theorem delimiter (a w : Word) :
    waiting a.length (false :: w) ↔ responds .load a [] w := by
  constructor
  · rintro ⟨_|r, _|k, x, hk, hx, he⟩
    · omega
    · exact ⟨x, k, hx, .inl rfl, by simp [need]; omega, by simpa [blocks] using he⟩
    · omega
    · simp [List.replicate_succ] at he
  · rintro ⟨x, k, hx, _, hk, he⟩
    exact ⟨0, k+1, x, by simp [need] at hk; omega, hx, by simpa [blocks] using he⟩

theorem advance (q : Phase) (x b : Bool) (xs a w : Word) :
    responds q (x :: xs) a (b :: w) ↔
    (q = .load ∨ x = b) ∧ responds q xs (b :: a) w := by
  constructor
  · rintro ⟨_|⟨y, ys⟩, k, hl, hq, hn, hw⟩
    · simp at hl
    · simp only [List.cons_append, List.cons.injEq, List.reverse_cons, List.append_assoc,
        List.singleton_append, List.nil_append] at hw
      obtain ⟨rfl, hw⟩ := hw
      simp only [List.cons.injEq] at hq
      exact ⟨hq.imp_right And.left, ys, k, by simpa using hl, hq.imp_right And.right, hn, hw⟩
  · rintro ⟨h, ys, k, hl, hq, hn, hw⟩
    refine ⟨b :: ys, k, by simp [hl], ?_, hn, by simp [hw]⟩
    by_cases hload : q = .load
    · exact .inl hload
    · exact .inr (by rw [h.resolve_left hload, hq.resolve_left hload])

theorem outside (q : Phase) (a w : Word) :
    responds q [] a w ↔ ∃ k, need q ≤ k ∧ w = blocks k a := by
  constructor
  · rintro ⟨u, k, hu, _, hn, hw⟩
    simp at hu
    exact ⟨k, hn, by simpa [hu] using hw⟩
  · rintro ⟨k, hn, hw⟩
    exact ⟨[], k, rfl, .inr rfl, hn, by simpa using hw⟩

theorem bounce (q : Phase) (a : Word) (b : Bool) (w : Word) :
    responds q [] a (b :: w) ↔ responds (turn q) a [] (b :: w) := by
  have shift (k : Nat) : need q ≤ k+1 ↔ need (turn q) ≤ k := by
    cases q <;> simp [need, turn]
  rw [outside]
  constructor
  · rintro ⟨_|k, hn, hw⟩
    · simp [blocks] at hw
    · exact ⟨a, k, rfl, .inr rfl, (shift k).mp hn, by simpa [blocks] using hw⟩
  · rintro ⟨u, k, _, hq, hn, hw⟩
    have he := hq.resolve_left (by cases q <;> simp [turn])
    subst u
    exact ⟨k+1, (shift k).mpr hn, by simpa [blocks] using hw⟩

theorem end_block (q : Phase) {a : Word} (ha : a ≠ []) :
    responds q [] a [] ↔ q = .odd ∨ q = .even := by
  rw [outside]
  constructor
  · rintro ⟨_|k, hn, hw⟩
    · cases q <;> simp_all [need]
    · simp [blocks, ha] at hw
  · rintro (rfl|rfl) <;> exact ⟨0, Nat.zero_le _, rfl⟩

def valid : Config → Prop
  | header a => a ≠ []
  | sweep _ xs a => xs ≠ [] ∨ a ≠ []
  | _ => True

def pause : Config → Nat
  | init | sweep _ [] _ => 1
  | _ => 0

def cost (c : Config) (w : Word) := 2 * w.length + 1 + pause c

def consistent (c : Config) (w : Word) : Action → Prop
  | halt b => (b = true ↔ good c w)
  | go d v => valid d ∧ cost d v < cost c w ∧ (good d v ↔ good c w)

theorem local_check (c : Config) (w : Word) (hc : valid c) : consistent c w (step c w) := by
  cases c with
  | init => simp [step, consistent, valid, cost, pause, good]
  | bad => cases w <;> simp [step, consistent, valid, cost, pause, good] <;> omega
  | first =>
    cases w with
    | nil => simp [step, consistent, good, language]
    | cons b w =>
      cases b <;> simp [step, consistent, valid, cost, pause, good, begin_header] <;> omega
  | header a =>
    cases w with
    | nil => simp [step, consistent, good, waiting]
    | cons b w =>
      cases b with
      | true => simp [step, consistent, valid, cost, pause, good, header_more] <;> omega
      | false =>
        cases a with
        | nil => simp [valid] at hc
        | cons x xs =>
          simp only [step, consistent, good, delimiter]
          simp [valid, cost, pause] <;> omega
  | sweep q xs a =>
    cases xs with
    | nil =>
      cases a with
      | nil => simp [valid] at hc
      | cons x xs =>
        cases w with
        | nil => simp [step, consistent, good, end_block q (a := x :: xs) (by simp)]
        | cons b w => simp [step, consistent, valid, cost, pause, good, bounce]
    | cons x xs =>
      cases w with
      | nil =>
        simp [step, consistent, good, responds]
        rintro u hu _ k _ rfl
        simp at hu
      | cons b w =>
        by_cases he : q = .load ∨ x = b
        · cases xs <;> simp [step, consistent, valid, cost, pause, good, advance, he] <;> omega
        · simp [step, consistent, valid, cost, pause, good, advance, he] <;> omega

theorem decides (t : Nat) (c : Config) (w : Word) (hc : valid c) (ht : cost c w ≤ t) :
    ∃ b, run t c w = some b ∧ (b = true ↔ good c w) := by
  induction t generalizing c w with
  | zero => unfold cost at ht; omega
  | succ t ih =>
    have hs := local_check c w hc
    rw [run]
    cases he : step c w with
    | halt b =>
      rw [he] at hs
      exact ⟨b, rfl, hs⟩
    | go d v =>
      rw [he, consistent] at hs
      obtain ⟨hd, lt, heq⟩ := hs
      obtain ⟨b, hr, hb⟩ := ih d v hd (by omega)
      exact ⟨b, hr, hb.trans heq⟩

theorem total (w : Word) :
    ∃ b, run (2*w.length+2) init w = some b ∧ (b = true ↔ language w) :=
  decides _ init w trivial (Nat.le_refl _)

#print axioms total
end Alternating

namespace Alternating

theorem parse {m r : Nat} {u v : Word}
    (h : List.replicate m true ++ (false :: u) = List.replicate r true ++ (false :: v)) :
    m = r ∧ u = v := by
  induction m generalizing r with
  | zero => cases r <;> simp_all [List.replicate_succ]
  | succ m ih =>
    cases r with
    | zero => simp [List.replicate_succ] at h
    | succ r =>
      simp only [List.replicate_succ, List.cons_append, List.cons.injEq] at h
      exact ⟨congrArg Nat.succ (ih h.2).1, (ih h.2).2⟩

-- The row relation really is membership in the union restricted to this slice.
theorem slice {m k j : Nat} (hm : 1 ≤ m) (hk : 3 ≤ k) (p s : Word) :
    row m k j p s ↔ p.length = j ∧ p.length + s.length = k*m ∧
      language (List.replicate m true ++ (false :: (p ++ s))) := by
  constructor
  · rintro ⟨hp, x, hx, eq⟩
    exact ⟨hp, by rw [← List.length_append, eq, size, hx], m, k, x, hm, hk, hx, by rw [eq]⟩
  · rintro ⟨hp, hl, r, t, x, _, _, hx, he⟩
    obtain ⟨rfl, eq⟩ := parse he
    rw [← List.length_append, eq, size, hx] at hl
    have ht := Nat.mul_right_cancel hm hl
    exact ⟨hp, x, hx, by rwa [← ht]⟩

/- A literal local transition function. The two rays are the cells of ONE
   work tape strictly to either side of its head, nearest first. No ray or
   input tail is an argument to delta. Right and advance are Boolean flags. -/
abbrev Cell := Option Bool
abbrev Ray := Nat → Cell

structure Tape where
  left : Ray
  here : Cell
  right : Ray

def push (x : Cell) (s : Ray) : Ray
  | 0 => x
  | n+1 => s n

def move (t : Tape) (write : Cell) (right : Bool) : Tape :=
  if right then ⟨push write t.left, t.right 0, fun n => t.right (n+1)⟩
  else ⟨fun n => t.left (n+1), t.left 0, push write t.right⟩

def blank : Tape := ⟨fun _ => none, none, fun _ => none⟩

inductive Control where
  | start | lead | fill | read (q : Phase) | reject

inductive Rule where
  | stop (answer : Bool)
  | tick (state : Control) (write : Cell) (right advance : Bool)

def rightward : Phase → Bool
  | .load | .odd => false
  | .second | .even => true

def delta : Control → Cell → Cell → Rule
  | .start, _, c => .tick .lead c true false
  | .read q, none, none => .stop (decide (q = .odd ∨ q = .even))
  | _, none, _ => .stop false
  | .lead, some true, _ | .fill, some true, _ => .tick .fill (some false) true true
  | .fill, some false, c => .tick (.read .load) c false true
  | .read q, some _, none => .tick (.read (turn q)) none (!(rightward q)) false
  | .read q, some b, some x =>
    if q = .load ∨ x = b then .tick (.read q) (some b) (rightward q) true
    else .tick .reject (some x) true true
  | _, some _, c => .tick .reject c true true

def execute : Nat → Control → Tape → Word → Option Bool
  | 0, _, _, _ => none
  | n+1, q, t, w => match delta q w.head? t.here with
    | .stop b => some b
    | .tick h v r a => execute n h (move t v r) (if a then w.tail else w)

def ray : Word → Ray
  | [] => fun _ => none
  | b :: xs => push (some b) (ray xs)

def facing (r : Bool) (xs a : Word) : Tape :=
  if r then ⟨ray a, xs.head?, ray xs.tail⟩ else ⟨ray xs.tail, xs.head?, ray a⟩

def control : Config → Control
  | .init => .start
  | .first => .lead
  | .header _ => .fill
  | .sweep q _ _ => .read q
  | .bad => .reject

def tracks : Config → Tape → Prop
  | .init | .first => fun t => t = blank
  | .header a => fun t => t = facing true [] a
  | .sweep q xs a => fun t => t = facing (rightward q) xs a
  | .bad => fun _ => True

theorem push_blank : push none (ray []) = ray [] := by
  funext n; cases n <;> rfl

theorem front (r : Bool) (xs a : Word) : (facing r xs a).here = xs.head? := by
  cases r <;> rfl

theorem along (r x b : Bool) (xs a : Word) :
    move (facing r (x :: xs) a) (some b) r = facing r xs (b :: a) := by
  cases r <;> cases xs <;> rfl

theorem back (r : Bool) (a : Word) :
    move (facing r [] a) none (!r) = facing (!r) a [] := by
  cases r <;> cases a <;> simp [move, facing, push_blank] <;> exact ⟨rfl, rfl⟩

theorem turned (q : Phase) : rightward (turn q) = !rightward q := by
  cases q <;> rfl

def aligned (t : Tape) (w : Word) : Action → Rule → Prop
  | .halt b, .stop b' => b = b'
  | .go c v, .tick h x r a =>
    control c = h ∧ tracks c (move t x r) ∧ v = (if a then w.tail else w)
  | .go _ _, .stop _ | .halt _, .tick .. => False

theorem one_step (c : Config) (t : Tape) (w : Word) (ht : tracks c t) :
    aligned t w (step c w) (delta (control c) w.head? t.here) := by
  cases c with
  | init =>
    change t = blank at ht
    subst t
    cases w <;> exact ⟨rfl, back false [], rfl⟩
  | first =>
    change t = blank at ht
    subst t
    cases w with
    | nil => rfl
    | cons b w => cases b <;> exact ⟨rfl, by trivial, rfl⟩
  | header a =>
    change t = facing true [] a at ht
    subst t
    cases w with
    | nil => rfl
    | cons b w =>
      cases b
      · exact ⟨rfl, back true a, rfl⟩
      · exact ⟨rfl, rfl, rfl⟩
  | sweep q xs a =>
    change t = facing (rightward q) xs a at ht
    subst t
    rw [front]
    cases xs with
    | nil =>
      cases w with
      | nil => rfl
      | cons b w =>
        refine ⟨rfl, ?_, rfl⟩
        simp only [tracks, turned, back]
    | cons x xs =>
      cases w with
      | nil => rfl
      | cons b w =>
        by_cases he : q = .load ∨ x = b
        · simp [step, control, delta, he, aligned, tracks, along]
        · simp [step, control, delta, he, aligned, tracks]
  | bad =>
    cases w with
    | nil => rfl
    | cons b w => exact ⟨rfl, trivial, rfl⟩

theorem simulation (n : Nat) (c : Config) (t : Tape) (w : Word) (ht : tracks c t) :
    execute n (control c) t w = run n c w := by
  induction n generalizing c t w with
  | zero => rfl
  | succ n ih =>
    have h := one_step c t w ht
    rw [execute, run]
    cases a : step c w <;> cases b : delta (control c) w.head? t.here <;>
      rw [a, b, aligned] at h
    · rw [h]
    · contradiction
    · contradiction
    · obtain ⟨rfl, hnext, rfl⟩ := h
      exact ih _ _ _ hnext

theorem tape_decides (w : Word) :
    ∃ b, execute (2*w.length+2) .start blank w = some b ∧ (b = true ↔ language w) := by
  rw [show Control.start = control .init from rfl, simulation _ .init blank w rfl]
  exact total w

#print axioms slice
#print axioms one_step
#print axioms tape_decides
end Alternating
