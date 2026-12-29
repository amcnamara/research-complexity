import Std

/- The mutual edges of the unary clock with three parallel data bits per row.
   Rows need only preserve the clock bit and send a blank row to a blank row.
   Their other behaviour, including on malformed data, is unrestricted. -/
namespace BitField

structure Row where
  live : Bool
  load : Bool
  diff : Bool
  acc : Bool

def blank : Row := ⟨false, false, false, false⟩
def seed : Row := ⟨true, false, false, false⟩

structure Step where
  run : Row → Row
  clock : ∀ a, (run a).live = a.live
  idle : run blank = blank

/-- Select the constant, XOR and AND tables used by the construction.
    'none' means an unused output and hence a constant zero table. -/
def layer (x y useXor : Option Bool) : Step where
  run a := ⟨a.live,
    x.elim false (fun u => a.live && u),
    y.elim false (fun v => a.live && (a.load ^^ v)),
    useXor.elim false (fun b => if b then a.acc ^^ a.diff else a.acc && a.diff)⟩
  clock _ := rfl
  idle := by
    cases x <;> cases y <;> cases useXor <;> simp [blank]

abbrev Word := List Row
abbrev Layers := List Step

def S : Layers → Row → Word → Word
  | f :: fs, a, x :: xs => f.run a :: S fs x xs
  | _, _, _ => []

def P : Word → Word
  | [] => []
  | x :: xs => (if (xs.headD blank).live then x else blank) :: P xs

def path : Layers → Row → Nat → Word
  | fs, _, 0 => List.replicate fs.length blank
  | [], _, _ + 1 => []
  | f :: fs, a, k + 1 => f.run a :: path fs (f.run a) k

theorem len_path (fs : Layers) (a : Row) (k : Nat) :
    (path fs a k).length = fs.length := by
  induction k generalizing fs a with
  | zero => simp [path]
  | succ k ih => cases fs <;> simp [path, ih]

theorem idle_S (fs : Layers) :
    S fs blank (List.replicate fs.length blank) = List.replicate fs.length blank := by
  induction fs with
  | nil => rfl
  | cons f fs ih => simp [List.replicate_succ, S, f.idle, ih]

theorem tick (fs : Layers) (a : Row) (k : Nat) :
    S fs a (path fs a k) = path fs a (k + 1) := by
  induction k generalizing fs a with
  | zero => cases fs <;> simp [path, List.replicate_succ, S, idle_S]
  | succ k ih => cases fs <;> simp [path, S, ih]

theorem idle_P (n : Nat) :
    P (List.replicate n blank) = List.replicate n blank := by
  induction n with
  | zero => rfl
  | succ n ih => simp [List.replicate_succ, P, ih]

theorem rewind (fs : Layers) (a : Row) (k : Nat)
    (ha : a.live = true) (hk : k < fs.length) :
    P (path fs a (k+1)) = path fs a k := by
  induction k generalizing fs a with
  | zero =>
    cases fs with
    | nil => simp at hk
    | cons f fs =>
      have hempty : ((List.replicate fs.length blank).headD blank).live = false := by
        cases fs <;> rfl
      simp only [path, P, hempty, Bool.false_eq_true, if_false, idle_P, List.length_cons, List.replicate_succ]
  | succ k ih =>
    match fs with
    | [] | [_] => simp at hk
    | f :: g :: gs =>
      have h := ih (g :: gs) (f.run a) (by rw [f.clock, ha]) (by simpa using hk)
      rw [path, P]
      have hh : ((path (g :: gs) (f.run a) (k+1)).headD blank).live = true := by
        simp [path, List.headD, g.clock, f.clock, ha]
      rw [hh, if_pos rfl, h, path]

/-- A nonempty prefix must have a next row. This rules out every
    malformed word, without assuming it is reachable from the root. -/
theorem necessary (fs : Layers) (a : Row) (xs : Word)
    (len : xs.length = fs.length) (hfix : P (S fs a xs) = xs) :
    xs = path fs a 0 ∨
      ∃ k, k + 1 < fs.length ∧ a.live = true ∧ xs = path fs a (k + 1) := by
  induction fs generalizing a xs with
  | nil => simp [path] at len ⊢; exact len
  | cons f fs ih =>
    cases xs with
    | nil => simp at len
    | cons x xs =>
      simp only [List.length_cons, Nat.succ.injEq] at len
      simp only [S, P, List.cons.injEq] at hfix
      have h := ih x xs len hfix.2
      cases fs with
      | nil =>
        have hx : x = blank := hfix.1.symm
        left
        simp [path, hx, List.eq_nil_of_length_eq_zero len]
      | cons g gs =>
        have hx : (if x.live then f.run a else blank) = x := by
          cases xs with
          | nil => simp at len
          | cons y ys => simpa [S, List.headD, g.clock] using hfix.1
        by_cases live : x.live = true
        · rw [if_pos live] at hx
          subst x
          rw [f.clock] at live
          right
          rcases h with h | ⟨k, hk, _, eq⟩
          · exact ⟨0, by simp, live, by rw [path, h]⟩
          · exact ⟨k + 1, by simpa using hk, live, by rw [path, eq]⟩
        · rw [if_neg live] at hx
          left
          rcases h with h | ⟨_, _, impossible, _⟩
          · simp [h, path, hx, List.replicate_succ]
          · exact (live impossible).elim

theorem mutual_iff (fs : Layers) (ne : 0 < fs.length) (xs ys : Word)
    (len : xs.length = fs.length) :
    (S fs seed xs = ys ∧ P ys = xs) ↔
      ∃ k, k < fs.length ∧ xs = path fs seed k ∧ ys = path fs seed (k + 1) := by
  constructor
  · rintro ⟨rfl, hfix⟩
    rcases necessary fs seed xs len hfix with h | ⟨k, hk, _, h⟩
    · exact ⟨0, ne, h, by rw [h, tick]⟩
    · exact ⟨k + 1, hk, h, by rw [h, tick]⟩
  · rintro ⟨k, hk, rfl, rfl⟩
    exact ⟨tick fs seed k, rewind fs seed k rfl hk⟩

def activeCount : Word → Nat
  | [] => 0
  | x :: xs => x.live.toNat + activeCount xs

theorem distinct_times (fs : Layers) (a : Row) (ha : a.live = true)
    (k : Nat) (hk : k ≤ fs.length) : activeCount (path fs a k) = k := by
  induction k generalizing fs a with
  | zero =>
    simp only [path]
    induction fs with
    | nil => rfl
    | cons f fs ih =>
      simp only [List.length_cons, List.replicate_succ, activeCount]
      simpa [blank] using ih (Nat.zero_le _)
  | succ k ih =>
    cases fs with
    | nil => simp at hk
    | cons f fs =>
      have h := ih fs (f.run a) (by rw [f.clock, ha]) (by simpa using hk)
      simp [path, activeCount, f.clock, ha, h, Nat.add_comm]

#print axioms mutual_iff
#print axioms distinct_times
#print axioms layer
end BitField
