import Std.Tactic

/- Each pair has two membership bits for a fixed split. An orientation
   picks exactly one of the pair. On a crossing pair the mixed word
   can have exactly one high link only if the two orientations agree. -/
namespace PairedLinks
abbrev Split := List (Bool × Bool)
abbrev Bits := List Bool

def pick (s x y : Bool) : Bool := if s then x else y

def onePerPair : Split → Bits → Bits → Prop
  | [], [], [] => True
  | (a,b) :: ps, x :: xs, y :: ys =>
    (pick a x y ≠ pick b (!x) (!y)) ∧ onePerPair ps xs ys
  | _, _, _ => False

def agrees : Split → Bits → Bits → Bool
  | [], [], [] => true
  | (a,b) :: ps, x :: xs, y :: ys =>
    ((a == b) || (x == y)) && agrees ps xs ys
  | _, _, _ => false

theorem crossing (p : Split) (x y : Bits) (ok : onePerPair p x y) :
    agrees p x y = true := by
  induction p generalizing x y with
  | nil => cases x <;> cases y <;> first | rfl | contradiction
  | cons ab p ih =>
    obtain ⟨a,b⟩ := ab
    cases x with
    | nil => contradiction
    | cons x xs =>
      cases y with
      | nil => contradiction
      | cons y ys =>
        obtain ⟨mix, tail⟩ := ok
        rw [agrees, ih _ _ tail]
        cases a <;> cases b <;> cases x <;> cases y <;> simp [pick] at mix ⊢

def cube : Nat → List Bits
  | 0 => [[]]
  | n+1 => (cube n).map (false :: ·) ++ (cube n).map (true :: ·)

def free (p : Split) := p.countP (fun ab => ab.1 == ab.2)

theorem size (p : Split) (y : Bits) (len : y.length = p.length) :
    (cube p.length).countP (fun x => agrees p x y) = 2^(free p) := by
  induction p generalizing y with
  | nil =>
    cases y with
    | nil => rfl
    | cons _ _ => simp at len
  | cons ab p ih =>
    obtain ⟨a,b⟩ := ab
    cases y with
    | nil => simp at len
    | cons y ys =>
      simp at len
      have tail := ih ys len
      unfold free at tail
      cases a <;> cases b <;> cases y <;>
        simp [cube, List.countP_append, List.countP_map, Function.comp_def,
          agrees, tail, free, List.countP_cons, Nat.pow_succ, Nat.mul_two,
          List.countP_false]

theorem groupBound (p : Split) (group : Bits → Bool)
    (closed : ∀ x y, group x = true → group y = true → onePerPair p x y) :
    (cube p.length).countP group ≤ 2^(free p) := by
  by_cases h : 0 < (cube p.length).countP group
  · obtain ⟨y, hy, member⟩ := List.countP_pos_iff.mp h
    have full : ∀ n, ∀ v ∈ cube n, List.length v = n := by
      intro n
      induction n with
      | zero => simp [cube]
      | succ n ih =>
        intro v hv
        simp only [cube, List.mem_append, List.mem_map] at hv
        rcases hv with ⟨a, ha, rfl⟩ | ⟨a, ha, rfl⟩ <;> simp [ih a ha]
    rw [← size p y (full _ _ hy)]
    exact List.countP_mono_left fun x _ hx => crossing p x y (closed x y hx member)
  · exact Nat.le_trans (Nat.le_of_not_gt h) (Nat.zero_le _)

#print axioms crossing
#print axioms groupBound
end PairedLinks
